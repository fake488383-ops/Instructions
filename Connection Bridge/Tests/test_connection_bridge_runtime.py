import sys, tempfile, unittest
from pathlib import Path
FRAMEWORK_ROOT=Path(__file__).resolve().parents[2]
ENGINEERS_ROOT=FRAMEWORK_ROOT/'Engineers Teams'
sys.path.insert(0,str(ENGINEERS_ROOT))
sys.path.insert(0,str(ENGINEERS_ROOT/'runtime'))
from connection_bridge import ConnectionBridge, BridgeError
from self_heal import repair_framework_state

class FakeAdapter:
    provider_name='unit-test-fake'
    def probe(self):
        return {'connected':True,'supports_independent_sessions':True,'supports_dispatch':True,'supports_wait':True,'supports_output_retrieval':True}
    def dispatch(self, task, engineer): return {'session_id':'test-'+engineer}
    def wait(self, session_id, timeout_seconds): return {'completed':True}
    def get_output(self, session_id):
        return {'engineer_name':session_id[5:],'charter_read':True,'profile_read':True,'domain_understood':True,'status':'PASS','evidence':'unit-test fixture only'}

class ConnectionBridgeRuntimeTests(unittest.TestCase):
    def test_handshake_requires_real_capabilities(self):
        self.assertTrue(ConnectionBridge(FakeAdapter()).handshake()['connected'])
    def test_missing_capability_blocks(self):
        class Bad(FakeAdapter):
            def probe(self): return {'connected':True,'supports_dispatch':False}
        with self.assertRaises(BridgeError): ConnectionBridge(Bad()).handshake()
    def test_role_check_requires_retrieved_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)/'Example Engineer';folder.mkdir()
            (folder/'ENGINEER.md').write_text('# Example',encoding='utf-8')
            (folder/'CAPABILITY_PROFILE.json').write_text('{}',encoding='utf-8')
            result=ConnectionBridge(FakeAdapter()).verify_engineer('Example Engineer',folder)
            self.assertEqual(result['status'],'PASS')
            self.assertTrue(result['output_retrieved'])
    def test_full_14_role_readiness_sequence_uses_14_distinct_sessions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for number in range(14):
                folder=root/f"Role {number:02d} Engineer";folder.mkdir()
                (folder/'ENGINEER.md').write_text(f"# Role {number}",encoding='utf-8')
                (folder/'CAPABILITY_PROFILE.json').write_text('{}',encoding='utf-8')
            result=ConnectionBridge(FakeAdapter()).verify_all(root)
            self.assertEqual(result['status'],'PASS')
            self.assertEqual(result['total'],14)
            self.assertEqual(result['dispatched_sessions'],14)
            self.assertEqual(len({item['session_id'] for item in result['results']}),14)
    def test_wait_timeout_does_not_dispatch_duplicate_session(self):
        class TimeoutAdapter(FakeAdapter):
            def __init__(self):
                self.dispatch_count = 0
            def dispatch(self, task, engineer):
                self.dispatch_count += 1
                return {"session_id": "session-once"}
            def wait(self, session_id, timeout_seconds):
                return {"completed": False}
        adapter = TimeoutAdapter()
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "Example Engineer"
            folder.mkdir()
            (folder / "ENGINEER.md").write_text("# Example", encoding="utf-8")
            (folder / "CAPABILITY_PROFILE.json").write_text("{}", encoding="utf-8")
            result = ConnectionBridge(adapter, max_retries=3).verify_engineer("Example Engineer", folder)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(adapter.dispatch_count, 1)
        self.assertEqual(result["session_id"], "session-once")

    def test_full_team_count_mismatch_dispatches_nothing(self):
        class CountingAdapter(FakeAdapter):
            def __init__(self):
                self.dispatch_count = 0
            def dispatch(self, task, engineer):
                self.dispatch_count += 1
                return super().dispatch(task, engineer)
        adapter = CountingAdapter()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for number in range(13):
                folder = root / f"Role {number:02d} Engineer"
                folder.mkdir()
                (folder / "ENGINEER.md").write_text("# Role", encoding="utf-8")
                (folder / "CAPABILITY_PROFILE.json").write_text("{}", encoding="utf-8")
            result = ConnectionBridge(adapter).verify_all(root)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(adapter.dispatch_count, 0)
        self.assertEqual(result["dispatched_sessions"], 0)

    def test_safe_repair_only_changes_runtime_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);runtime=root/'.runtime'
            result=repair_framework_state(root,runtime,['recreate_runtime_directory'])
            self.assertEqual(result['status'],'PASS')
            self.assertTrue(runtime.is_dir())
    def test_unsafe_repair_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            with self.assertRaises(ValueError): repair_framework_state(root,root/'.runtime',['delete_project_files'])

    def test_rebuild_role_index_requires_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(FileNotFoundError):
                repair_framework_state(root, root / '.runtime', ['rebuild_role_index'])

    def test_rebuild_role_index_requires_14_roles(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'FRAMEWORK_PACKAGE_MANIFEST.json').write_text(
                '{"canonical_engineer_count": 13}', encoding='utf-8')
            with self.assertRaises(ValueError):
                repair_framework_state(root, root / '.runtime', ['rebuild_role_index'])

    def test_role_check_rejects_missing_charter(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / 'Broken Engineer'
            folder.mkdir()
            (folder / 'CAPABILITY_PROFILE.json').write_text('{}', encoding='utf-8')
            result = ConnectionBridge(FakeAdapter()).verify_engineer('Broken Engineer', folder)
        self.assertEqual(result['status'], 'BLOCKED')
        self.assertIn('missing', result['reason'].casefold())

    def test_bridge_blocks_when_probe_raises(self):
        class Exploding(FakeAdapter):
            def probe(self):
                raise RuntimeError('probe transport failure')
        with self.assertRaises(BridgeError):
            ConnectionBridge(Exploding()).handshake()

    def test_role_failure_blocks_full_team(self):
        class Failing(FakeAdapter):
            def get_output(self, session_id):
                return {'engineer_name': 'Someone Else', 'status': 'PASS', 'evidence': 'x'}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for number in range(14):
                folder = root / f"Role {number:02d} Engineer"; folder.mkdir()
                (folder / 'ENGINEER.md').write_text('# Role', encoding='utf-8')
                (folder / 'CAPABILITY_PROFILE.json').write_text('{}', encoding='utf-8')
            result = ConnectionBridge(Failing()).verify_all(root)
        self.assertEqual(result['status'], 'BLOCKED')
        self.assertLess(result['passed'], 14)

if __name__=='__main__': unittest.main()
