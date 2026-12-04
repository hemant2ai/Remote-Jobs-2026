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
- **Last Synced:** 2026-12-04 (UTC)
- **Live Remote Openings:** 2490 active remote jobs (507 with salary disclosed • 532 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (56 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1067`), Mid-Level (`936`), Staff / Principal (`429`), Entry / Junior (`54`), Intern (`4`)
- **Top Categories:** Engineering (`714`), Sales & Marketing (`490`), AI & Data (`278`), Cloud & DevOps (`175`), Operations & People (`134`)
- **Feed Sources:** Live: Greenhouse (`1623`), Live: Ashby (`589`), Live: RemoteOK (`90`), Live: Jobicy (`50`), Live: Lever (`44`), Live: WorkingNomads (`36`), Live: Arbeitnow (`24`), Live: Himalayas (`20`), Live: Remotive (`14`)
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
| Zscaler | Senior Partner Sales Specialist | Senior | — | Multi-Region Remote | 2026-12-04 | [Apply](https://jobicy.com/jobs/166978-senior-partner-sales-specialist) |
| Zscaler | Regional Sales Director | Staff / Principal | — | Multi-Region Remote | 2026-12-04 | [Apply](https://jobicy.com/jobs/166976-regional-sales-director-4) |
| Wepclinical | Senior Clinical Research Associate (Netherlands) | Entry / Junior | — | Worldwide / Anywhere | 2026-12-04 | [Apply](https://www.arbeitnow.nl/jobs/companies/wepclinical/remote-senior-clinical-research-associate-netherlands-109725) |
| Vocal Media | Social Media Fellow | Staff / Principal | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/166938-social-media-fellow) |
| Vocal Media | Part-Time Social Media Editor | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/166933-part-time-social-media-editor) |
| Vio | Quality Platform Lead | Senior | — | Worldwide / Anywhere | 2026-12-04 | [Apply](https://www.arbeitnow.nl/jobs/companies/vio/remote-quality-platform-lead-439167) |
| Vio | Workforce Planning Expert | Mid-Level | — | Worldwide / Anywhere | 2026-12-04 | [Apply](https://www.arbeitnow.nl/jobs/companies/vio/remote-workforce-planning-expert-288669) |
| Tretmann | Werkstudent Influencer Marketing (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-04 | [Apply](https://www.arbeitnow.com/jobs/companies/tretmann/werkstudent-influencer-marketing-berlin-61978) |
| Thinkific | Senior Software Development Engineer in Test (SDET) | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/166947-senior-software-development-engineer-in-test-sdet-3) |
| Temporal Technologies | Director of Engineering, Compute | Staff / Principal | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/166935-director-of-engineering-compute) |
| Temporal Technologies | Senior Staff Engineer, Open Source Server | Staff / Principal | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/166930-senior-staff-engineer-open-source-server) |
| Team Carney | Deputy Instructional Systems Designer / Course Production Lead | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://himalayas.app/companies/team-carney/jobs/deputy-instructional-systems-designer-course-production-lead?utm_source=api) |
| Socure | Lead Program Manager, AI & Work Transformation | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/166955-lead-program-manager-ai-work-transformation) |
| Socure | Post-Sales Associate Solution Consultant, SLED (West) | Entry / Junior | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/166949-post-sales-associate-solution-consultant-sled-west) |
| Socure | Senior Technical Program Manager, Partner Ecosystem | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/166940-senior-technical-program-manager-partner-ecosystem) |
| Simple Software Solutions Group | Sr. SAP MRO Functional Consultant – A & D - Remote | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://himalayas.app/companies/simple-software-solutions-group/jobs/sr-sap-mro-functional-consultant-a-d-remote?utm_source=api) |
| Serval | Senior Field Marketing Manager, Public Sector | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/166953-senior-field-marketing-manager-public-sector-2) |
| Serval | Solutions Engineer, Strategic | Staff / Principal | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/166944-solutions-engineer-strategic) |
| Serotonin | AI Infra Engineer | Mid-Level | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/166945-ai-infra-engineer) |
| SafetyChain Software, Inc. | Senior Enterprise Account Executive | Senior | $150k | Americas / Canada | 2026-12-04 | [Apply](https://himalayas.app/companies/safetychain-software-inc/jobs/senior-enterprise-account-executive-2579590558?utm_source=api) |
| Pylon | Account Manager | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/166946-account-manager-24) |
| Ochsner Health | Snowflake Architect | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://himalayas.app/companies/ochsner-health/jobs/snowflake-architect?utm_source=api) |
| Novalink Solutions  LLC | HR/IS Intern | Intern | — | Americas / Canada | 2026-12-04 | [Apply](https://himalayas.app/companies/novalink-solutions-llc/jobs/hr-is-intern?utm_source=api) |
| NielsenIQ | Associate Client Manager - Retail | Entry / Junior | $69.8k–$84k | Americas / Canada | 2026-12-04 | [Apply](https://himalayas.app/companies/nielseniq/jobs/associate-client-manager-retail?utm_source=api) |
| Nestlé Foods | Procurement Category Management Manager - Marketing (Holbrook, NY, US, 11741) | Senior | $125k–$145k | Americas / Canada | 2026-12-04 | [Apply](https://himalayas.app/companies/nestle-foods/jobs/procurement-category-management-manager-marketing-holbrook-ny-us-11741?utm_source=api) |

*Showing 25 of 2490 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
