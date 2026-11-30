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
- **Last Synced:** 2026-11-30 (UTC)
- **Live Remote Openings:** 2542 active remote jobs (557 with salary disclosed • 536 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (55 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1068`), Mid-Level (`990`), Staff / Principal (`439`), Entry / Junior (`41`), Intern (`4`)
- **Top Categories:** Engineering (`747`), Sales & Marketing (`491`), AI & Data (`284`), Cloud & DevOps (`179`), Product & Design (`141`)
- **Feed Sources:** Live: Greenhouse (`1620`), Live: Ashby (`655`), Live: RemoteOK (`94`), Live: Jobicy (`50`), Live: Lever (`43`), Live: WorkingNomads (`33`), Live: Himalayas (`20`), Live: Remotive (`15`), Live: Arbeitnow (`12`)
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
| Vrinda International | Databricks Technical Platform Architect | Senior | — | APAC / India Only | 2026-11-30 | [Apply](https://himalayas.app/companies/vrinda-international/jobs/databricks-technical-platform-architect?utm_source=api) |
| Talent Recruit | HR Admin (Work From Home) - Fresh Graduates Welcome | Entry / Junior | — | Multi-Region Remote | 2026-11-30 | [Apply](https://himalayas.app/companies/talent-recruit/jobs/hr-admin-work-from-home-fresh-graduates-welcome?utm_source=api) |
| SkyePoint Decisions | Safeguards Analyst | Senior | — | Americas / Canada | 2026-11-30 | [Apply](https://himalayas.app/companies/skyepoint-decisions/jobs/safeguards-analyst?utm_source=api) |
| RTX | Principal Software Engineer - Rust/Streaming Insights | Staff / Principal | $107.5k–$204.5k | Americas / Canada | 2026-11-30 | [Apply](https://himalayas.app/companies/rtx/jobs/principal-software-engineer-rust-streaming-insights?utm_source=api) |
| Rise Data Labs | Bengali Language AI Training Specialist | Mid-Level | — | Worldwide / Anywhere | 2026-11-30 | [Apply](https://himalayas.app/companies/rise-data-labs/jobs/bengali-language-ai-training-specialist?utm_source=api) |
| Remote Recruitment | Senior Sales Development Representative | Senior | ZAR 25k–ZAR 30k | Multi-Region Remote | 2026-11-30 | [Apply](https://himalayas.app/companies/remote-recruitment/jobs/senior-sales-development-representative?utm_source=api) |
| Morunda K.K. | 営業スペシャリスト – 整形外科 \| Anywhere in Japan! | Mid-Level | — | APAC / India Only | 2026-11-30 | [Apply](https://himalayas.app/companies/morunda-k-k/jobs/anywhere-in-japan?utm_source=api) |
| Lowe's | Central Selling Specialist - Flooring EST | Entry / Junior | $16–$27/hr | Americas / Canada | 2026-11-30 | [Apply](https://himalayas.app/companies/lowe-s/jobs/central-selling-specialist-flooring-est?utm_source=api) |
| Lifelancer | Senior Director, Marketing Mix Modeling & Investment Optimization | Staff / Principal | — | Americas / Canada | 2026-11-30 | [Apply](https://himalayas.app/companies/lifelancer/jobs/senior-director-marketing-mix-modeling-investment-optimization?utm_source=api) |
| Invisible Technologies | Ganda Language Specialist - AI Trainer | Mid-Level | $8–$65/hr | Multi-Region Remote | 2026-11-30 | [Apply](https://himalayas.app/companies/inv/jobs/ganda-language-specialist-ai-trainer?utm_source=api) |
| Higharc | Machine Learning Engineer | Mid-Level | — | Americas / Canada | 2026-11-30 | [Apply](https://himalayas.app/companies/higharc/jobs/machine-learning-engineer?utm_source=api) |
| GE Vernova | Global Sales Operations Manager - Responsable mondial des opérations de vente (H | Senior | — | EMEA / Europe Only | 2026-11-30 | [Apply](https://himalayas.app/companies/ge-vernova/jobs/global-sales-operations-manager-responsable-mondial-des-operations-de-vente-h?utm_source=api) |
| Ema | Devops Engineer, US | Mid-Level | — | Americas / Canada | 2026-11-30 | [Apply](https://himalayas.app/companies/ema/jobs/devops-engineer-us-1833262255?utm_source=api) |
| ElevenLabs | GTM Lead - Outbound & Prospecting | Senior | — | Multi-Region Remote | 2026-11-30 | [Apply](https://jobs.ashbyhq.com/ElevenLabs/f82da674-f6c8-4035-86ef-ff61a7f9cf9c) |
| Dreamlight Labs | Creative Marketing Specialist (m/w/d) \| Themen-Testing neuer Live-Formate | Mid-Level | €45k–€50k | EMEA / Europe Only | 2026-11-30 | [Apply](https://himalayas.app/companies/dreamlight-labs/jobs/creative-marketing-specialist-m-w-d-themen-testing-neuer-live-formate?utm_source=api) |
| Clera | Senior Enterprise Account Executive | Senior | — | Americas / Canada | 2026-11-30 | [Apply](https://himalayas.app/companies/clera/jobs/senior-enterprise-account-executive-5514069616?utm_source=api) |
| CI&T | [Job - 32717] AI Engineer, Brazil | Mid-Level | — | LATAM Only | 2026-11-30 | [Apply](https://himalayas.app/companies/ci-t/jobs/job-32717-ai-engineer-brazil?utm_source=api) |
| Bjak | Applied AI Engineer - AI Finance Agent | Senior | — | EMEA / Europe Only | 2026-11-30 | [Apply](https://himalayas.app/companies/bjak/jobs/applied-ai-engineer-ai-finance-agent-7966977820?utm_source=api) |
| Bjak | Product Manager - AI Neobank App | Senior | — | EMEA / Europe Only | 2026-11-30 | [Apply](https://himalayas.app/companies/bjak/jobs/product-manager-ai-neobank-app-2090298805?utm_source=api) |
| Anyone AI | Biology Expert - AI Trainer (Czechia) | Senior | $40/hr | Multi-Region Remote | 2026-11-30 | [Apply](https://himalayas.app/companies/anyone-ai/jobs/biology-expert-ai-trainer-czechia?utm_source=api) |
| 200510503Z Thermo Fisher Scientific Pte. Ltd. | Project Assistant II | Mid-Level | — | Americas / Canada | 2026-11-30 | [Apply](https://himalayas.app/companies/200510503z-thermo-fisher-scientific-pte-ltd/jobs/project-assistant-ii?utm_source=api) |
| Welo Global | Sterrennacht Catalan - Audio Transcription Generalist | Mid-Level | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164877-sterrennacht-catalan-audio-transcription-generalist) |
| Welo Global | Sterrennacht Catalan - Audio Transcription Adjudicator | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164876-sterrennacht-catalan-audio-transcription-adjudicator) |
| Welo Global | Senior German Patent Linguist | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164875-senior-german-patent-linguist) |
| Welo Global | Romanian Linguist | Senior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://jobicy.com/jobs/164874-romanian-linguist) |

*Showing 25 of 2542 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
