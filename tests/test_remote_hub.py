"""Unit tests and dataset integrity checks for Remote-Jobs-2026."""

from __future__ import annotations

import csv
import json
import tempfile
import unittest
from pathlib import Path

from filter import filter_jobs
from stats import compute_stats
from sync_remote import (
    format_salary,
    infer_region,
    infer_role_category,
    infer_seniority,
    is_remote_match,
    sync_all_remote_jobs,
)
from updater import COMPANY_FIELDS, JOB_FIELDS

ROOT = Path(__file__).resolve().parents[1]


class TestRemoteHubIntegrity(unittest.TestCase):
    def test_companies_csv_has_valid_entries(self) -> None:
        path = ROOT / "companies.csv"
        with path.open("r", newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            self.assertEqual(reader.fieldnames, COMPANY_FIELDS)
            rows = list(reader)
        self.assertGreaterEqual(len(rows), 52)
        for row in rows:
            self.assertTrue(row["Company"])
            self.assertTrue(row["Career Link"].startswith(("http://", "https://")))

    def test_remote_jobs_csv_schema_when_present(self) -> None:
        path = ROOT / "Remote_Jobs.csv"
        if not path.exists():
            return
        with path.open("r", newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            self.assertEqual(reader.fieldnames, JOB_FIELDS)
            rows = list(reader)
        self.assertGreater(len(rows), 0)
        for row in rows[:50]:
            self.assertTrue(row["Application Link"].startswith(("http://", "https://")))
            self.assertIn(
                row["Seniority"],
                {"Intern", "Entry / Junior", "Mid-Level", "Senior", "Staff / Principal"},
            )


class TestSyncAndFilters(unittest.TestCase):
    def test_remote_matching_seniority_and_salary_formatting(self) -> None:
        self.assertTrue(is_remote_match("Home Based - APAC", remote_first=True))
        self.assertTrue(is_remote_match("Remote Mexico"))
        self.assertFalse(is_remote_match("San Francisco", workplace_type="Hybrid", is_remote=True))
        self.assertFalse(is_remote_match("Chicago, IL", title="Account Executive", remote_first=False))
        self.assertEqual(infer_region("Home Based - EMEA"), "EMEA / Europe")
        self.assertEqual(infer_region("Remote, India"), "India / APAC")
        self.assertEqual(infer_role_category("Senior ML Engineer"), "AI & Data")

        self.assertEqual(infer_seniority("Software Engineering Intern"), "Intern")
        self.assertEqual(infer_seniority("Junior Backend Developer"), "Entry / Junior")
        self.assertEqual(infer_seniority("Staff Infrastructure Engineer"), "Staff / Principal")
        self.assertEqual(infer_seniority("Senior Frontend Engineer"), "Senior")
        self.assertEqual(infer_seniority("Backend Engineer"), "Mid-Level")

        self.assertEqual(format_salary(85000, 100000, "USD"), "$85k–$100k")
        self.assertEqual(format_salary(120000, None, "EUR"), "From €120k")
        self.assertEqual(format_salary(0, 0, "USD"), "")

    def test_sync_all_remote_jobs_dedupes_and_handles_feeds(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sources_path = Path(tmp) / "sources.json"
            sources_path.write_text(
                json.dumps(
                    {
                        "greenhouse_boards": [
                            {"slug": "gitlab", "organization": "GitLab", "category": "DevSecOps", "remote_first": True}
                        ],
                        "lever_boards": [
                            {"slug": "spotify", "organization": "Spotify", "category": "Audio", "remote_first": True}
                        ],
                        "ashby_boards": [
                            {"slug": "docker", "organization": "Docker", "category": "Containers", "remote_first": False}
                        ],
                        "remotive": {"enabled": True, "url": "https://remotive.test/api", "max_items": 10},
                        "arbeitnow": {"enabled": True, "url": "https://arbeitnow.test/api", "max_items": 10},
                        "jobicy": {"enabled": True, "url": "https://jobicy.test/api", "max_items": 10},
                        "himalayas": {"enabled": True, "url": "https://himalayas.test/api", "max_items": 10},
                        "remoteok": {"enabled": True, "url": "https://remoteok.test/api", "max_items": 10},
                        "workingnomads": {"enabled": True, "url": "https://workingnomads.test/api", "max_items": 10},
                    }
                ),
                encoding="utf-8",
            )

            def fake_fetch(url: str) -> object:
                if "greenhouse" in url:
                    return {
                        "jobs": [
                            {
                                "title": "Junior Backend Engineer",
                                "absolute_url": "https://gitlab.example/1",
                                "location": {"name": "Remote, India"},
                                "updated_at": "2026-11-26T10:00:00Z",
                            }
                        ]
                    }
                if "lever" in url:
                    return [
                        {
                            "text": "Data Engineer",
                            "hostedUrl": "https://jobs.lever.co/spotify/1",
                            "categories": {"location": "Remote, Europe"},
                            "workplaceType": "remote",
                            "createdAt": 1795800000000,
                        }
                    ]
                if "ashby" in url:
                    return {
                        "jobs": [
                            {
                                "title": "Staff Cloud Engineer",
                                "jobUrl": "https://docker.example/2",
                                "location": "San Francisco",
                                "workplaceType": "Remote",
                                "isRemote": True,
                                "isListed": True,
                                "publishedAt": "2026-11-27T10:00:00Z",
                            },
                            {
                                "title": "Onsite Office Manager",
                                "jobUrl": "https://docker.example/3",
                                "location": "San Francisco",
                                "workplaceType": "Onsite",
                                "isRemote": False,
                            },
                        ]
                    }
                if "remotive" in url:
                    return {
                        "jobs": [
                            {
                                "title": "AI Engineer",
                                "company_name": "RemoteCo",
                                "candidate_required_location": "Worldwide",
                                "url": "https://remotive.test/jobs/1",
                                "publication_date": "2026-11-25",
                            }
                        ]
                    }
                if "jobicy" in url:
                    return {
                        "jobs": [
                            {
                                "jobTitle": "Security Engineer",
                                "companyName": "SecCo",
                                "jobGeo": "USA",
                                "url": "https://jobicy.test/jobs/1",
                                "pubDate": "2026-11-26",
                            }
                        ]
                    }
                if "himalayas" in url:
                    return {
                        "jobs": [
                            {
                                "title": "Product Designer",
                                "companyName": "DesignCo",
                                "locationRestrictions": [],
                                "minSalary": 90000,
                                "maxSalary": 120000,
                                "currency": "USD",
                                "applicationLink": "https://himalayas.test/jobs/1",
                                "pubDate": 1795800000,
                            }
                        ]
                    }
                if "remoteok" in url:
                    return [
                        {"legal": "meta"},
                        {
                            "position": "Rust Engineer",
                            "company": "SystemsCo",
                            "location": "Worldwide",
                            "salary_min": 110000,
                            "salary_max": 140000,
                            "url": "https://remoteok.test/jobs/1",
                            "date": "2026-11-27T09:00:00Z",
                        },
                    ]
                if "workingnomads" in url:
                    return [
                        {
                            "title": "DevOps Engineer",
                            "company_name": "CloudCo",
                            "location": "Anywhere",
                            "url": "https://workingnomads.test/jobs/1",
                            "pub_date": "2026-11-27T11:00:00Z",
                        }
                    ]
                return {
                    "data": [
                        {
                            "title": "Python Developer",
                            "company_name": "EuroRemote",
                            "location": "Berlin, Germany",
                            "remote": True,
                            "url": "https://arbeitnow.test/jobs/1",
                            "created_at": 1795800000,
                        },
                        {
                            "title": "Onsite Role",
                            "company_name": "EuroOnsite",
                            "location": "Berlin, Germany",
                            "remote": False,
                            "url": "https://arbeitnow.test/jobs/2",
                        },
                    ]
                }

            jobs, warnings = sync_all_remote_jobs(sources_path, fetch_fn=fake_fetch)
            self.assertEqual(warnings, [])
            self.assertEqual(len(jobs), 9)
            self.assertEqual(len(filter_jobs(jobs, region="India")), 1)
            self.assertEqual(len(filter_jobs(jobs, seniority="Entry")), 1)
            self.assertEqual(len(filter_jobs(jobs, has_salary=True)), 2)

    def test_stats_runs_on_generated_files(self) -> None:
        if (ROOT / "Remote_Jobs.csv").exists():
            stats = compute_stats()
            self.assertGreater(stats["total_jobs"], 0)
            self.assertGreaterEqual(stats["total_companies"], 52)


if __name__ == "__main__":
    unittest.main()
