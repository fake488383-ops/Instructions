import unittest
from verification import verify
class Tests(unittest.TestCase):
 def test_pass_requires_evidence(self):
  with self.assertRaises(ValueError): verify({"status":"PASS","summary":"ok"})
 def test_fail_is_valid_report(self): self.assertTrue(verify({"status":"FAIL","summary":"failed"})["valid"])
 def test_unknown_status_rejected(self):
  with self.assertRaises(ValueError): verify({"status":"UNKNOWN","summary":"?"})
if __name__=="__main__": unittest.main()
