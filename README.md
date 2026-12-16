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
- **Last Synced:** 2026-12-16 (UTC)
- **Live Remote Openings:** 2327 active remote jobs (467 with salary disclosed • 526 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (51 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`977`), Mid-Level (`906`), Staff / Principal (`400`), Entry / Junior (`40`), Intern (`4`)
- **Top Categories:** Engineering (`711`), Sales & Marketing (`460`), AI & Data (`226`), Cloud & DevOps (`163`), Product & Design (`124`)
- **Feed Sources:** Live: Greenhouse (`1519`), Live: Ashby (`560`), Live: RemoteOK (`90`), Live: Jobicy (`49`), Live: WorkingNomads (`41`), Live: Himalayas (`20`), Live: Arbeitnow (`19`), Live: Lever (`18`), Live: Remotive (`11`)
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
| Zscaler | Commercial Account Executive | Staff / Principal | — | Multi-Region Remote | 2026-12-16 | [Apply](https://jobicy.com/jobs/162480-commercial-account-executive-9) |
| Zscaler | Account Executive, Enterprise | Staff / Principal | — | Multi-Region Remote | 2026-12-16 | [Apply](https://jobicy.com/jobs/162478-account-executive-enterprise-5) |
| water IT Security GmbH | Security Analyst 2nd Lvl (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-16 | [Apply](https://himalayas.app/companies/water-security/jobs/security-analyst-2nd-lvl-m-w-d-7130200521?utm_source=api) |
| VDK Groep B.V. | Teamleider Werktuigbouwkundige Installaties | Mid-Level | — | Multi-Region Remote | 2026-12-16 | [Apply](https://www.arbeitnow.nl/jobs/companies/vdk-groep-bv/remote-teamleider-werktuigbouwkundige-installaties-barneveld-384081) |
| TransPerfect | SEO Specialist | Mid-Level | — | Multi-Region Remote | 2026-12-16 | [Apply](https://www.arbeitnow.com/jobs/companies/transperfect/remote-seo-specialist-berlin-145852) |
| Tether Operations Limited | Head of AI Expansion | Staff / Principal | — | Multi-Region Remote | 2026-12-16 | [Apply](https://himalayas.app/companies/tether-operations-limited/jobs/head-of-ai-expansion?utm_source=api) |
| Temporal Technologies | Staff Developer Advocate, Enterprise - EMEA | Staff / Principal | — | EMEA / Europe Only | 2026-12-16 | [Apply](https://jobicy.com/jobs/162481-staff-developer-advocate-enterprise-emea) |
| Temporal Technologies | Senior Account Executive, New Logo | Senior | — | EMEA / Europe Only | 2026-12-16 | [Apply](https://jobicy.com/jobs/162479-senior-account-executive-new-logo) |
| Temporal Technologies | Senior Account Executive, New Logo (France) | Senior | — | EMEA / Europe Only | 2026-12-16 | [Apply](https://jobicy.com/jobs/162477-senior-account-executive-new-logo-france) |
| Temporal Technologies | Business Development Representative, EMEA | Senior | — | EMEA / Europe Only | 2026-12-16 | [Apply](https://jobicy.com/jobs/162485-business-development-representative-emea-2) |
| Tekmetric | Customer Results Manager II | Senior | — | Americas / Canada | 2026-12-16 | [Apply](https://jobicy.com/jobs/169265-customer-results-manager-ii-2) |
| Sun Coast Sciences | Protocol Review Specialist | Mid-Level | — | Multi-Region Remote | 2026-12-16 | [Apply](https://www.workingnomads.com/job/go/2101778/) |
| Sun Coast Sciences | Appointment Setting Representative | Mid-Level | — | Multi-Region Remote | 2026-12-16 | [Apply](https://www.workingnomads.com/job/go/2101776/) |
| Sun Coast Sciences | Phone Sales Recovery Agent | Mid-Level | — | Multi-Region Remote | 2026-12-16 | [Apply](https://www.workingnomads.com/job/go/2101774/) |
| StackAdapt | Account Executive - Southwest | Staff / Principal | — | Americas / Canada | 2026-12-16 | [Apply](https://jobicy.com/jobs/169264-account-executive-southwest-2) |
| StackAdapt | Account Executive - New York | Staff / Principal | — | Americas / Canada | 2026-12-16 | [Apply](https://jobicy.com/jobs/169259-account-executive-new-york) |
| SPIRIT/21 | Lead Sales Development (w/m/d) - intern | Intern | — | EMEA / Europe Only | 2026-12-16 | [Apply](https://himalayas.app/companies/spirit-21/jobs/lead-sales-development-w-m-d-intern?utm_source=api) |
| Smartsheet | Engineering Manager, Dashboards | Senior | — | Americas / Canada | 2026-12-16 | [Apply](https://jobicy.com/jobs/162422-engineering-manager-dashboards) |
| Smartling | Solution Consultant | Mid-Level | — | Americas / Canada | 2026-12-16 | [Apply](https://jobicy.com/jobs/162468-solution-consultant) |
| SB Energy | Senior Manager, Contracts - Data Center | Senior | — | Americas / Canada | 2026-12-16 | [Apply](https://jobicy.com/jobs/162475-senior-manager-contracts-data-center) |
| Sapio Sciences | Engineering Manager, Customer Support | Senior | — | Americas / Canada | 2026-12-16 | [Apply](https://jobicy.com/jobs/169263-engineering-manager-customer-support) |
| Sapio Sciences | Director, Field Marketing | Staff / Principal | — | Americas / Canada | 2026-12-16 | [Apply](https://jobicy.com/jobs/169258-director-field-marketing-2) |
| resonads GmbH | Direct Response Copywriter - Vollzeit (m/w/d) | Entry / Junior | €4k | EMEA / Europe Only | 2026-12-16 | [Apply](https://himalayas.app/companies/resonads-gmbh/jobs/direct-response-copywriter-vollzeit-m-w-d?utm_source=api) |
| resonads GmbH | Performance-Marketing Manager - Vollzeit (m/w/d) | Senior | €4k | EMEA / Europe Only | 2026-12-16 | [Apply](https://himalayas.app/companies/resonads-gmbh/jobs/performance-marketing-manager-vollzeit-m-w-d?utm_source=api) |
| resonads GmbH | Paid Social Manager - Vollzeit (m/w/d) | Senior | €4k | EMEA / Europe Only | 2026-12-16 | [Apply](https://himalayas.app/companies/resonads-gmbh/jobs/paid-social-manager-vollzeit-m-w-d?utm_source=api) |

*Showing 25 of 2327 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
