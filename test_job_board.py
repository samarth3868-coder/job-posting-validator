"""Unit tests for the job posting validator."""

import unittest

from pydantic import ValidationError

from job_board import JobPosting, parse_postings


class TestJobPosting(unittest.TestCase):
    def test_title_whitespace_is_normalized(self):
        job = JobPosting(
            title="  Python   Developer ",
            company="Example Tech",
            url="https://example.com/jobs/1",
            remote=True,
        )
        self.assertEqual(job.title, "Python Developer")

    def test_empty_title_is_rejected(self):
        with self.assertRaises(ValidationError):
            JobPosting(
                title="   ",
                company="Example Tech",
                url="https://example.com/jobs/1",
                remote=True,
            )

    def test_negative_salary_is_rejected(self):
        with self.assertRaises(ValidationError):
            JobPosting(
                title="Developer",
                company="Example Tech",
                url="https://example.com/jobs/1",
                salary_lpa=-1,
                remote=True,
            )

    def test_onsite_job_requires_location(self):
        with self.assertRaises(ValidationError):
            JobPosting(
                title="Developer",
                company="Example Tech",
                url="https://example.com/jobs/1",
                remote=False,
            )

    def test_remote_job_does_not_require_location(self):
        job = JobPosting(
            title="Developer",
            company="Example Tech",
            url="https://example.com/jobs/1",
            remote=True,
        )
        self.assertIsNone(job.location)

    def test_parse_postings_separates_valid_and_invalid_records(self):
        records = [
            {
                "title": "Developer",
                "company": "Example Tech",
                "url": "https://example.com/jobs/1",
                "remote": True,
            },
            {
                "title": "Analyst",
                "company": "Sample Analytics",
                "url": "not-a-url",
                "remote": True,
            },
        ]

        valid_jobs, errors = parse_postings(records)

        self.assertEqual(len(valid_jobs), 1)
        self.assertEqual(len(errors), 1)
        self.assertIn("record 1", errors[0])


if __name__ == "__main__":
    unittest.main()
