import unittest
from fake_job import FakeJobDetector


class TestFakeJobDetector(unittest.TestCase):
    def test_flags_scam_posting(self):
        res = FakeJobDetector.score("No interview required! Pay upfront via wire transfer.")
        self.assertTrue(res["is_suspicious"])
        self.assertGreaterEqual(len(res["flags"]), 2)


if __name__ == "__main__":
    unittest.main()
