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
- **Last Synced:** 2026-12-07 (UTC)
- **Live Remote Openings:** 2391 active remote jobs (495 with salary disclosed • 513 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (54 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1003`), Mid-Level (`920`), Staff / Principal (`416`), Entry / Junior (`45`), Intern (`7`)
- **Top Categories:** Engineering (`699`), Sales & Marketing (`458`), AI & Data (`251`), Cloud & DevOps (`179`), Product & Design (`133`)
- **Feed Sources:** Live: Greenhouse (`1546`), Live: Ashby (`584`), Live: RemoteOK (`87`), Live: Jobicy (`49`), Live: Lever (`40`), Live: WorkingNomads (`34`), Live: Himalayas (`20`), Live: Arbeitnow (`17`), Live: Remotive (`14`)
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
| Workera | Customer Success Associate (Technical Implementation) - India | Entry / Junior | — | Worldwide / Anywhere | 2026-12-07 | [Apply](https://job-boards.greenhouse.io/workera/jobs/4760242005) |
| WE venture | Gründer:in im Inkubator für Klima und Gemeinwohl | Mid-Level | — | Multi-Region Remote | 2026-12-07 | [Apply](https://www.arbeitnow.com/jobs/companies/we-venture/grunderin-im-inkubator-fur-klima-und-gemeinwohl-berlin-296089) |
| Walmart - Internal | Senior Data Scientist | Senior | $117k–$234k | Americas / Canada | 2026-12-07 | [Apply](https://himalayas.app/companies/walmart-com/jobs/senior-data-scientist-7708361524?utm_source=api) |
| Vigil | Senior Data Engineer GCP | Senior | — | LATAM Only | 2026-12-07 | [Apply](https://himalayas.app/companies/vigil/jobs/senior-data-engineer-gcp?utm_source=api) |
| Vercel | Customer Support Engineer | Mid-Level | — | APAC / India Only | 2026-12-07 | [Apply](https://job-boards.greenhouse.io/vercel/jobs/6230763004) |
| Twilio | Machine Learning Engineer 4 | Senior | — | Americas / Canada | 2026-12-07 | [Apply](https://jobicy.com/jobs/167936-machine-learning-engineer-4-2) |
| Twilio | Machine Learning Engineer 2 | Mid-Level | — | Americas / Canada | 2026-12-07 | [Apply](https://jobicy.com/jobs/167933-machine-learning-engineer-2-2) |
| Twilio | Digital Sales Representative - Expansion | Senior | — | Americas / Canada | 2026-12-07 | [Apply](https://jobicy.com/jobs/167930-digital-sales-representative-expansion) |
| Twilio | Developer Software Engineer, P2 | Mid-Level | — | Americas / Canada | 2026-12-07 | [Apply](https://jobicy.com/jobs/167925-developer-software-engineer-p2) |
| Twilio | Developer Evangelist | Mid-Level | — | Americas / Canada | 2026-12-07 | [Apply](https://jobicy.com/jobs/167921-developer-evangelist) |
| TRM Labs | Threat Intelligence Analyst, Asset Tracer | Senior | — | Americas / Canada | 2026-12-07 | [Apply](https://jobicy.com/jobs/167906-threat-intelligence-analyst-asset-tracer) |
| TRM Labs | Threat Intelligence Analyst, Money Laundering Networks | Staff / Principal | — | Americas / Canada | 2026-12-07 | [Apply](https://jobicy.com/jobs/167900-threat-intelligence-analyst-money-laundering-networks) |
| TRM Labs | Customer Success Manager, Public Sector EMEA (French Speaking) | Senior | — | EMEA / Europe Only | 2026-12-07 | [Apply](https://jobicy.com/jobs/167893-customer-success-manager-public-sector-emea-french-speaking) |
| Teya | Field Sales Representative - Doncaster | Mid-Level | — | EMEA / Europe Only | 2026-12-07 | [Apply](https://jobicy.com/jobs/167894-field-sales-representative-doncaster) |
| Terra | Digital Strategist | Mid-Level | $100k–$140k | Americas / Canada | 2026-12-07 | [Apply](https://himalayas.app/companies/terra/jobs/digital-strategist?utm_source=api) |
| Teleport | Senior Backend Engineer - Performance - UK | Senior | — | EMEA / Europe Only | 2026-12-07 | [Apply](https://jobicy.com/jobs/167891-senior-backend-engineer-performance-uk) |
| Suvoda | Contractor- Global Study Coordinator (Hungarian&French) | Mid-Level | — | Multi-Region Remote | 2026-12-07 | [Apply](https://himalayas.app/companies/suvoda/jobs/contractor-global-study-coordinator-hungarian-french?utm_source=api) |
| Stripe | People Process Optimization Specialist | Mid-Level | — | Multi-Region Remote | 2026-12-07 | [Apply](https://stripe.com/jobs/search?gh_jid=8386608) |
| Seegrid | Field Operations Engineer - Pittsburgh, PA | Mid-Level | — | Americas / Canada | 2026-12-07 | [Apply](https://himalayas.app/companies/seegrid/jobs/field-operations-engineer-pittsburgh-pa?utm_source=api) |
| RightHand Robotics | Robotics Field Engineer/Technician, EU | Mid-Level | €50k–€90k | EMEA / Europe Only | 2026-12-07 | [Apply](https://himalayas.app/companies/righthand-robotics/jobs/robotics-field-engineer-technician-eu?utm_source=api) |
| RecruitMyMom | Bookkeeper and CIPC Administrator | Mid-Level | — | Multi-Region Remote | 2026-12-07 | [Apply](https://himalayas.app/companies/recruitmymom/jobs/bookkeeper-and-cipc-administrator?utm_source=api) |
| PostHog | Growth Marketer | Mid-Level | — | Worldwide / Anywhere | 2026-12-07 | [Apply](https://jobs.ashbyhq.com/PostHog/d7d97802-bff0-4b4a-afb2-186f719bc7df) |
| Polara | Founding Engineer @ AI Legal Tech (m/f/d) | Mid-Level | — | Multi-Region Remote | 2026-12-07 | [Apply](https://www.arbeitnow.com/jobs/companies/polara/founding-engineer-at-ai-legal-tech-berlin-327121) |
| Pigment | Enterprise Account Executive - Iberia | Staff / Principal | — | EMEA / Europe Only | 2026-12-07 | [Apply](https://jobicy.com/jobs/167948-enterprise-account-executive-iberia-3) |
| Pigment | Enterprise Account Executive - Benelux | Staff / Principal | — | EMEA / Europe Only | 2026-12-07 | [Apply](https://jobicy.com/jobs/167945-enterprise-account-executive-benelux-3) |

*Showing 25 of 2391 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
