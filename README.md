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
- **Last Synced:** 2026-11-29 (UTC)
- **Live Remote Openings:** 2524 active remote jobs (557 with salary disclosed • 528 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (55 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1071`), Mid-Level (`978`), Staff / Principal (`432`), Entry / Junior (`39`), Intern (`4`)
- **Top Categories:** Engineering (`733`), Sales & Marketing (`499`), AI & Data (`277`), Cloud & DevOps (`171`), Product & Design (`139`)
- **Feed Sources:** Live: Greenhouse (`1621`), Live: Ashby (`656`), Live: RemoteOK (`93`), Live: Jobicy (`47`), Live: WorkingNomads (`33`), Live: Lever (`21`), Live: Himalayas (`20`), Live: Arbeitnow (`18`), Live: Remotive (`15`)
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
| Zscaler | Staff DevOps Engineer, AI Security | Staff / Principal | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164781-staff-devops-engineer-ai-security) |
| Zscaler | Sales Account Executive | Staff / Principal | — | Multi-Region Remote | 2026-11-29 | [Apply](https://jobicy.com/jobs/164776-sales-account-executive-3) |
| Zscaler | Principal Speciality Sales Engineer - UK | Staff / Principal | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164771-principal-speciality-sales-engineer-uk) |
| Viseven | Product Manager (with pharma/life sciences background) | Senior | — | APAC / India Only | 2026-11-29 | [Apply](https://himalayas.app/companies/viseven/jobs/product-manager-with-pharma-life-sciences-background-3105633404?utm_source=api) |
| Veremark | Account Manager | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://himalayas.app/companies/veremark/jobs/account-manager?utm_source=api) |
| veeamsoftware | Senior Counsel, EMEA Employment | Senior | — | Worldwide / Anywhere | 2026-11-29 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/veeamsoftware/remote-senior-counsel-emea-employment-434831) |
| Vantage | Account Manager | Senior | — | Americas / Canada | 2026-11-29 | [Apply](https://jobicy.com/jobs/164811-account-manager-20) |
| Vantage | Customer Success Manager | Senior | — | Americas / Canada | 2026-11-29 | [Apply](https://jobicy.com/jobs/164805-customer-success-manager-68) |
| Sunbit | Manager, Credit Card Risk | Senior | — | Americas / Canada | 2026-11-29 | [Apply](https://himalayas.app/companies/sunbit/jobs/manager-credit-card-risk?utm_source=api) |
| StackAdapt | Programmatic Sales Manager, SEA | Senior | — | APAC / India Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164756-programmatic-sales-manager-sea) |
| Solace | Senior Associate Product Manager | Entry / Junior | — | Americas / Canada | 2026-11-29 | [Apply](https://jobicy.com/jobs/164810-senior-associate-product-manager) |
| Solace | Product Manager | Senior | — | Americas / Canada | 2026-11-29 | [Apply](https://jobicy.com/jobs/164804-product-manager-16) |
| RTX | Associate Director Digital Architect – Operations and Supply Chain Applications | Entry / Junior | $157.2k–$298.8k | Americas / Canada | 2026-11-29 | [Apply](https://himalayas.app/companies/rtx/jobs/associate-director-digital-architect-operations-and-supply-chain-applications?utm_source=api) |
| QuBit Consulting & Solutions AG | Senior AI Engineer Kunden-Service | Senior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://www.arbeitnow.ch/jobs/companies/qubit-consulting-solutions-ag/remote-senior-ai-engineer-kunden-service-bern-487704) |
| purestorage | Presales System Engineer, Territory - PACA (Remote: Marseille or Aix-based) | Mid-Level | — | Worldwide / Anywhere | 2026-11-29 | [Apply](https://www.arbeitnow.fr/jobs/companies/purestorage/presales-system-engineer-territory-paca-remote-marseille-or-aix-based-352246) |
| Provectus | Senior AI/ML Engineer (GenAI, AWS) | Senior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://himalayas.app/companies/provectus/jobs/senior-ai-ml-engineer-genai-aws-5990565264?utm_source=api) |
| Precision Medicine Group | Senior Medical Writer/Principal Medical Writer | Staff / Principal | — | Multi-Region Remote | 2026-11-29 | [Apply](https://jobicy.com/jobs/164768-senior-medical-writer-principal-medical-writer) |
| Precision Medicine Group | Regulatory and Start Up Specialist (Portuguese speaker) | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164761-regulatory-and-start-up-specialist-portuguese-speaker-2) |
| Pleo | Digital Onboarding Specialist I - Lisbon / Madrid | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164793-digital-onboarding-specialist-i-lisbon-madrid-2) |
| PeakMetrics | Enterprise Sales Development Representative | Staff / Principal | — | Americas / Canada | 2026-11-29 | [Apply](https://jobicy.com/jobs/164814-enterprise-sales-development-representative-3) |
| PeakMetrics | Account Executive (Enterprise) | Staff / Principal | — | Americas / Canada | 2026-11-29 | [Apply](https://jobicy.com/jobs/164808-account-executive-enterprise-6) |
| NVIDIA | Senior Machine Learning Engineer, User Simulation and Advanced Synthetic Data Ge | Senior | $187.5k–$442k | Americas / Canada | 2026-11-29 | [Apply](https://himalayas.app/companies/nvidia/jobs/senior-machine-learning-engineer-user-simulation-and-advanced-synthetic-data-ge?utm_source=api) |
| Nebius | Senior Site Reliability Engineer (DevTools) | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164785-senior-site-reliability-engineer-devtools-2) |
| Nebius | Senior ML Engineer (Agentic Search) | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164780-senior-ml-engineer-agentic-search-2) |
| Nebius | Senior Machine Learning Engineer, LLM Inference Optimization | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164775-senior-machine-learning-engineer-llm-inference-optimization-2) |

*Showing 25 of 2524 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
