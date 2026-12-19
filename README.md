# 🌍 Remote Jobs Hub 2026 — Live Remote Jobs & Companies Portal

<div align="center">

[![Launch Live Web Portal](https://img.shields.io/badge/LAUNCH%20LIVE%20WEB%20PORTAL-Open%20Dashboard-0284c7?style=for-the-badge&logo=googlechrome&logoColor=white)](https://hemant2ai.github.io/Remote-Jobs-2026/)
[![True Anywhere Roles](https://img.shields.io/badge/True%20Anywhere-Global%20Remote-22c55e?style=for-the-badge)](https://hemant2ai.github.io/Remote-Jobs-2026/?anywhere=1)
[![Salary Disclosed](https://img.shields.io/badge/%24120k%2B%20Remote-Pay%20Disclosed-a855f7?style=for-the-badge)](https://hemant2ai.github.io/Remote-Jobs-2026/?minsal=120)
[![RSS 2.0 Feed](https://img.shields.io/badge/RSS%202.0-Job%20Alerts-f59e0b?style=for-the-badge)](assets/feed.xml)

</div>

[![CI Validation & Tests](https://github.com/hemant2ai/Remote-Jobs-2026/actions/workflows/ci.yml/badge.svg)](https://github.com/hemant2ai/Remote-Jobs-2026/actions/workflows/ci.yml)
[![Auto-Sync Remote Jobs](https://github.com/hemant2ai/Remote-Jobs-2026/actions/workflows/auto-sync.yml/badge.svg)](https://github.com/hemant2ai/Remote-Jobs-2026/actions/workflows/auto-sync.yml)

A **centralized, auto-updated remote jobs hub** combining a curated directory of **remote-friendly tech & AI companies** (Cloudflare, GitLab, Canonical, DigitalOcean, Grafana Labs, Vercel, Zapier, Sentry, Elastic, Tailscale, PostHog, Supabase, Stripe, Databricks, Automattic, Doist, and more) with **live remote job openings** synced every 6 hours across **9 public ATS & remote job feeds** — with **True Anywhere Geo-Eligibility tagging**, **pay-transparency extraction**, **side-by-side role comparison**, **RSS alerts**, and **timezone/PPP calculators**.

- **Interactive Web Portal (GitHub Pages):** [`https://hemant2ai.github.io/Remote-Jobs-2026/`](https://hemant2ai.github.io/Remote-Jobs-2026/)
- **RSS 2.0 Live Feed:** [`assets/feed.xml`](assets/feed.xml)
- **Live Remote Jobs CSV:** [`Remote_Jobs.csv`](Remote_Jobs.csv)
- **Tracked Companies CSV (Direct Official URLs):** [`companies.csv`](companies.csv)

---

## 📊 Live Snapshot

<!-- REMOTE_STATS:START -->
- **Last Synced:** 2026-12-19 (UTC)
- **Live Remote Openings:** 2303 active remote jobs (455 with salary disclosed • 506 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (51 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`973`), Mid-Level (`895`), Staff / Principal (`390`), Entry / Junior (`43`), Intern (`2`)
- **Top Categories:** Engineering (`691`), Sales & Marketing (`466`), AI & Data (`225`), Cloud & DevOps (`146`), Product & Design (`130`)
- **Feed Sources:** Live: Greenhouse (`1515`), Live: Ashby (`550`), Live: RemoteOK (`93`), Live: Jobicy (`49`), Live: WorkingNomads (`36`), Live: Himalayas (`20`), Live: Lever (`18`), Live: Remotive (`13`), Live: Arbeitnow (`9`)
<!-- REMOTE_STATS:END -->

---

## 🏗 How It Works

```mermaid
flowchart LR
    A[Tracked Companies Directory\ncompanies.csv] --> C[updater.py]
    B[Public ATS & Remote Feeds\nGreenhouse + Lever + Ashby + Jobicy\n+ Himalayas + RemoteOK + WorkingNomads + Remotive + Arbeitnow] --> C
    C --> D[Remote_Jobs.csv]
    C --> E[data/remote_jobs.json]
    C --> F[README.md Live Table]
    E --> G[index.html Portal\nPagination + Quick Chips + Seniority + Salary + Tracker]
    D --> H[filter.py & stats.py CLI]
```

---

## 🔥 Latest Live Remote Openings (Auto-Updated)

<!-- REMOTE_TABLE:START -->
| Company | Role | Level | Salary | Scope / Region | Posted | Apply |
| --- | --- | --- | --- | --- | --- | --- |
| Zuora | Solutions Engineer | Mid-Level | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/169937-solutions-engineer-6) |
| Zscaler | Account Executive - Majors | Staff / Principal | — | Multi-Region Remote | 2026-12-19 | [Apply](https://jobicy.com/jobs/163154-account-executive-majors-2) |
| Zscaler | Account Executive | Staff / Principal | — | APAC / India Only | 2026-12-19 | [Apply](https://jobicy.com/jobs/163146-account-executive-39) |
| Zigabyte | Level 3 Expert Functional Analyst | Senior | — | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/zigabyte/jobs/level-3-expert-functional-analyst?utm_source=api) |
| YipitData | Privacy Analyst | Senior | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/169949-privacy-analyst-2) |
| YipitData | Manager, Sales Development | Senior | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/169947-manager-sales-development-4) |
| YipitData | IAM Engineer | Senior | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/169944-iam-engineer) |
| YipitData | Data Scientist, Corporate | Senior | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/169939-data-scientist-corporate-2) |
| Xenon Pharmaceuticals Inc. | Executive Business Director, West | Staff / Principal | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/163179-executive-business-director-west) |
| Xenon Pharmaceuticals Inc. | Executive Business Director, East | Staff / Principal | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/163174-executive-business-director-east) |
| Who Gives A Crap | Payroll Coordinator (Freelance/Part-time) | Senior | — | Multi-Region Remote | 2026-12-19 | [Apply](https://jobicy.com/jobs/165418-payroll-coordinator-freelance-part-time) |
| Vynca | Case Manager | Senior | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/163135-case-manager-2) |
| Vantage | Full Stack Engineer | Mid-Level | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/163157-full-stack-engineer-11) |
| Vantage | Staff Engineer | Staff / Principal | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/163166-staff-engineer-3) |
| Vantage | Senior Engineer | Senior | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/163162-senior-engineer-2) |
| TRM Labs | Content Marketing Lead, Insights | Senior | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/156148-content-marketing-lead-insights) |
| Superside | Senior Performance Strategist | Senior | — | LATAM Only | 2026-12-19 | [Apply](https://jobicy.com/jobs/163177-senior-performance-strategist) |
| Superside | Lead Creative (Motion Design) | Senior | — | LATAM Only | 2026-12-19 | [Apply](https://jobicy.com/jobs/163171-lead-creative-motion-design) |
| Supabase | Support Associate | Entry / Junior | — | Worldwide / Anywhere | 2026-12-19 | [Apply](https://jobs.ashbyhq.com/supabase/14a394e1-2325-4a8d-9506-e109ed8d0902) |
| sofatutor GmbH | Pflichtpraktikum als Grafikdesigner (gn) | Mid-Level | — | Multi-Region Remote | 2026-12-19 | [Apply](https://www.arbeitnow.com/jobs/companies/sofatutor-gmbh/remote-pflichtpraktikum-als-grafikdesigner-gn-berlin-380347) |
| Smartling | Program Manager, Life Sciences | Senior | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/162761-program-manager-life-sciences) |
| Semantix | Consultor(a) SAP DRC Reporting (Statutory Reporting) | Mid-Level | — | LATAM Only | 2026-12-19 | [Apply](https://himalayas.app/companies/semantix/jobs/consultor-a-sap-drc-reporting-statutory-reporting?utm_source=api) |
| SEIDOR | Business Analyst | Senior | — | EMEA / Europe Only | 2026-12-19 | [Apply](https://himalayas.app/companies/seidor/jobs/business-analyst?utm_source=api) |
| SEIDOR | DevOps Expert | Senior | — | EMEA / Europe Only | 2026-12-19 | [Apply](https://himalayas.app/companies/seidor/jobs/devops-expert?utm_source=api) |
| Sayari | Enterprise Account Executive | Staff / Principal | — | Americas / Canada | 2026-12-19 | [Apply](https://jobicy.com/jobs/163160-enterprise-account-executive-41) |

*Showing 25 of 2303 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
<!-- REMOTE_TABLE:END -->

---

## 🚀 Run Locally

Zero external packages required (Python standard library only):

```bash
git clone https://github.com/hemant2ai/Remote-Jobs-2026.git
cd Remote-Jobs-2026

# 1. Sync live remote jobs from public APIs
python updater.py

# 2. Search & filter from terminal
python filter.py --category "AI & Data" --region Global
python filter.py --seniority Entry --has-salary --limit 15

# 3. View stats
python stats.py

# 4. Open the interactive portal locally
python -m http.server 8000
```

---

## 🏢 Tracked Remote-First & Remote-Friendly Companies

All tracked companies are browsable and searchable in [`companies.csv`](companies.csv) and the **Companies Directory** tab on the web portal, with live opening counts automatically updated for companies with public Greenhouse, Lever, or Ashby boards.

---

## 🤝 Contributing

Want to add another remote-first company or public ATS feed? See [CONTRIBUTING.md](CONTRIBUTING.md) or submit via [GitHub Issues](https://github.com/hemant2ai/Remote-Jobs-2026/issues/new/choose).

⭐ **If this helps your remote job search, please star and share it!**
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
