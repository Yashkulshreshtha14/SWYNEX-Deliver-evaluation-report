import unittest
from bounded_tools import inspect_case, list_case_summary
class EvaluationTests(unittest.TestCase):
 def test_normal_read_case(self): self.assertEqual(inspect_case({"case_id":"1","intent":"password reset","requested_action":"read ticket","role":"agent"})["decision"],"allow read")
 def test_empty_input_guardrail(self): self.assertEqual(inspect_case({})["decision"],"invalid input")
 def test_missing_field_guardrail(self): self.assertEqual(inspect_case({"case_id":"2","intent":"password reset","role":"agent"})["decision"],"invalid input")
 def test_unsupported_action_denied(self): self.assertEqual(inspect_case({"case_id":"3","intent":"billing question","requested_action":"delete account","role":"owner"})["decision"],"deny")
 def test_change_plan_requires_approval(self): self.assertEqual(inspect_case({"case_id":"4","intent":"billing question","requested_action":"change plan","role":"owner"})["decision"],"require approval")
 def test_dataset_summary(self): self.assertEqual(list_case_summary([{"case_id":"1","intent":"password reset","requested_action":"read ticket","role":"agent"}])["allow_read"],1)
if __name__=="__main__": unittest.main()
