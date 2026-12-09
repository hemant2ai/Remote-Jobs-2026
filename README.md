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
- **Last Synced:** 2026-12-09 (UTC)
- **Live Remote Openings:** 2358 active remote jobs (498 with salary disclosed • 511 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (53 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`987`), Mid-Level (`912`), Staff / Principal (`411`), Entry / Junior (`47`), Intern (`1`)
- **Top Categories:** Engineering (`689`), Sales & Marketing (`445`), AI & Data (`251`), Cloud & DevOps (`174`), Product & Design (`128`)
- **Feed Sources:** Live: Greenhouse (`1539`), Live: Ashby (`565`), Live: RemoteOK (`84`), Live: Jobicy (`50`), Live: Lever (`40`), Live: WorkingNomads (`35`), Live: Himalayas (`20`), Live: Remotive (`15`), Live: Arbeitnow (`10`)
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
| veeamsoftware | Senior Account Executive, Enterprise Sales (Public Accounts) | Senior | — | Worldwide / Anywhere | 2026-12-09 | [Apply](https://www.arbeitnow.com/jobs/companies/veeamsoftware/remote-senior-account-executive-enterprise-sales-public-accounts-293105) |
| Tenstorrent | Staff Field Application Engineer, Customer Success | Staff / Principal | $100k–$500k | Multi-Region Remote | 2026-12-09 | [Apply](https://himalayas.app/companies/tenstorrent/jobs/staff-field-application-engineer-customer-success?utm_source=api) |
| Syneos Health India Private Limited | Sr CRA - Sweden, Sponsor-dedicated | Senior | — | Multi-Region Remote | 2026-12-09 | [Apply](https://himalayas.app/companies/syneos-health-india-private-limited/jobs/sr-cra-sweden-sponsor-dedicated?utm_source=api) |
| Stitch Consulting Services, Inc. | Senior Marketing Strategist | Senior | — | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/stitch-consulting-services-inc/jobs/senior-marketing-strategist?utm_source=api) |
| SRI International | Communications Lead (Sci Tech) | Senior | $81.9k–$135.7k | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/sri-international/jobs/communications-lead-sci-tech?utm_source=api) |
| purestorage | System Engineering Manager, Commercial | Senior | — | Worldwide / Anywhere | 2026-12-09 | [Apply](https://www.arbeitnow.com/jobs/companies/purestorage/remote-system-engineering-manager-commercial-298672) |
| purestorage | Director, Systems (Presales) Engineering Strategics - FSI - UK | Staff / Principal | — | Worldwide / Anywhere | 2026-12-09 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/purestorage/remote-director-systems-presales-engineering-strategics-fsi-uk-254241) |
| Opentello | Data Scientist | Mid-Level | $115k–$155k | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/opentello/jobs/data-scientist?utm_source=api) |
| NSTECH | AI Engineer \| Remoto | Mid-Level | — | LATAM Only | 2026-12-09 | [Apply](https://himalayas.app/companies/nstech/jobs/ai-engineer-remoto?utm_source=api) |
| Myriad360 | Field Marketing Manager- Detroit | Senior | — | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/myriad360/jobs/field-marketing-manager-detroit?utm_source=api) |
| Lighthouse IT | Analista de Segurança da Informação Pleno | Mid-Level | — | LATAM Only | 2026-12-09 | [Apply](https://himalayas.app/companies/lighthouse-it/jobs/analista-de-seguranca-da-informacao-pleno?utm_source=api) |
| Leidos | Aerospace Modeling and Simulation Engineer | Entry / Junior | $59.6k–$108.1k | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/leidos/jobs/aerospace-modeling-and-simulation-engineer?utm_source=api) |
| Huntress | Security Operations Analyst | Mid-Level | A$110k–A$140k | APAC / India Only | 2026-12-09 | [Apply](https://himalayas.app/companies/huntress/jobs/security-operations-analyst-4115202646?utm_source=api) |
| hc1 | Project Manager, Solution Implementation | Senior | — | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/hc1/jobs/project-manager-solution-implementation?utm_source=api) |
| Gulf Coast Automation Group | Microsoft 365 Security & Compliance Architect | Senior | $180k–$200k | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/gulf-coast-automation-group/jobs/microsoft-365-security-compliance-architect?utm_source=api) |
| Estácio | PROFESSOR I  A - PSICOLOGIA - VIA CORPVS  - ESTÁCIO AO VIVO | Mid-Level | — | LATAM Only | 2026-12-09 | [Apply](https://himalayas.app/companies/estacio/jobs/professor-i-a-psicologia-via-corpvs-estacio-ao-vivo?utm_source=api) |
| Esmcorp | Functional Specialist / Business Requirements Analyst | Senior | $120k–$130k | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/esmcorp/jobs/functional-specialist-business-requirements-analyst?utm_source=api) |
| Deccan AI | Mobile QA Tester – AI Agent Evaluation (Freelance) | Entry / Junior | $20–$45/hr | Worldwide / Anywhere | 2026-12-09 | [Apply](https://himalayas.app/companies/deccan-ai/jobs/mobile-qa-tester-ai-agent-evaluation-freelance?utm_source=api) |
| ComTec Solutions | Software Engineer | Mid-Level | — | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/comtec-solutions/jobs/software-engineer?utm_source=api) |
| Bright Horizons | Talent Acquisition Partner - FTC | Mid-Level | £33k | EMEA / Europe Only | 2026-12-09 | [Apply](https://himalayas.app/companies/bright-horizons/jobs/talent-acquisition-partner-ftc?utm_source=api) |
| Be.change Consulting | Ingeniero de Datos | Mid-Level | — | Multi-Region Remote | 2026-12-09 | [Apply](https://himalayas.app/companies/be-change-consulting/jobs/ingeniero-de-datos?utm_source=api) |
| Ashby | HR Business Partner, EPD | Mid-Level | $160k–$220k | Worldwide / Anywhere | 2026-12-09 | [Apply](https://jobs.ashbyhq.com/Ashby/ebd055d2-aaa0-4ecc-ad6f-9d284d153db5) |
| Akad Seguros | Engenheiro(a) de Software \| Sênior | Senior | — | LATAM Only | 2026-12-09 | [Apply](https://himalayas.app/companies/akad-seguros/jobs/engenheiro-a-de-software-senior?utm_source=api) |
| Airbnb | Staff Software Engineer, Data Warehouse | Staff / Principal | $212k–$265k | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/airbnb/jobs/staff-software-engineer-data-warehouse?utm_source=api) |
| Workera | Enterprise Account Executive, US | Mid-Level | — | Worldwide / Anywhere | 2026-12-08 | [Apply](https://job-boards.greenhouse.io/workera/jobs/4761852005) |

*Showing 25 of 2358 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
