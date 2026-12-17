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
- **Last Synced:** 2026-12-17 (UTC)
- **Live Remote Openings:** 2329 active remote jobs (463 with salary disclosed • 511 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (51 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`982`), Mid-Level (`897`), Staff / Principal (`404`), Entry / Junior (`43`), Intern (`3`)
- **Top Categories:** Engineering (`710`), Sales & Marketing (`473`), AI & Data (`228`), Cloud & DevOps (`153`), Product & Design (`128`)
- **Feed Sources:** Live: Greenhouse (`1529`), Live: Ashby (`554`), Live: RemoteOK (`93`), Live: Jobicy (`49`), Live: WorkingNomads (`41`), Live: Himalayas (`20`), Live: Lever (`18`), Live: Arbeitnow (`13`), Live: Remotive (`12`)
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
| Zscaler | Senior Sales Engineer - Italy | Senior | — | Multi-Region Remote | 2026-12-17 | [Apply](https://jobicy.com/jobs/162586-senior-sales-engineer-italy) |
| Zscaler | Senior Sales Engineer - Germany | Senior | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/162584-senior-sales-engineer-germany) |
| Zscaler | Staff Backend Developer - Threat Intelligence | Staff / Principal | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/162597-staff-backend-developer-threat-intelligence) |
| Zscaler | Senior Sales Engineer - UK | Senior | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/162592-senior-sales-engineer-uk) |
| Zscaler | Senior Sales Engineer, Public Sector - Germany | Senior | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/162590-senior-sales-engineer-public-sector-germany) |
| YNAB | Relentlessly Curious Payments Operations Specialist | Mid-Level | — | Americas / Canada | 2026-12-17 | [Apply](https://www.workingnomads.com/job/go/2104337/) |
| World Bicycle Relief | Grant Accounting Manager | Senior | — | Multi-Region Remote | 2026-12-17 | [Apply](https://himalayas.app/companies/world-bicycle-relief/jobs/grant-accounting-manager?utm_source=api) |
| VosCours | Copy of Professeur de Maths - Enseignant cours particuliers | Mid-Level | €12–€28/hr | EMEA / Europe Only | 2026-12-17 | [Apply](https://himalayas.app/companies/voscours/jobs/copy-of-professeur-de-maths-enseignant-cours-particuliers?utm_source=api) |
| Vital Virtuals LLC | MEDICAL VIRTUAL ASSISTANT | Mid-Level | $5–$6/hr | Multi-Region Remote | 2026-12-17 | [Apply](https://himalayas.app/companies/vital-virtuals-llc/jobs/medical-virtual-assistant?utm_source=api) |
| Vantage | Senior Engineer, AI & Data Platform | Senior | — | Americas / Canada | 2026-12-17 | [Apply](https://jobicy.com/jobs/169514-senior-engineer-ai-data-platform) |
| Vality One Recruitment GmbH | Technical Sales Manager – Composites (gn) (gn) | Senior | — | Multi-Region Remote | 2026-12-17 | [Apply](https://www.arbeitnow.com/jobs/companies/vality-one-recruitment-gmbh/technical-sales-manager-composites-gn-gn-munich-175115) |
| Valdera | Customer Success Manager (North America) | Senior | — | Americas / Canada | 2026-12-17 | [Apply](https://jobicy.com/jobs/169516-customer-success-manager-north-america-2) |
| UpCodes | Senior Sales Development Representative | Senior | — | Americas / Canada | 2026-12-17 | [Apply](https://jobicy.com/jobs/162671-senior-sales-development-representative) |
| Unison | Salesforce Administrator | Mid-Level | — | Americas / Canada | 2026-12-17 | [Apply](https://jobicy.com/jobs/169515-salesforce-administrator-4) |
| Truelogic | Senior Back-End Engineer (.NET/Azure) - Creative, Media & Social (DR) | Senior | — | LATAM Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/169513-senior-back-end-engineer-net-azure-creative-media-social-dr) |
| TokPortal | Freelance TikTok Account Setup Assistant | Entry / Junior | — | Americas / Canada | 2026-12-17 | [Apply](https://jobicy.com/jobs/169508-freelance-tiktok-account-setup-assistant) |
| Temporal Technologies | Senior Account Executive, Growth | Senior | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/162696-senior-account-executive-growth) |
| Temporal Technologies | Manager, Developer Advocacy (EMEA) | Senior | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/162709-manager-developer-advocacy-emea) |
| Temporal Technologies | Sales Director, Commercial | Staff / Principal | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/162706-sales-director-commercial) |
| Temporal Technologies | Staff Product Manager, Self-Hosted and Connected Temporal | Staff / Principal | — | Americas / Canada | 2026-12-17 | [Apply](https://jobicy.com/jobs/162622-staff-product-manager-self-hosted-and-connected-temporal) |
| Temporal Technologies | Account Executive, Commercial New Logo | Staff / Principal | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/162616-account-executive-commercial-new-logo) |
| Tekmetric | Director of Talent Development | Staff / Principal | — | Americas / Canada | 2026-12-17 | [Apply](https://jobicy.com/jobs/169518-director-of-talent-development) |
| StackAdapt | VP, Sales EMEA | Staff / Principal | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/162715-vp-sales-emea) |
| Social Influence LLC | Sales Executive | Staff / Principal | — | Americas / Canada | 2026-12-17 | [Apply](https://jobicy.com/jobs/162621-sales-executive) |
| Rimini Street, Inc | Sr. Solution Engineer, AMS | Senior | — | APAC / India Only | 2026-12-17 | [Apply](https://himalayas.app/companies/rimini-street-inc/jobs/sr-solution-engineer-ams-5290536730?utm_source=api) |

*Showing 25 of 2329 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
