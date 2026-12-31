import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from openjustice.navigator import LANGUAGES, TOPICS, evaluate, navigate

class NavigatorTests(unittest.TestCase):
    def test_all_supported_cases(self):
        for language in LANGUAGES:
            for topic in TOPICS:
                for urgency in (False, True):
                    with self.subTest(language=language, topic=topic, urgent=urgency):
                        result = navigate(language, topic, urgency)
                        self.assertEqual(result["route"], "urgent" if urgency else topic)
                        self.assertEqual(result["language"], language)
                        self.assertTrue(result["human_review_required"])
                        self.assertTrue(result["notice"])
                        self.assertTrue(result["title"])
                        self.assertTrue(result["steps"])
                        if urgency:
                            self.assertIsNone(result["source"])
                        else:
                            self.assertTrue(result["source"]["url"].startswith("https://"))

    def test_invalid_language(self):
        for value in ("fr", None, [], {}):
            with self.assertRaises(ValueError):
                navigate(value, "family", False)

    def test_invalid_topic(self):
        for value in ("case text", None, [], {}):
            with self.assertRaises(ValueError):
                navigate("ar", value, False)

    def test_strict_boolean(self):
        for value in ("false", "true", 0, 1, None):
            with self.assertRaises(ValueError):
                navigate("en", "family", value)

    def test_extra_fields(self):
        with self.assertRaises(ValueError):
            evaluate({"language":"ar", "topic":"family", "urgent":False, "name":"synthetic"})

    def test_missing_fields_and_wrong_types(self):
        for value in ({}, [], None, {"language":"ar", "topic":"family"}):
            with self.assertRaises(ValueError):
                evaluate(value)

    def test_result_copy(self):
        result = navigate("en", "family", False)
        result["steps"].clear()
        result["source"]["url"] = "changed"
        second = navigate("en", "family", False)
        self.assertTrue(second["steps"])
        self.assertNotEqual(second["source"]["url"], "changed")

    def test_context_link(self):
        self.assertIn("undp.org", navigate("ar","family",False)["source"]["url"])
        self.assertIn("sdgs.un.org", navigate("en","other",False)["source"]["url"])

if __name__ == "__main__":
    unittest.main()
