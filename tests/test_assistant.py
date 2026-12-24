import unittest

from app.assistant import answer_question


class AssistantTests(unittest.TestCase):
    def test_vpn_question(self):
        result = answer_question("The VPN connection drops frequently")
        self.assertEqual(result["source"], "vpn.md")

    def test_arabic_printer_question(self):
        result = answer_question("الطابعة غير متصلة ومهام الطباعة عالقة")
        self.assertEqual(result["source"], "printer.md")

    def test_cloud_question(self):
        result = answer_question("I cannot access my GCP project")
        self.assertEqual(result["source"], "cloud_access.md")

    def test_unknown_question_escalates(self):
        result = answer_question("What is the cafeteria menu today?")
        self.assertIsNone(result["source"])
        self.assertEqual(result["confidence"], 0)


if __name__ == "__main__":
    unittest.main()