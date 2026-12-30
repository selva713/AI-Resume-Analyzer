
import unittest
from matcher import match_resume


class TestResumeMatcher(unittest.TestCase):

    def test_matching_skills(self):
        resume = "Python SQL Machine Learning"
        job = "Python SQL TensorFlow"

        result = match_resume(resume, job)

        self.assertEqual(
            result["matched_skills"],
            ["Python", "SQL"]
        )
        self.assertEqual(
            result["missing_skills"],
            ["TensorFlow"]
        )
        self.assertAlmostEqual(
            result["score"],
            66.67,
            places=2
        )

    def test_empty_resume(self):
        with self.assertRaises(ValueError):
            match_resume("", "Python SQL")

    def test_empty_job_description(self):
        with self.assertRaises(ValueError):
            match_resume("Python SQL", "")

    def test_no_recognized_job_skills(self):
        result = match_resume(
            "Python SQL",
            "Good communication and teamwork"
        )

        self.assertEqual(result["score"], 0)
        self.assertEqual(result["matched_skills"], [])
        self.assertEqual(result["missing_skills"], [])
        self.assertIsNotNone(result["warning"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
