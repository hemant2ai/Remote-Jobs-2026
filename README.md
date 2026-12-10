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
- **Last Synced:** 2026-12-10 (UTC)
- **Live Remote Openings:** 2340 active remote jobs (496 with salary disclosed • 519 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (52 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`979`), Mid-Level (`905`), Staff / Principal (`407`), Entry / Junior (`48`), Intern (`1`)
- **Top Categories:** Engineering (`701`), Sales & Marketing (`444`), AI & Data (`241`), Cloud & DevOps (`175`), Product & Design (`124`)
- **Feed Sources:** Live: Greenhouse (`1539`), Live: Ashby (`571`), Live: RemoteOK (`91`), Live: Jobicy (`38`), Live: WorkingNomads (`35`), Live: Himalayas (`20`), Live: Lever (`19`), Live: Remotive (`14`), Live: Arbeitnow (`13`)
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
| Ziff Davis | PR Associate | Entry / Junior | $75k–$85k | Americas / Canada | 2026-12-10 | [Apply](https://himalayas.app/companies/ziff-davis/jobs/pr-associate?utm_source=api) |
| YipitData | Manager, Sales Development | Senior | $110k–$120k | Americas / Canada | 2026-12-10 | [Apply](https://himalayas.app/companies/yipitdata/jobs/manager-sales-development?utm_source=api) |
| WilkinGuttenplan, P.C. | Tax Senior, Professional & Financial Services - Fully Remote or Hybrid | Senior | $88k–$115k | Americas / Canada | 2026-12-10 | [Apply](https://himalayas.app/companies/wilkinguttenplan-p-c/jobs/tax-senior-professional-financial-services-fully-remote-or-hybrid?utm_source=api) |
| Welo Global | Korean Metadata Specialist in Japan | Mid-Level | — | APAC / India Only | 2026-12-10 | [Apply](https://jobicy.com/jobs/159536-korean-metadata-specialist-in-japan) |
| Welo Global | Hydrus - Session Director - English (British) - V2 | Staff / Principal | — | EMEA / Europe Only | 2026-12-10 | [Apply](https://jobicy.com/jobs/159682-hydrus-session-director-english-british-v2) |
| Virtus Recursos Humanos | Tech Lead / Arquiteto – Staff | Staff / Principal | — | LATAM Only | 2026-12-10 | [Apply](https://himalayas.app/companies/virtus-recursos-humanos/jobs/tech-lead-arquiteto-staff?utm_source=api) |
| Transparent Energy | Marketing Campaign Manager | Senior | $100k–$120k | Americas / Canada | 2026-12-10 | [Apply](https://himalayas.app/companies/transparent-energy/jobs/marketing-campaign-manager?utm_source=api) |
| Tines | Senior Partner Sales Manager | Senior | $250k–$295k | Americas / Canada | 2026-12-10 | [Apply](https://himalayas.app/companies/tines/jobs/senior-partner-sales-manager?utm_source=api) |
| Tenda Negocios Imobiliarios S.A. | ESTAGIÁRIO JURÍDICO IMOBILIÁRIO | Entry / Junior | BRL 1.5k | LATAM Only | 2026-12-10 | [Apply](https://himalayas.app/companies/tenda-negocios-imobiliarios-s-a/jobs/estagiario-juridico-imobiliario?utm_source=api) |
| TELUS Digital | Personalized Internet Assessor - Spanish Speaker in ES | Mid-Level | — | EMEA / Europe Only | 2026-12-10 | [Apply](https://www.workingnomads.com/job/go/2065529/) |
| TELUS Digital | Personalized Internet Assessor - Spanish Speaker in US | Mid-Level | — | Americas / Canada | 2026-12-10 | [Apply](https://www.workingnomads.com/job/go/2086785/) |
| Teleport | Senior Site Reliability Engineer - AUS | Senior | — | APAC / India Only | 2026-12-10 | [Apply](https://jobicy.com/jobs/168280-senior-site-reliability-engineer-aus) |
| Supabase | Software Engineer - Spark (APAC) | Mid-Level | — | APAC / India Only | 2026-12-10 | [Apply](https://jobs.ashbyhq.com/supabase/b75ba81e-54cc-4393-a575-bc41776b0113) |
| Splash Financial | Senior Operations System Specialist | Senior | $82k–$120k | Americas / Canada | 2026-12-10 | [Apply](https://himalayas.app/companies/splash-financial/jobs/senior-operations-system-specialist?utm_source=api) |
| Spin Technology | Pre-sales Solutions Engineer (Europe-based) | Staff / Principal | — | EMEA / Europe Only | 2026-12-10 | [Apply](https://jobicy.com/jobs/168262-pre-sales-solutions-engineer-europe-based) |
| Skillsoft | Learning Solutions Partner | Staff / Principal | — | EMEA / Europe Only | 2026-12-10 | [Apply](https://jobicy.com/jobs/168263-learning-solutions-partner-2) |
| Signifyd | Senior Risk Intelligence Analyst | Senior | — | Americas / Canada | 2026-12-10 | [Apply](https://jobicy.com/jobs/168255-senior-risk-intelligence-analyst) |
| Ruby Labs | US Tax and Accounting Specialist (CPA / EA), Part-time | Mid-Level | — | EMEA / Europe Only | 2026-12-10 | [Apply](https://jobicy.com/jobs/168286-us-tax-and-accounting-specialist-cpa-ea-part-time) |
| Rocket Money | Business Operations Manager - Deposit Products | Senior | — | Americas / Canada | 2026-12-10 | [Apply](https://jobicy.com/jobs/168253-business-operations-manager-deposit-products) |
| Quince | Senior Manager, Global Raw Materials Procurement - Leather | Senior | — | EMEA / Europe Only | 2026-12-10 | [Apply](https://jobicy.com/jobs/168290-senior-manager-global-raw-materials-procurement-leather) |
| Proxify | Senior Cybersecurity Engineer | Senior | — | Multi-Region Remote | 2026-12-10 | [Apply](https://www.workingnomads.com/job/go/2086726/) |
| Proxify | Senior Backend Developer (Python) | Senior | — | Multi-Region Remote | 2026-12-10 | [Apply](https://www.workingnomads.com/job/go/2086725/) |
| Proxify | Senior DevSecOps Engineer (Cloud & Application Security) | Senior | — | Multi-Region Remote | 2026-12-10 | [Apply](https://www.workingnomads.com/job/go/2086723/) |
| Proxify | Senior Data Scientist (Analytics & dbt) | Senior | — | Multi-Region Remote | 2026-12-10 | [Apply](https://www.workingnomads.com/job/go/2086718/) |
| Proxify | Senior Data Engineer (PySpark & Cloud Data Platforms) | Senior | — | Multi-Region Remote | 2026-12-10 | [Apply](https://www.workingnomads.com/job/go/2086697/) |

*Showing 25 of 2340 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
