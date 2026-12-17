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
- **Live Remote Openings:** 2321 active remote jobs (462 with salary disclosed • 510 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (51 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`986`), Mid-Level (`893`), Staff / Principal (`398`), Entry / Junior (`41`), Intern (`3`)
- **Top Categories:** Engineering (`695`), Sales & Marketing (`463`), AI & Data (`232`), Cloud & DevOps (`158`), Product & Design (`126`)
- **Feed Sources:** Live: Greenhouse (`1528`), Live: Ashby (`555`), Live: RemoteOK (`92`), Live: Jobicy (`44`), Live: WorkingNomads (`40`), Live: Himalayas (`19`), Live: Lever (`18`), Live: Arbeitnow (`13`), Live: Remotive (`12`)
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
| Washington University in St. Louis | Grants Specialist II (Financial Team) - Financial Services | Mid-Level | $53.1k–$90.6k | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/washu/jobs/grants-specialist-ii-financial-team-financial-services?utm_source=api) |
| Terac | Advanced STEM Experts (PhD Level): Scientific Reasoning For AI Training | Senior | — | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/terac/jobs/advanced-stem-experts-phd-level-scientific-reasoning-for-ai-training?utm_source=api) |
| Scale Virtually | AI Implementation & Client Support Specialist | Mid-Level | — | Multi-Region Remote | 2026-12-17 | [Apply](https://himalayas.app/companies/scale-virtually/jobs/ai-implementation-client-support-specialist?utm_source=api) |
| Partner Service SAC | ¡Trabaja desde casa con Claro!/AM/ Full time / Semi Full/ Asesor de Atención al | Entry / Junior | PEN 1.2k–PEN 1.5k | Multi-Region Remote | 2026-12-17 | [Apply](https://himalayas.app/companies/partner-service-sac/jobs/trabaja-desde-casa-con-claro-am-full-time-semi-full-asesor-de-atencion-al?utm_source=api) |
| Pager Health | Senior Recruiter | Senior | $130k–$140k | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/pager-health/jobs/senior-recruiter?utm_source=api) |
| Outcess | Clinical Research Analyst | Mid-Level | — | Multi-Region Remote | 2026-12-17 | [Apply](https://himalayas.app/companies/outcess/jobs/clinical-research-analyst?utm_source=api) |
| Newsweek | QA Engineer | Mid-Level | — | APAC / India Only | 2026-12-17 | [Apply](https://himalayas.app/companies/newsweek/jobs/qa-engineer-134570127?utm_source=api) |
| Nango | Developer Relations (Founding) | Senior | $150k–$220k | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/nango/jobs/developer-relations-founding-4872058637?utm_source=api) |
| Makersite GmbH | Senior Python Backend Engineer (m/f/x) | Senior | — | Multi-Region Remote | 2026-12-17 | [Apply](https://www.arbeitnow.com/jobs/companies/makersite-gmbh/remote-senior-python-backend-engineer-berlin-410738) |
| M-KOPA | Lead Security Engineer | Senior | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://himalayas.app/companies/m-kopa/jobs/lead-security-engineer-7073883780?utm_source=api) |
| LeTueLezioni | Insegnante per Dare Lezioni Private - Liceo Scientifico | Entry / Junior | — | Multi-Region Remote | 2026-12-17 | [Apply](https://himalayas.app/companies/letuelezioni/jobs/insegnante-per-dare-lezioni-private-liceo-scientifico-139022838?utm_source=api) |
| Kong | Staff Solutions Engineer, UK (AI Connectivity) | Staff / Principal | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://himalayas.app/companies/kong/jobs/staff-solutions-engineer-uk-ai-connectivity?utm_source=api) |
| Jerry | Senior Conversion Copywriter, Growth | Senior | $120k–$165k | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/jerry/jobs/senior-conversion-copywriter-growth-9523384719?utm_source=api) |
| Jerry | Senior Associate, Business Operations (growth-stage startup) | Entry / Junior | $140k–$160k | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/jerry/jobs/senior-associate-business-operations-growth-stage-startup-1416111250?utm_source=api) |
| Humana | Associate Director, Quality Engineering | Entry / Junior | $142.3k–$195.7k | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/humana/jobs/associate-director-quality-engineering?utm_source=api) |
| Hilobyaktiia | Machine Learning Engineer (m/f/d) | Mid-Level | — | EMEA / Europe Only | 2026-12-17 | [Apply](https://www.arbeitnow.com/jobs/companies/hilobyaktiia/remote-machine-learning-engineer-germany-122102) |
| Dojo Five | Staff Electrical Engineer \| 1099 Independent Contractor | Staff / Principal | — | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/dojo-five/jobs/staff-electrical-engineer-1099-independent-contractor?utm_source=api) |
| Distribusion Technologies | Engineering Manager, Infrastructure & Operations (all genders) | Senior | — | Multi-Region Remote | 2026-12-17 | [Apply](https://www.arbeitnow.com/jobs/companies/distribusion-technologies/remote-engineering-manager-infrastructure-operations-all-genders-berlin-445616) |
| Distribusion Technologies | Senior Application Security Engineer (all genders) | Senior | — | Multi-Region Remote | 2026-12-17 | [Apply](https://www.arbeitnow.com/jobs/companies/distribusion-technologies/remote-senior-application-security-engineer-all-genders-berlin-332780) |
| Distribusion Technologies | Lead Technical Product Manager, Rail Integrations (all genders) | Senior | — | Multi-Region Remote | 2026-12-17 | [Apply](https://www.arbeitnow.com/jobs/companies/distribusion-technologies/remote-lead-technical-product-manager-rail-integrations-all-genders-berlin-466274) |
| Davidson Hospitality Group | Remote Reservations Agent | Mid-Level | — | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/davidson-hospitality-group/jobs/remote-reservations-agent?utm_source=api) |
| Clera | Senior Account Executive | Senior | $140k–$200k | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/clera/jobs/senior-account-executive?utm_source=api) |
| Bjak | Engineering Manager - AI Payments App | Senior | — | APAC / India Only | 2026-12-17 | [Apply](https://himalayas.app/companies/bjak/jobs/engineering-manager-ai-payments-app-9014707583?utm_source=api) |
| Auraport UG | Recruiter (m/w/d) für die Eisenbahn gesucht! | Mid-Level | — | Multi-Region Remote | 2026-12-17 | [Apply](https://www.arbeitnow.com/jobs/companies/auraport-ug/recruiter-fur-die-eisenbahn-gesucht-berlin-498087) |
| Allara Health | 1099 Telehealth Internal/Family Medicine MD/DO \| Flexible Schedule | Senior | — | Americas / Canada | 2026-12-17 | [Apply](https://himalayas.app/companies/allara-health/jobs/1099-telehealth-internal-family-medicine-md-do-flexible-schedule?utm_source=api) |

*Showing 25 of 2321 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
