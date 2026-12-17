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
- **Live Remote Openings:** 2328 active remote jobs (463 with salary disclosed • 508 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (50 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`990`), Mid-Level (`896`), Staff / Principal (`396`), Entry / Junior (`41`), Intern (`5`)
- **Top Categories:** Engineering (`706`), Sales & Marketing (`471`), AI & Data (`228`), Cloud & DevOps (`154`), Product & Design (`128`)
- **Feed Sources:** Live: Greenhouse (`1525`), Live: Ashby (`553`), Live: RemoteOK (`93`), Live: Jobicy (`49`), Live: WorkingNomads (`41`), Live: Himalayas (`20`), Live: Lever (`18`), Live: Arbeitnow (`17`), Live: Remotive (`12`)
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
| Zscaler | Senior Technical Writer | Senior | — | Multi-Region Remote | 2026-12-17 | [Apply](https://jobicy.com/jobs/169651-senior-technical-writer-3) |
| Zscaler | Sales Account Executive -Public Sector | Staff / Principal | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/169648-sales-account-executive-public-sector-2) |
| YNAB | Relentlessly Curious Payments Operations Specialist | Mid-Level | — | Americas / Canada | 2026-12-17 | [Apply](https://www.workingnomads.com/job/go/2104337/) |
| Wikimedia Foundation | Trust & Safety Lead, Product and Community Practice | Senior | — | Worldwide / Anywhere | 2026-12-17 | [Apply](https://job-boards.greenhouse.io/wikimedia/jobs/8473395) |
| Welo Global | Artemis AI Data Rater - English (Canada) | Entry / Junior | $4/hr | APAC / India Only | 2026-12-17 | [Apply](https://himalayas.app/companies/welo-global/jobs/artemis-ai-data-rater-english-canada?utm_source=api) |
| Vercel | Majors Account Executive, DACH | Mid-Level | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://job-boards.greenhouse.io/vercel/jobs/5848322004) |
| VC Lab | Agentic Growth & Conversion Specialist | Mid-Level | $60k–$130k | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/vc-lab/jobs/agentic-growth-conversion-specialist?utm_source=api) |
| Upstart | Capital Management & Stress Testing Manager | Senior | — | Americas / Canada | 2026-12-17 | [Apply](https://careers.upstart.com/jobs?gh_jid=8498995) |
| Toast | Customer Care Tax Expert | Mid-Level | — | Americas / Canada | 2026-12-17 | [Apply](https://jobicy.com/jobs/169629-customer-care-tax-expert-2) |
| Toast | Bilingual Strategic Cuisines Inside Account Executive (Mandarin) | Staff / Principal | — | Americas / Canada | 2026-12-17 | [Apply](https://jobicy.com/jobs/169622-bilingual-strategic-cuisines-inside-account-executive-mandarin-3) |
| Tailscale | Sales Development Representative (Outbound) | Mid-Level | — | Worldwide / Anywhere | 2026-12-17 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4717966005) |
| Tailscale | Senior Forward-Deployed Engineer, Digital & AI Sovereignty | Senior | — | Americas / Canada | 2026-12-17 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4763147005) |
| Strongpoint Partners | Retirement Plan Administrator, (HSR) | Mid-Level | $60k–$70k | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/strongpoint-partners/jobs/retirement-plan-administrator-hsr?utm_source=api) |
| Stripe | AI Transformation Lead, Marketing | Senior | — | Americas / Canada | 2026-12-17 | [Apply](https://stripe.com/jobs/search?gh_jid=8499408) |
| Stripe | Backend Engineer, Developer & End-user Experience Platform | Mid-Level | — | Americas / Canada | 2026-12-17 | [Apply](https://stripe.com/jobs/search?gh_jid=7292520) |
| SPLICE | Data Engineer II (Remote US) | Mid-Level | $95k–$118.7k | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/splicehere/jobs/data-engineer-ii-remote-us?utm_source=api) |
| SoSafe | Head of Customer Marketing | Staff / Principal | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/169644-head-of-customer-marketing-2) |
| Sonatus | Senior Pre-Sales Engineer | Senior | — | APAC / India Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/169635-senior-pre-sales-engineer) |
| Software Mind | [8AB] Full Stack Developer (.NET + Vue3) | Mid-Level | — | LATAM Only | 2026-12-17 | [Apply](https://himalayas.app/companies/software-mind/jobs/8ab-full-stack-developer-net-vue3?utm_source=api) |
| Searoutes | Product Engineer (Web) | Mid-Level | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://www.arbeitnow.com/jobs/companies/searoutes/remote-product-engineer-web-germany-196248) |
| SCAN | Revenue Accounting Specialist - SCAN Temp | Mid-Level | $44–$76/hr | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/scan/jobs/revenue-accounting-specialist-scan-temp?utm_source=api) |
| Samsara | Staff Software Engineer, Cloud Platform | Staff / Principal | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/169660-staff-software-engineer-cloud-platform) |
| Samsara | Sr. Product Marketing Manager | Senior | — | LATAM Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/169659-sr-product-marketing-manager-2) |
| Samsara | Senior Software Engineer, Agentic Customer Platform (Poland, Remote, B2B) | Senior | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/169658-senior-software-engineer-agentic-customer-platform-poland-remote-b2b-3) |
| Samsara | Senior Security Engineer - Enterprise Security | Senior | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://jobicy.com/jobs/169657-senior-security-engineer-enterprise-security-2) |

*Showing 25 of 2328 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
