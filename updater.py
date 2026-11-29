"""Update Remote_Jobs.csv, companies.csv live counts, data/remote_jobs.json, assets/feed.xml & README.md."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from link_checker import check_links_health
from sync_remote import sync_all_remote_jobs

REPO_ROOT = Path(__file__).resolve().parent
JOBS_CSV = REPO_ROOT / "Remote_Jobs.csv"
COMPANIES_CSV = REPO_ROOT / "companies.csv"
JSON_PATH = REPO_ROOT / "data" / "remote_jobs.json"
LINK_HEALTH_PATH = REPO_ROOT / "data" / "link_health.json"
RSS_PATH = REPO_ROOT / "assets" / "feed.xml"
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
    "Geo Eligibility",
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
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fieldnames})


def parse_min_salary_k(salary_text: str) -> int:
    """Return numeric lower annual salary in $k for filtering (0 if hourly or missing)."""
    txt = (salary_text or "").strip()
    if not txt or "/hr" in txt.lower():
        return 0
    m = re.search(r"(\d+(?:\.\d+)?)\s*k", txt, re.IGNORECASE)
    if m:
        return int(round(float(m.group(1))))
    m2 = re.search(r"(\d{2,3}),(\d{3})", txt)
    if m2:
        return int(round(int(m2.group(1) + m2.group(2)) / 1000))
    return 0


def generate_rss_feed(jobs: list[dict[str, str]], rss_path: Path = RSS_PATH, *, max_items: int = 50) -> Path:
    now_rfc = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    featured = sorted(
        jobs,
        key=lambda j: (
            1 if j.get("Geo Eligibility") == "Worldwide / Anywhere" else 0,
            1 if j.get("Salary") else 0,
            j.get("Posted Date", ""),
        ),
        reverse=True,
    )[:max_items]
    items_xml: list[str] = []
    for j in featured:
        title = xml_escape(f"[{j['Company']}] {j['Role/Title']} ({j.get('Seniority', 'Mid-Level')})")
        sal = f" | Salary: {j['Salary']}" if j.get("Salary") else ""
        desc = xml_escape(f"Category: {j['Category']} | Scope: {j.get('Geo Eligibility', j['Region'])}{sal} | Location: {j['Location']}")
        guid = xml_escape(f"{j['Company']}::{j['Role/Title']}::{j['Application Link']}")
        items_xml.append(
            "    <item>\n"
            f"      <title>{title}</title>\n"
            f"      <link>{xml_escape(j['Application Link'])}</link>\n"
            f"      <guid isPermaLink=\"false\">{guid}</guid>\n"
            f"      <description>{desc}</description>\n"
            f"      <pubDate>{now_rfc}</pubDate>\n"
            "    </item>"
        )
    rss_doc = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n  <channel>\n'
        "    <title>Remote Jobs Hub 2026 — Live Remote Tech &amp; AI Roles</title>\n"
        "    <link>https://hemant2ai.github.io/Remote-Jobs-2026/</link>\n"
        "    <description>Auto-updated remote jobs across Greenhouse, Lever, Ashby &amp; global remote job boards.</description>\n"
        f"    <lastBuildDate>{now_rfc}</lastBuildDate>\n"
        + "\n".join(items_xml)
        + "\n  </channel>\n</rss>\n"
    )
    rss_path.parent.mkdir(parents=True, exist_ok=True)
    rss_path.write_text(rss_doc, encoding="utf-8")
    return rss_path


def _load_link_health(path: Path = LINK_HEALTH_PATH) -> dict[str, Any]:
    if not path.exists():
        return {"checked_at": "", "total_urls": 0, "summary": {}, "urls": {}}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {"checked_at": "", "total_urls": 0, "summary": {}, "urls": {}}
    except json.JSONDecodeError:
        return {"checked_at": "", "total_urls": 0, "summary": {}, "urls": {}}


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
    anywhere_count = sum(1 for j in jobs if j.get("Geo Eligibility") == "Worldwide / Anywhere")
    synced_companies = sum(1 for c in companies if int(c.get("Open Remote Roles") or 0) > 0)

    stats_md = (
        f"- **Last Synced:** {today_str} (UTC)\n"
        f"- **Live Remote Openings:** {len(jobs)} active remote jobs ({salary_count} with salary disclosed • {anywhere_count} Worldwide / Anywhere)\n"
        f"- **Curated Remote Companies:** {len(companies)} companies ({synced_companies} with live ATS feeds active)\n"
        f"- **Seniority Breakdown:** " + ", ".join(f"{k} (`{v}`)" for k, v in by_seniority.most_common()) + "\n"
        f"- **Top Categories:** " + ", ".join(f"{k} (`{v}`)" for k, v in by_cat.most_common(5)) + "\n"
        f"- **Feed Sources:** " + ", ".join(f"{k} (`{v}`)" for k, v in by_source.most_common())
    )

    preview = jobs[:25]
    lines = [
        "| Company | Role | Level | Salary | Scope / Region | Posted | Apply |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for j in preview:
        sal = _esc(j.get("Salary") or "—")
        lvl = _esc(j.get("Seniority") or "Mid-Level")
        scope = _esc(j.get("Geo Eligibility") or j["Region"])
        lines.append(
            f"| {_esc(j['Company'])} | {_esc(j['Role/Title'])} | {lvl} | {sal} | "
            f"{scope} | {_esc(j['Posted Date'])} | [Apply]({j['Application Link']}) |"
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
    rss_path: Path = RSS_PATH,
    link_health_path: Path = LINK_HEALTH_PATH,
    sync_live: bool = True,
    check_links: bool = False,
) -> dict[str, object]:
    if sync_live:
        jobs, warnings = sync_all_remote_jobs(sources_path)
    else:
        with jobs_csv.open("r", newline="", encoding="utf-8") as fh:
            jobs = [dict(r) for r in csv.DictReader(fh)]
        warnings = []

    for j in jobs:
        if not j.get("Geo Eligibility"):
            j["Geo Eligibility"] = "Worldwide / Anywhere" if j.get("Region") == "Global / Anywhere" else j.get("Region", "Multi-Region Remote")

    companies = load_companies(companies_csv)
    counts_by_company = Counter(j["Company"].strip().lower() for j in jobs)
    for comp in companies:
        comp["Open Remote Roles"] = str(counts_by_company.get(comp["Company"].strip().lower(), 0))

    link_health = (
        check_links_health([c["Career Link"] for c in companies], link_health_path)
        if check_links
        else _load_link_health(link_health_path)
    )
    url_map = link_health.get("urls") or {}
    for comp in companies:
        comp_status = (url_map.get(comp["Career Link"]) or {}).get("status", "unchecked")
        comp["link_status"] = comp_status

    write_csv(jobs_csv, JOB_FIELDS, jobs)
    write_csv(companies_csv, COMPANY_FIELDS, companies)

    enriched_jobs = [{**j, "salary_min_k": parse_min_salary_k(j.get("Salary", ""))} for j in jobs]
    anywhere_count = sum(1 for j in jobs if j.get("Geo Eligibility") == "Worldwide / Anywhere")
    salary_count = sum(1 for j in jobs if j.get("Salary"))

    json_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "as_of_date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "total_jobs": len(jobs),
        "total_companies": len(companies),
        "salary_count": salary_count,
        "anywhere_count": anywhere_count,
        "link_health": {
            "checked_at": link_health.get("checked_at", ""),
            "total_urls": link_health.get("total_urls", 0),
            "summary": link_health.get("summary", {}),
        },
        "jobs": enriched_jobs,
        "companies": companies,
    }
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    generate_rss_feed(jobs, rss_path=rss_path)
    update_readme(jobs, companies, readme_path=readme_path)

    return {
        "total_jobs": len(jobs),
        "total_companies": len(companies),
        "salary_count": salary_count,
        "anywhere_count": anywhere_count,
        "warnings": warnings,
        "by_source": dict(Counter(j["Source"] for j in jobs)),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sync live remote jobs, company counts, JSON, RSS, link health & README.")
    parser.add_argument("--no-sync", action="store_true", help="Regenerate outputs from existing CSV without fetching network feeds.")
    parser.add_argument("--check-links", action="store_true", help="Verify tracked company career URLs and write data/link_health.json.")
    args = parser.parse_args(argv)

    summary = run_update(sync_live=not args.no_sync, check_links=args.check_links)
    print(
        f"Synced {summary['total_jobs']} live remote job(s) "
        f"({summary['salary_count']} with salary, {summary['anywhere_count']} Worldwide/Anywhere) "
        f"across {summary['total_companies']} tracked companies."
    )
    print(f"Sources: {summary['by_source']}")
    for w in summary["warnings"]:
        print(f"Warning: {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
