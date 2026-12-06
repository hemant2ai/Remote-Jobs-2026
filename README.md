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
- **Last Synced:** 2026-12-06 (UTC)
- **Live Remote Openings:** 2397 active remote jobs (506 with salary disclosed • 516 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (54 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1015`), Mid-Level (`911`), Staff / Principal (`422`), Entry / Junior (`46`), Intern (`3`)
- **Top Categories:** Engineering (`708`), Sales & Marketing (`465`), AI & Data (`251`), Cloud & DevOps (`176`), Product & Design (`134`)
- **Feed Sources:** Live: Greenhouse (`1551`), Live: Ashby (`590`), Live: RemoteOK (`90`), Live: Jobicy (`47`), Live: Lever (`43`), Live: WorkingNomads (`34`), Live: Himalayas (`20`), Live: Remotive (`14`), Live: Arbeitnow (`8`)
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
| Zscaler | Regional Sales Operations Manager | Senior | $127.4k–$182k | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/zscaler/jobs/regional-sales-operations-manager?utm_source=api) |
| Walmart - Internal | (USA) Senior Manager, Technology Operations - AI Insights & Recommendations (AIR | Senior | $90k–$216k | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/walmart-com/jobs/usa-senior-manager-technology-operations-ai-insights-recommendations-air?utm_source=api) |
| Walmart - Internal | (USA) Senior Manager, Advanced Analytics | Senior | $90k–$180k | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/walmart-com/jobs/usa-senior-manager-advanced-analytics-7046381531?utm_source=api) |
| VertiGIS Group | Principal Test Engineer | Staff / Principal | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/vertigis-group/remote-principal-test-engineer-cambridge-399523) |
| Valdera | Senior Manager, Value Creation (Europe) | Senior | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167778-senior-manager-value-creation-europe) |
| Valdera | Customer Success Manager (Europe) | Senior | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167773-customer-success-manager-europe-2) |
| USA The Nature Conservancy | Senior Technical Policy Associate | Entry / Junior | $77.8k–$93.6k | EMEA / Europe Only | 2026-12-06 | [Apply](https://himalayas.app/companies/usa-the-nature-conservancy/jobs/senior-technical-policy-associate?utm_source=api) |
| University of California, Irvine | Senior Access Representative - Radiology Call Center - FT - Day - Remote | Senior | — | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/university-of-california-irvine/jobs/senior-access-representative-radiology-call-center-ft-day-remote?utm_source=api) |
| Turnover Recruitment GmbH | Remote Werkstudent:in AI, Automatisierung & Business Development (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.com/jobs/companies/turnover-recruitment-gmbh/remote-werkstudentin-ai-automatisierung-business-development-berlin-142649) |
| Trading 212 | AML & Financial Crime Manager | Senior | — | Multi-Region Remote | 2026-12-06 | [Apply](https://jobicy.com/jobs/167738-aml-financial-crime-manager) |
| Trading 212 | Senior Product Manager | Senior | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167734-senior-product-manager-22) |
| Trading 212 | Senior Quality Assurance Engineer | Senior | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167730-senior-quality-assurance-engineer) |
| Teleport | Site Reliability Engineer (Forward Deployed) | Mid-Level | — | Americas / Canada | 2026-12-06 | [Apply](https://jobicy.com/jobs/167781-site-reliability-engineer-forward-deployed) |
| Teleport | Senior Backend Engineer | Senior | — | Americas / Canada | 2026-12-06 | [Apply](https://jobicy.com/jobs/167777-senior-backend-engineer-20) |
| SolarWinds | Solutions Architect | Staff / Principal | — | Multi-Region Remote | 2026-12-06 | [Apply](https://jobicy.com/jobs/167782-solutions-architect-6) |
| SolarWinds | Senior Account Manager -Federal Government Sales Australia | Senior | — | APAC / India Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167780-senior-account-manager-federal-government-sales-australia) |
| SolarWinds | Federal Government Sales Account Manager -Canberra | Senior | — | APAC / India Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167776-federal-government-sales-account-manager-canberra) |
| robusta | Motion Designer - Remote - RTG (Immediate Hire) | Mid-Level | — | Multi-Region Remote | 2026-12-06 | [Apply](https://himalayas.app/companies/robusta/jobs/motion-designer-remote-rtg-immediate-hire?utm_source=api) |
| Rithum | Partner Executive | Staff / Principal | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167774-partner-executive) |
| RELX | Legal Engineer- Workflows Specialist | Senior | $126.9k–$211.5k | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/relx/jobs/legal-engineer-workflows-specialist?utm_source=api) |
| Pine Services Group | Acumatica Solutions Consultant | Senior | — | APAC / India Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167766-acumatica-solutions-consultant) |
| Nebius | System Engineer (Compute Node) | Mid-Level | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167767-system-engineer-compute-node-2) |
| Motive | Data Analyst II | Mid-Level | — | APAC / India Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167731-data-analyst-ii) |
| Motive | Enterprise Account Executive, Networks | Staff / Principal | — | Americas / Canada | 2026-12-06 | [Apply](https://jobicy.com/jobs/167735-enterprise-account-executive-networks) |
| Mineralys Therapeutics | Senior Director, Analytical Sciences | Staff / Principal | — | Americas / Canada | 2026-12-06 | [Apply](https://jobicy.com/jobs/167754-senior-director-analytical-sciences) |

*Showing 25 of 2397 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
