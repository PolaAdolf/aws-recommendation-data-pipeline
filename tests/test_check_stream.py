import unittest
from pathlib import Path

from validation.check_stream import read_objects, summarize

FIXTURES = Path(__file__).parent / "fixtures"


class TestStreamValidation(unittest.TestCase):
    def test_valid_ndjson(self):
        result = summarize(read_objects((FIXTURES / "valid.json").read_text()))
        self.assertTrue(result["passed"])
        self.assertEqual(result["valid_records"], 2)

    def test_forbidden(self):
        result = summarize(read_objects((FIXTURES / "failed.json").read_text()))
        self.assertFalse(result["passed"])
        self.assertEqual(result["invalid_recommendations"], 1)
        self.assertEqual(result["invalid_similarity_results"], 1)

    def test_concatenated(self):
        self.assertEqual(len(list(read_objects('{"a":1}{"b":2}'))), 2)

    def test_malformed(self):
        with self.assertRaises(ValueError):
            list(read_objects('{"a":1}{'))

    def test_non_object(self):
        with self.assertRaises(ValueError):
            list(read_objects('[]'))

    def test_empty(self):
        self.assertFalse(summarize(read_objects(""))["passed"])

    def test_bad_shape(self):
        result = summarize([{"recommended_items": [{"id":"X", "score":True}]}])
        self.assertFalse(result["passed"])


if __name__ == "__main__":
    unittest.main()
