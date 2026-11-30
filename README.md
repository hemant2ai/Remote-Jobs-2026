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
- **Live Remote Openings:** 2537 active remote jobs (547 with salary disclosed • 537 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (55 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1060`), Mid-Level (`990`), Staff / Principal (`447`), Entry / Junior (`36`), Intern (`4`)
- **Top Categories:** Engineering (`753`), Sales & Marketing (`502`), AI & Data (`268`), Cloud & DevOps (`177`), Product & Design (`139`)
- **Feed Sources:** Live: Greenhouse (`1611`), Live: Ashby (`641`), Live: RemoteOK (`95`), Live: Jobicy (`48`), Live: Lever (`43`), Live: WorkingNomads (`33`), Live: Arbeitnow (`32`), Live: Himalayas (`20`), Live: Remotive (`14`)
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
| Wintama IT Solutions GmbH | Senior Fullstack Developer:in (Java + Spring Boot / Angular) | Senior | — | Multi-Region Remote | 2026-11-30 | [Apply](https://www.arbeitnow.com/jobs/companies/wintama-it-solutions-gmbh/senior-fullstack-developerin-java-spring-boot-angular-grunwald-322893) |
| Welo Global | Project Sceptrum - Multilingual AI Coding Evaluation Specialist - Korean | Mid-Level | — | Multi-Region Remote | 2026-11-30 | [Apply](https://jobicy.com/jobs/164948-project-sceptrum-multilingual-ai-coding-evaluation-specialist-korean) |
| Welo Global | Project Sceptrum - Multilingual AI Coding Evaluation Specialist - Japanese | Mid-Level | — | APAC / India Only | 2026-11-30 | [Apply](https://jobicy.com/jobs/164947-project-sceptrum-multilingual-ai-coding-evaluation-specialist-japanese) |
| Welo Global | Project Sceptrum - Multilingual AI Coding Evaluation Specialist - German | Mid-Level | — | EMEA / Europe Only | 2026-11-30 | [Apply](https://jobicy.com/jobs/164946-project-sceptrum-multilingual-ai-coding-evaluation-specialist-german) |
| Welo Global | Project Sceptrum - Multilingual AI Coding Evaluation Specialist - French | Mid-Level | — | EMEA / Europe Only | 2026-11-30 | [Apply](https://jobicy.com/jobs/164945-project-sceptrum-multilingual-ai-coding-evaluation-specialist-french) |
| Vonage | Mid-Market Account Manager (German Speaking) | Senior | — | EMEA / Europe Only | 2026-11-30 | [Apply](https://jobicy.com/jobs/164997-mid-market-account-manager-german-speaking) |
| Virtual Assist | Bilingual Executive Assistant (Spanish-English) | Mid-Level | — | Multi-Region Remote | 2026-11-30 | [Apply](https://himalayas.app/companies/virtual-assist/jobs/bilingual-executive-assistant-spanish-english?utm_source=api) |
| Vertical Compute | RTL Verification Engineer | Mid-Level | — | Multi-Region Remote | 2026-11-30 | [Apply](https://www.arbeitnow.fr/jobs/companies/vertical-compute/remote-rtl-verification-engineer-grenoble-126940) |
| Vertical Compute | Front End RTL Designer / SoC integration | Mid-Level | — | Multi-Region Remote | 2026-11-30 | [Apply](https://www.arbeitnow.fr/jobs/companies/vertical-compute/remote-front-end-rtl-designer-soc-integration-grenoble-44855) |
| Vercel | Security Software Engineer, Detection & Response | Mid-Level | $208k–$312k | Americas / Canada | 2026-11-30 | [Apply](https://job-boards.greenhouse.io/vercel/jobs/6273062004) |
| Valkental GmbH | Junior Creative Strategist - Video Ads für Meta (m/w/d) | Entry / Junior | — | Multi-Region Remote | 2026-11-30 | [Apply](https://www.arbeitnow.com/jobs/companies/valkental-gmbh/junior-creative-strategist-video-ads-fur-meta-berlin-495286) |
| Updike eCom GmbH | Strategischer Produktmanager (m/w/d) Eigenmarken – Produktentwicklung & Sourcing (Remote) | Mid-Level | — | Multi-Region Remote | 2026-11-30 | [Apply](https://www.arbeitnow.com/jobs/companies/updike-ecom-gmbh/strategischer-produktmanager-eigenmarken-produktentwicklung-sourcing-remote-berlin-154854) |
| TransPerfect | Senior Medical Writer \| UK | Senior | — | Multi-Region Remote | 2026-11-30 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/transperfect/remote-senior-medical-writer-uk-london-350934) |
| tesa | Responsable commercial(e) France/      Sales Representative France | Mid-Level | — | Multi-Region Remote | 2026-11-30 | [Apply](https://www.arbeitnow.fr/jobs/companies/tesa/remote-responsable-commerciale-france-sales-representative-france-alfortville-95239) |
| Teamworks | Account Executive I, NAIA/2-Year (North America) | Staff / Principal | — | Americas / Canada | 2026-11-30 | [Apply](https://jobicy.com/jobs/165005-account-executive-i-naia-2-year-north-america) |
| Teamworks | Product Success Manager II (Teamworks Football, Professional, North America) | Senior | — | Americas / Canada | 2026-11-30 | [Apply](https://jobicy.com/jobs/165000-product-success-manager-ii-teamworks-football-professional-north-america) |
| Stripe | Account Executive, Hunter (Central Eastern Europe) | Staff / Principal | — | EMEA / Europe Only | 2026-11-30 | [Apply](https://jobicy.com/jobs/164994-account-executive-hunter-central-eastern-europe-3) |
| Stripe | Deal Pricing | Mid-Level | — | Multi-Region Remote | 2026-11-30 | [Apply](https://stripe.com/jobs/search?gh_jid=8387820) |
| Stellar Cyber | Sr. Integration Software Engineer - Taiwan | Senior | — | Multi-Region Remote | 2026-11-30 | [Apply](https://himalayas.app/companies/stellar-cyber/jobs/sr-integration-software-engineer-taiwan?utm_source=api) |
| Start To Finish Consulting GmbH | Head of Growth (m/w/d) | Staff / Principal | — | Multi-Region Remote | 2026-11-30 | [Apply](https://www.arbeitnow.com/jobs/companies/start-to-finish-consulting-gmbh/head-of-growth-berlin-141414) |
| Standard Bots | Regional Sales Manager (South Central) | Senior | — | Americas / Canada | 2026-11-30 | [Apply](https://jobicy.com/jobs/164976-regional-sales-manager-south-central) |
| Standard Bots | Regional Sales Manager (Northeast) | Senior | — | Americas / Canada | 2026-11-30 | [Apply](https://jobicy.com/jobs/164972-regional-sales-manager-northeast) |
| Spread Group | Senior Paid Social Manager | Senior | — | Multi-Region Remote | 2026-11-30 | [Apply](https://www.arbeitnow.com/jobs/companies/spread-group/remote-senior-paid-social-manager-berlin-292790) |
| Speedcast | Sales Director - Energy South America | Staff / Principal | — | LATAM Only | 2026-11-30 | [Apply](https://himalayas.app/companies/speedcast/jobs/sales-director-energy-south-america?utm_source=api) |
| SPCTR. GmbH | Account Manager Performance Marketing (m/w/d) | Senior | — | Multi-Region Remote | 2026-11-30 | [Apply](https://www.arbeitnow.com/jobs/companies/spctr-gmbh/account-manager-performance-marketing-berlin-392929) |

*Showing 25 of 2537 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
