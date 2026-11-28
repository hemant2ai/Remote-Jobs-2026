"""Analytics summary for Remote_Jobs.csv and companies.csv."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def compute_stats(jobs_csv: Path = ROOT / "Remote_Jobs.csv", companies_csv: Path = ROOT / "companies.csv") -> dict[str, object]:
    with jobs_csv.open("r", newline="", encoding="utf-8") as fh:
        jobs = [dict(r) for r in csv.DictReader(fh)]
    with companies_csv.open("r", newline="", encoding="utf-8") as fh:
        companies = [dict(r) for r in csv.DictReader(fh)]

    return {
        "total_jobs": len(jobs),
        "total_companies": len(companies),
        "salary_disclosed": sum(1 for j in jobs if j.get("Salary")),
        "by_seniority": dict(Counter(j.get("Seniority", "Mid-Level") for j in jobs).most_common()),
        "by_category": dict(Counter(j["Category"] for j in jobs).most_common()),
        "by_region": dict(Counter(j["Region"] for j in jobs).most_common()),
        "by_source": dict(Counter(j["Source"] for j in jobs).most_common()),
        "top_companies": dict(Counter(j["Company"] for j in jobs).most_common(10)),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Show analytics for Remote-Jobs-2026.")
    parser.add_argument("--json", action="store_true", dest="json_output")
    args = parser.parse_args(argv)

    summary = compute_stats()
    if args.json_output:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        return 0

    print("\n=== Remote Jobs 2026 Stats ===")
    print(
        f"Live Remote Jobs: {summary['total_jobs']} "
        f"(With Salary: {summary['salary_disclosed']}) | "
        f"Directory Companies: {summary['total_companies']}\n"
    )
    for title, key in (
        ("Seniority", "by_seniority"),
        ("Categories", "by_category"),
        ("Regions", "by_region"),
        ("Sources", "by_source"),
        ("Top Hiring Companies", "top_companies"),
    ):
        print(f"{title}:")
        for k, v in summary[key].items():  # type: ignore[union-attr]
            print(f"  {k:<28} {v}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
