"""Validate and normalize scraped job-posting records with Pydantic."""

from pydantic import (
    BaseModel,
    Field,
    HttpUrl,
    ValidationError,
    field_validator,
    model_validator,
)


class JobPosting(BaseModel):
    """Validated representation of a job posting."""

    title: str
    company: str
    url: HttpUrl
    salary_lpa: float | None = Field(default=None, ge=0)
    remote: bool = Field(default=False)
    location: str | None = Field(default=None)

    @field_validator("title")
    @classmethod
    def clean_title(cls, value: str) -> str:
        """Trim repeated whitespace and reject an empty title."""
        value = " ".join(value.split())
        if value == "":
            raise ValueError("title can't be empty")
        return value

    @model_validator(mode="after")
    def validate_location(self):
        """Require a location when the job is not remote."""
        if self.remote is False and self.location is None:
            raise ValueError("location is required for on-site jobs")
        return self


def parse_postings(
    raw: list[dict],
) -> tuple[list[JobPosting], list[str]]:
    """Separate valid postings from validation errors.

    The record index in each error is zero-based.
    """
    valid_jobs: list[JobPosting] = []
    errors: list[str] = []

    for index, record in enumerate(raw):
        try:
            job = JobPosting(**record)
            valid_jobs.append(job)
        except ValidationError as exc:
            error = exc.errors()[0]
            field = error["loc"][0] if error["loc"] else "posting"
            errors.append(f"record {index}: {field}: {error['msg']}")

    return valid_jobs, errors


if __name__ == "__main__":
    sample_postings = [
        {
            "title": "  Python   Developer ",
            "company": "Example Tech",
            "url": "https://example.com/jobs/python-developer",
            "salary_lpa": 8.5,
            "remote": True,
        },
        {
            "title": "Data Analyst",
            "company": "Sample Analytics",
            "url": "https://example.com/jobs/data-analyst",
            "salary_lpa": 6,
            "remote": False,
            "location": "Bengaluru",
        },
        {
            "title": "Backend Engineer",
            "company": "Demo Systems",
            "url": "https://example.com/jobs/backend-engineer",
            "remote": False,
        },
    ]

    valid_jobs, errors = parse_postings(sample_postings)

    print(f"Valid postings: {len(valid_jobs)}")
    for job in valid_jobs:
        print(f"- {job.title} at {job.company}")

    print(f"\nErrors: {len(errors)}")
    for error in errors:
        print(f"- {error}")
