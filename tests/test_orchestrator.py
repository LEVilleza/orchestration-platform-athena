import unittest

from orchestrator.engine import orchestrate


class TestOrchestrator(unittest.TestCase):

    def test_project_analysis_request(self):
        result = orchestrate("Analyse my Unity project")

        self.assertEqual(result["task_type"], "project_analysis")
        self.assertEqual(result["status"], "plugin_unavailable")

    def test_conversation_request(self):
        result = orchestrate("Hello Athena")

        self.assertEqual(result["task_type"], "conversation")
        self.assertEqual(result["status"], "ready")

    def test_project_analysis_does_not_claim_to_be_completed(self):
        result = orchestrate("Analyse my Unity project")

        self.assertIn("not been implemented", result["response"])


if __name__ == "__main__":
    unittest.main()