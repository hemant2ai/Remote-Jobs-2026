"""CLI tool to search and filter live remote jobs."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from updater import parse_min_salary_k

DEFAULT_CSV = Path(__file__).resolve().parent / "Remote_Jobs.csv"


def load_jobs(csv_path: Path = DEFAULT_CSV) -> list[dict[str, str]]:
    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        return [dict(r) for r in csv.DictReader(fh)]


def filter_jobs(
    rows: list[dict[str, str]],
    *,
    keyword: str | None = None,
    category: str | None = None,
    seniority: str | None = None,
    region: str | None = None,
    company: str | None = None,
    has_salary: bool = False,
    anywhere_only: bool = False,
    min_salary_k: int = 0,
) -> list[dict[str, str]]:
    out = rows
    if keyword:
        needle = keyword.strip().lower()
        out = [r for r in out if any(needle in str(v).lower() for v in r.values())]
    if category:
        cat = category.strip().lower()
        out = [r for r in out if cat in r.get("Category", "").lower()]
    if seniority:
        sen = seniority.strip().lower()
        out = [r for r in out if sen in r.get("Seniority", "").lower()]
    if region:
        reg = region.strip().lower()
        out = [
            r
            for r in out
            if reg in r.get("Region", "").lower()
            or reg in r.get("Location", "").lower()
            or reg in r.get("Geo Eligibility", "").lower()
        ]
    if company:
        comp = company.strip().lower()
        out = [r for r in out if comp in r.get("Company", "").lower()]
    if has_salary:
        out = [r for r in out if bool(r.get("Salary", "").strip())]
    if anywhere_only:
        out = [r for r in out if r.get("Geo Eligibility", "") == "Worldwide / Anywhere"]
    if min_salary_k > 0:
        out = [r for r in out if parse_min_salary_k(r.get("Salary", "")) >= min_salary_k]
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Search & filter Remote_Jobs.csv")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV)
    parser.add_argument("-k", "--keyword", help="Search keyword across all fields")
    parser.add_argument("-c", "--category", help="Filter by category (e.g. Engineering, AI & Data, Security)")
    parser.add_argument("-l", "--seniority", help="Filter by level (e.g. Intern, Entry, Mid, Senior, Staff)")
    parser.add_argument("-r", "--region", help="Filter by region (e.g. Global, Americas, EMEA, India)")
    parser.add_argument("--company", help="Filter by company name")
    parser.add_argument("--has-salary", action="store_true", help="Only show jobs with salary info")
    parser.add_argument("--anywhere", action="store_true", help="Only show true Worldwide / Anywhere roles")
    parser.add_argument("--min-salary", type=int, default=0, help="Minimum annual salary in $k (e.g. 120 for $120k+)")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--json", action="store_true", dest="json_output")
    args = parser.parse_args(argv)

    results = filter_jobs(
        load_jobs(args.csv),
        keyword=args.keyword,
        category=args.category,
        seniority=args.seniority,
        region=args.region,
        company=args.company,
        has_salary=args.has_salary,
        anywhere_only=args.anywhere,
        min_salary_k=args.min_salary,
    )
    if args.limit > 0:
        results = results[: args.limit]

    if args.json_output:
        print(json.dumps(results, indent=2, ensure_ascii=False))
        return 0

    print(f"\nShowing {len(results)} remote job(s):\n")
    for idx, r in enumerate(results, start=1):
        sal = f" | {r['Salary']}" if r.get("Salary") else ""
        scope = r.get("Geo Eligibility") or r["Region"]
        print(f"{idx:>2}. {r['Company']} — {r['Role/Title']} [{r.get('Seniority', 'Mid-Level')} | {r['Category']} | {scope}{sal}]")
        print(f"    Posted: {r['Posted Date']} | Apply: {r['Application Link']}")
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
