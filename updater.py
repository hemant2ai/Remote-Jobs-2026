"""Update Remote_Jobs.csv, companies.csv live counts, data/remote_jobs.json, and README.md."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from sync_remote import sync_all_remote_jobs

REPO_ROOT = Path(__file__).resolve().parent
JOBS_CSV = REPO_ROOT / "Remote_Jobs.csv"
COMPANIES_CSV = REPO_ROOT / "companies.csv"
JSON_PATH = REPO_ROOT / "data" / "remote_jobs.json"
README_PATH = REPO_ROOT / "README.md"
SOURCES_PATH = REPO_ROOT / "sources.json"

JOB_FIELDS = [
    "Company",
    "Role/Title",
    "Category",
    "Seniority",
    "Salary",
    "Location",
    "Region",
    "Work Type",
    "Posted Date",
    "Application Link",
    "Source",
]

COMPANY_FIELDS = ["Company", "Category", "ATS Source", "Open Remote Roles", "Career Link"]

STATS_START = "<!-- REMOTE_STATS:START -->"
STATS_END = "<!-- REMOTE_STATS:END -->"
TABLE_START = "<!-- REMOTE_TABLE:START -->"
TABLE_END = "<!-- REMOTE_TABLE:END -->"


def load_companies(companies_path: Path = COMPANIES_CSV) -> list[dict[str, str]]:
    with companies_path.open("r", newline="", encoding="utf-8") as fh:
        return [dict(row) for row in csv.DictReader(fh)]


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fieldnames})


def _replace_block(text: str, start: str, end: str, body: str) -> str:
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    return pattern.sub(f"{start}\n{body}\n{end}", text, count=1) if pattern.search(text) else text


def _esc(val: str) -> str:
    return val.replace("|", "\\|").replace("\n", " ").strip()


def update_readme(jobs: list[dict[str, str]], companies: list[dict[str, str]], readme_path: Path = README_PATH) -> None:
    if not readme_path.exists():
        return
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    by_source = Counter(j["Source"] for j in jobs)
    by_cat = Counter(j["Category"] for j in jobs)
    by_seniority = Counter(j.get("Seniority", "Mid-Level") for j in jobs)
    salary_count = sum(1 for j in jobs if j.get("Salary"))
    synced_companies = sum(1 for c in companies if int(c.get("Open Remote Roles") or 0) > 0)

    stats_md = (
        f"- **Last Synced:** {today_str} (UTC)\n"
        f"- **Live Remote Openings:** {len(jobs)} active remote jobs ({salary_count} with salary disclosed)\n"
        f"- **Curated Remote Companies:** {len(companies)} companies ({synced_companies} with live ATS feeds active)\n"
        f"- **Seniority Breakdown:** " + ", ".join(f"{k} (`{v}`)" for k, v in by_seniority.most_common()) + "\n"
        f"- **Top Categories:** " + ", ".join(f"{k} (`{v}`)" for k, v in by_cat.most_common(5)) + "\n"
        f"- **Feed Sources:** " + ", ".join(f"{k} (`{v}`)" for k, v in by_source.most_common())
    )

    preview = jobs[:25]
    lines = [
        "| Company | Role | Level | Salary | Region | Posted | Apply |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for j in preview:
        sal = _esc(j.get("Salary") or "—")
        lvl = _esc(j.get("Seniority") or "Mid-Level")
        lines.append(
            f"| {_esc(j['Company'])} | {_esc(j['Role/Title'])} | {lvl} | {sal} | "
            f"{_esc(j['Region'])} | {_esc(j['Posted Date'])} | [Apply]({j['Application Link']}) |"
        )
    if len(jobs) > len(preview):
        lines.append(f"\n*Showing {len(preview)} of {len(jobs)} live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*")

    content = readme_path.read_text(encoding="utf-8")
    content = _replace_block(content, STATS_START, STATS_END, stats_md)
    content = _replace_block(content, TABLE_START, TABLE_END, "\n".join(lines))
    readme_path.write_text(content, encoding="utf-8")


def run_update(
    *,
    jobs_csv: Path = JOBS_CSV,
    companies_csv: Path = COMPANIES_CSV,
    json_path: Path = JSON_PATH,
    readme_path: Path = README_PATH,
    sources_path: Path = SOURCES_PATH,
    sync_live: bool = True,
) -> dict[str, object]:
    if sync_live:
        jobs, warnings = sync_all_remote_jobs(sources_path)
    else:
        with jobs_csv.open("r", newline="", encoding="utf-8") as fh:
            jobs = [dict(r) for r in csv.DictReader(fh)]
        warnings = []

    companies = load_companies(companies_csv)
    counts_by_company = Counter(j["Company"].strip().lower() for j in jobs)
    for comp in companies:
        comp["Open Remote Roles"] = str(counts_by_company.get(comp["Company"].strip().lower(), 0))

    write_csv(jobs_csv, JOB_FIELDS, jobs)
    write_csv(companies_csv, COMPANY_FIELDS, companies)

    json_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "as_of_date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "total_jobs": len(jobs),
        "total_companies": len(companies),
        "jobs": jobs,
        "companies": companies,
    }
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    update_readme(jobs, companies, readme_path=readme_path)

    return {
        "total_jobs": len(jobs),
        "total_companies": len(companies),
        "warnings": warnings,
        "by_source": dict(Counter(j["Source"] for j in jobs)),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sync live remote jobs, company counts, JSON, and README.")
    parser.add_argument("--no-sync", action="store_true", help="Regenerate JSON & README from existing CSV without fetching network feeds.")
    args = parser.parse_args(argv)

    summary = run_update(sync_live=not args.no_sync)
    print(f"Synced {summary['total_jobs']} live remote job(s) across {summary['total_companies']} tracked companies.")
    print(f"Sources: {summary['by_source']}")
    for w in summary["warnings"]:
        print(f"Warning: {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
