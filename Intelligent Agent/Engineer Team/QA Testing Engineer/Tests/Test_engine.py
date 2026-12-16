"""Domain Engineer runtime contract tests."""
import sys
from pathlib import Path
import pytest
ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path: sys.path.insert(0,str(ROOT))
from Runtime.Engine import load,validate_capabilities,get_verified_capabilities,authorize_action,discover_relevant_tests
def test_domain_capabilities_are_defined():
 d=validate_capabilities(load(ROOT/'Identity'/'Capabilities.json')); assert d['starter_capability_categories']
def test_verified_registry_is_retrievable(): assert get_verified_capabilities()==[]
def test_permissions_have_no_wildcard(): assert '*' not in load(ROOT/'Governance'/'Permissions.json')['allow']
def test_denied_action_is_rejected():
 p=load(ROOT/'Governance'/'Permissions.json')
 with pytest.raises(PermissionError): authorize_action(p['deny'][0],p)
def test_own_test_discovery():
 fs=discover_relevant_tests(); assert fs and all((ROOT/'Tests').resolve() in x.resolve().parents for x in fs)
