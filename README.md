# Job Posting Validator

A small Python project that validates and normalizes scraped job-posting records using **Pydantic v2**.

The goal is to catch malformed or incomplete records before they are passed to a downstream job-search application or stored in a database.

## Features

- Validates required fields: `title`, `company`, and `url`.
- Validates URLs with Pydantic's `HttpUrl` type.
- Accepts an optional `salary_lpa`, while rejecting negative values.
- Uses `remote=False` as the default.
- Requires a `location` for on-site jobs.
- Normalizes repeated whitespace in job titles.
- Rejects titles that are empty after whitespace normalization.
- Processes a list of records and separates valid postings from validation errors.

## Project structure

```text
job-posting-validator/
├── job_board.py
├── test_job_board.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or newer
- Pydantic 2.x

## Setup

Clone the repository and move into the project directory:

```bash
git clone https://github.com/samarth3868-coder/job-posting-validator.git
cd job-posting-validator
```

Install the dependency:

```bash
python -m pip install -r requirements.txt
```

## Run the example

```bash
python job_board.py
```

The script runs a small demonstration containing valid and invalid records. It prints the accepted postings and the validation errors. The demonstration data is illustrative, not a live job feed.

## Use the validator

```python
from job_board import JobPosting, parse_postings

record = {
    "title": "  Python   Developer ",
    "company": "Example Tech",
    "url": "https://example.com/jobs/python-developer",
    "salary_lpa": 8.5,
    "remote": True,
}

job = JobPosting(**record)
print(job.title)  # Python Developer
```

To validate multiple scraped records without stopping at the first invalid record:

```python
raw_postings = [
    {
        "title": "Python Developer",
        "company": "Example Tech",
        "url": "https://example.com/jobs/python-developer",
        "remote": True,
    },
    {
        "title": "Data Analyst",
        "company": "Sample Analytics",
        "url": "https://example.com/jobs/data-analyst",
        "remote": False,
        "location": "Bengaluru",
    },
]

valid_jobs, errors = parse_postings(raw_postings)

print(f"Valid: {len(valid_jobs)}")
print(f"Invalid: {len(errors)}")
for error in errors:
    print(error)
```

The record numbers in error messages are zero-based.

## Run tests

The project includes standard-library `unittest` tests:

```bash
python -m unittest -v
```

## Validation rules

| Field | Rule |
|---|---|
| `title` | Required string; whitespace is normalized; cannot be empty |
| `company` | Required string |
| `url` | Required valid HTTP(S) URL |
| `salary_lpa` | Optional number; must be zero or greater |
| `remote` | Boolean; defaults to `False` |
| `location` | Optional string; required when `remote` is `False` |

## Concepts practised

- Pydantic `BaseModel` and model instantiation
- Field constraints with `Field`
- `HttpUrl` type validation
- Field-level validation with `@field_validator`
- Cross-field validation with `@model_validator(mode="after")`
- Handling `ValidationError`
- Iterating over scraped records and collecting errors

## Scope and limitations

This is a learning project focused on schema validation. It does not scrape websites, verify that a job URL is still active, deduplicate postings, or guarantee that the supplied job information is genuine. Those can be added as separate features later.

## License

No license has been added. All rights are reserved by default unless a license is chosen.
