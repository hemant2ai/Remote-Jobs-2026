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
- **Last Synced:** 2026-12-03 (UTC)
- **Live Remote Openings:** 2470 active remote jobs (507 with salary disclosed • 541 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (53 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1059`), Mid-Level (`941`), Staff / Principal (`429`), Entry / Junior (`37`), Intern (`4`)
- **Top Categories:** Engineering (`718`), Sales & Marketing (`483`), AI & Data (`282`), Cloud & DevOps (`181`), Product & Design (`141`)
- **Feed Sources:** Live: Greenhouse (`1618`), Live: Ashby (`592`), Live: RemoteOK (`91`), Live: Lever (`45`), Live: WorkingNomads (`36`), Live: Jobicy (`34`), Live: Himalayas (`20`), Live: Arbeitnow (`20`), Live: Remotive (`14`)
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
| Xideral | Développeur / Ingénieur IA générative – Agents IA | Mid-Level | — | Americas / Canada | 2026-12-03 | [Apply](https://himalayas.app/companies/xideral/jobs/developpeur-ingenieur-ia-generative-agents-ia?utm_source=api) |
| Welo Global | Brazilian Subject Matter Expert in Food & Drink (Lifestyle Culture) | Mid-Level | — | LATAM Only | 2026-12-03 | [Apply](https://jobicy.com/jobs/165975-brazilian-subject-matter-expert-in-food-drink-lifestyle-culture) |
| Welo Global | Artemis AI Data Rater - French (Belgium) | Entry / Junior | — | Multi-Region Remote | 2026-12-03 | [Apply](https://jobicy.com/jobs/165973-artemis-ai-data-rater-french-belgium) |
| Verus Brasil | Consultor SAP MM Sênior (AMS \| S/4HANA) | Senior | — | Worldwide / Anywhere | 2026-12-03 | [Apply](https://himalayas.app/companies/verus-brasil/jobs/consultor-sap-mm-senior-ams-s-4hana?utm_source=api) |
| Valnet Tech Sites | Android Police - News Writer | Mid-Level | — | Americas / Canada | 2026-12-03 | [Apply](https://himalayas.app/companies/valnet-tech-sites/jobs/android-police-news-writer-3127980786?utm_source=api) |
| Vality One Recruitment GmbH | SAP In-House-Consultant HCM (gn) (gn) | Mid-Level | — | Multi-Region Remote | 2026-12-03 | [Apply](https://www.arbeitnow.com/jobs/companies/vality-one-recruitment-gmbh/sap-in-house-consultant-hcm-gn-gn-munich-382659) |
| Trinca | Product Designer Senior \| Freelance \| Remoto | Senior | — | Worldwide / Anywhere | 2026-12-03 | [Apply](https://himalayas.app/companies/trinca/jobs/product-designer-senior-freelance-remoto?utm_source=api) |
| Tenable | Security Engineer | Staff / Principal | — | APAC / India Only | 2026-12-03 | [Apply](https://jobicy.com/jobs/165964-security-engineer-8) |
| Synthesia | Director of Cloud Infrastructure | Staff / Principal | — | EMEA / Europe Only | 2026-12-03 | [Apply](https://jobicy.com/jobs/165958-director-of-cloud-infrastructure) |
| Superside | AI Enablement and Learning Specialist | Senior | — | EMEA / Europe Only | 2026-12-03 | [Apply](https://jobicy.com/jobs/165952-ai-enablement-and-learning-specialist-2) |
| Supabase | Engineering Manager - Data API | Senior | — | Worldwide / Anywhere | 2026-12-03 | [Apply](https://jobs.ashbyhq.com/supabase/e734d69e-0fc4-4081-8c93-8de0f36f53bc) |
| Supabase | Engineering Manager - Warehouse | Senior | — | Worldwide / Anywhere | 2026-12-03 | [Apply](https://jobs.ashbyhq.com/supabase/172bd71c-ef91-4e6c-844d-4fcd726886ba) |
| Supabase | Detection & Response Lead | Senior | — | Worldwide / Anywhere | 2026-12-03 | [Apply](https://jobs.ashbyhq.com/supabase/b6a9e6ac-ec33-4cc6-9942-14626b80e0a2) |
| SME Careers | Anthropology Quality Assurance Lead (QAL) | Senior | — | Americas / Canada | 2026-12-03 | [Apply](https://himalayas.app/companies/sme-careers/jobs/anthropology-quality-assurance-lead-qal?utm_source=api) |
| SME Careers | Turkish Team Lead | Senior | — | Americas / Canada | 2026-12-03 | [Apply](https://himalayas.app/companies/sme-careers/jobs/turkish-team-lead?utm_source=api) |
| Skoobe | Senior DevOps (m/w/d) | Senior | — | Multi-Region Remote | 2026-12-03 | [Apply](https://www.arbeitnow.com/jobs/companies/skoobe/senior-devops-berlin-200904) |
| Serve Robotics | Director, Government Affairs | Staff / Principal | — | Americas / Canada | 2026-12-03 | [Apply](https://jobicy.com/jobs/165562-director-government-affairs) |
| Serval | Account Executive, SLED | Staff / Principal | — | Americas / Canada | 2026-12-03 | [Apply](https://jobicy.com/jobs/165966-account-executive-sled) |
| Serval | Account Executive, Federal | Staff / Principal | — | Americas / Canada | 2026-12-03 | [Apply](https://jobicy.com/jobs/165957-account-executive-federal) |
| Quantum Metric | Enterprise Account Executive | Staff / Principal | — | Americas / Canada | 2026-12-03 | [Apply](https://jobicy.com/jobs/152080-enterprise-account-executive-17) |
| purestorage | Account Executive, Commercial / Mid-Market, Northeast France (Lille-area) | Mid-Level | — | Worldwide / Anywhere | 2026-12-03 | [Apply](https://www.arbeitnow.fr/jobs/companies/purestorage/remote-account-executive-commercial-mid-market-northeast-france-lille-area-237069) |
| ProviPanda GmbH | Customer Success Manager (m/w/d) für Tech StartUp gesucht - Remote/Hamburg | Senior | — | Multi-Region Remote | 2026-12-03 | [Apply](https://www.arbeitnow.com/jobs/companies/provipanda-gmbh/customer-success-manager-fur-tech-startup-gesucht-remote-hamburg-berlin-295090) |
| Playson | Manual QA Engineer (Game Client) | Mid-Level | — | EMEA / Europe Only | 2026-12-03 | [Apply](https://jobicy.com/jobs/164887-manual-qa-engineer-game-client-3) |
| PlannerPal | Engineering Lead | Senior | — | Multi-Region Remote | 2026-12-03 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/plannerpal/engineering-lead-london-449302) |
| Peoplecert | Subject Matter Expert (Lean Six Sigma and Lean/ DEVOPS INSTITUTE) | Mid-Level | — | EMEA / Europe Only | 2026-12-03 | [Apply](https://www.arbeitnow.com/jobs/companies/peoplecert/remote-subject-matter-expert-lean-six-sigma-and-lean-devops-institute-germany-121570) |

*Showing 25 of 2470 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
