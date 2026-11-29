"""Parse a GitHub Issue Form company submission and append it cleanly to companies.csv."""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

from updater import COMPANIES_CSV, COMPANY_FIELDS, load_companies, write_csv

SECTION_RE = re.compile(r"###\s+(.+?)\s*\n+([\s\S]*?)(?=\n###\s+|\Z)")


def parse_issue_body(body: str) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for heading, value in SECTION_RE.findall(body or ""):
        clean = value.strip()
        if clean and clean != "_No response_":
            parsed[heading.strip()] = clean
    return parsed


def ingest_company_submission(body: str, *, companies_path: Path = COMPANIES_CSV) -> dict[str, str]:
    fields = parse_issue_body(body)
    company = fields.get("Company Name", "").strip()
    category = fields.get("Industry / Category", "").strip() or "Tech & SaaS"
    url = fields.get("Official Careers URL", "").strip()

    if not company:
        raise ValueError("Missing required Company Name field.")
    if not url.startswith(("http://", "https://")):
        raise ValueError(f"Invalid career URL: {url!r}")

    existing = load_companies(companies_path) if companies_path.exists() else []
    if any(c["Company"].strip().lower() == company.lower() for c in existing):
        raise ValueError(f"Company {company!r} already exists in companies.csv.")

    entry = {
        "Company": company,
        "Category": category,
        "ATS Source": "Manual",
        "Open Remote Roles": "0",
        "Career Link": url,
    }
    existing.append(entry)
    write_csv(companies_path, COMPANY_FIELDS, existing)
    return entry


def main() -> int:
    body = os.environ.get("ISSUE_BODY", "")
    if not body and len(sys.argv) > 1:
        body = Path(sys.argv[1]).read_text(encoding="utf-8")
    added = ingest_company_submission(body)
    print(f"Added company: {added['Company']} ({added['Career Link']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
