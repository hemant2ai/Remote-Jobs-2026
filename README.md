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
- **Live Remote Openings:** 2408 active remote jobs (509 with salary disclosed • 522 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (54 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1016`), Mid-Level (`916`), Staff / Principal (`426`), Entry / Junior (`45`), Intern (`5`)
- **Top Categories:** Engineering (`715`), Sales & Marketing (`461`), AI & Data (`256`), Cloud & DevOps (`175`), Product & Design (`135`)
- **Feed Sources:** Live: Greenhouse (`1551`), Live: Ashby (`590`), Live: RemoteOK (`90`), Live: Jobicy (`46`), Live: Lever (`43`), Live: WorkingNomads (`34`), Live: Arbeitnow (`20`), Live: Himalayas (`20`), Live: Remotive (`14`)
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
| We Love X GmbH | SEO Manager (m/f/d) | Senior | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.com/jobs/companies/we-love-x-gmbh/seo-manager-berlin-171244) |
| virtual7 GmbH | Practice Lead Public Sector (m/w/d) | Senior | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-practice-lead-public-sector-karlsruhe-19562) |
| virtual7 GmbH | Strategic Account Manager Public Sector (m/w/d) | Senior | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-strategic-account-manager-public-sector-karlsruhe-98021) |
| Univeris | Product Owner | Senior | — | LATAM Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167715-product-owner-5) |
| Turn | CX Associate (Mexico - Remote) | Entry / Junior | — | LATAM Only | 2026-12-06 | [Apply](https://himalayas.app/companies/turn-ai/jobs/cx-associate-mexico-remote?utm_source=api) |
| Trading 212 | AML & Financial Crime Manager | Senior | — | Multi-Region Remote | 2026-12-06 | [Apply](https://jobicy.com/jobs/167738-aml-financial-crime-manager) |
| Trading 212 | Senior Product Manager | Senior | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167734-senior-product-manager-22) |
| Trading 212 | Senior Quality Assurance Engineer | Senior | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167730-senior-quality-assurance-engineer) |
| Time to hire | Freelance Technical Product Owner – Enterprise AI & AWS Cloud (m/w/d) \| Remote | Mid-Level | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.com/jobs/companies/time-to-hire/freelance-technical-product-owner-enterprise-ai-aws-cloud-remote-berlin-302799) |
| SupportYourApp | (fluent Ukrainian and English) Legal Counsel (Lithuania) | Mid-Level | — | Multi-Region Remote | 2026-12-06 | [Apply](https://himalayas.app/companies/supportyourapp/jobs/fluent-ukrainian-and-english-legal-counsel-lithuania?utm_source=api) |
| SEON | Senior Security Engineer | Senior | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167716-senior-security-engineer-7) |
| SEON | Senior AI & ML Engineer - AML Search Quality | Senior | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167709-senior-ai-ml-engineer-aml-search-quality) |
| Pult | Founding Marketing, B2B AI & SaaS (German speaking - m/f/d) | Mid-Level | €45k–€58k | EMEA / Europe Only | 2026-12-06 | [Apply](https://himalayas.app/companies/pult/jobs/founding-marketing-b2b-ai-saas-german-speaking-m-f-d?utm_source=api) |
| Pine Services Group | Acumatica Solutions Consultant | Senior | — | APAC / India Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167766-acumatica-solutions-consultant) |
| Personalbüro U. Herrmann | Portuguese-Speaking Customer Care Specialist – Gaming & Technical Support | Entry / Junior | — | Multi-Region Remote | 2026-12-06 | [Apply](https://himalayas.app/companies/personalburo-u-herrmann/jobs/portuguese-speaking-customer-care-specialist-gaming-technical-support?utm_source=api) |
| Orpyx | Remote Nurse (LVN with Compact Nursing License) Central Time | Mid-Level | $65k–$69k | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/orpyx/jobs/remote-nurse-lvn-with-compact-nursing-license-central-time?utm_source=api) |
| Nebius | System Engineer (Compute Node) | Mid-Level | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167767-system-engineer-compute-node-2) |
| NAXCON GmbH | Safety Manager (m/w/d) | Senior | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://himalayas.app/companies/naxcon-gmbh/jobs/safety-manager-m-w-d?utm_source=api) |
| Motive | Data Analyst II | Mid-Level | — | APAC / India Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167731-data-analyst-ii) |
| Motive | Enterprise Account Executive, Networks | Staff / Principal | — | Americas / Canada | 2026-12-06 | [Apply](https://jobicy.com/jobs/167735-enterprise-account-executive-networks) |
| Mineralys Therapeutics | Senior Director, Analytical Sciences | Staff / Principal | — | Americas / Canada | 2026-12-06 | [Apply](https://jobicy.com/jobs/167754-senior-director-analytical-sciences) |
| Mineralys Therapeutics | Regional Sales Director - Upstate NY | Staff / Principal | — | Americas / Canada | 2026-12-06 | [Apply](https://jobicy.com/jobs/167749-regional-sales-director-upstate-ny) |
| Mineralys Therapeutics | Director, Patient Marketing | Staff / Principal | — | Americas / Canada | 2026-12-06 | [Apply](https://jobicy.com/jobs/167744-director-patient-marketing) |
| micro1 | Intelligence & Surveillance Expert – UK | Senior | $80–$170/hr | EMEA / Europe Only | 2026-12-06 | [Apply](https://himalayas.app/companies/micro1/jobs/intelligence-surveillance-expert-uk?utm_source=api) |
| micro1 | Property Claims and Disaster Inspector | Mid-Level | $20–$60/hr | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/micro1/jobs/property-claims-and-disaster-inspector?utm_source=api) |

*Showing 25 of 2408 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
