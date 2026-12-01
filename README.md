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
- **Last Synced:** 2026-12-01 (UTC)
- **Live Remote Openings:** 2473 active remote jobs (529 with salary disclosed • 519 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (54 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1058`), Mid-Level (`950`), Staff / Principal (`426`), Entry / Junior (`36`), Intern (`3`)
- **Top Categories:** Engineering (`718`), Sales & Marketing (`483`), AI & Data (`273`), Cloud & DevOps (`176`), Product & Design (`141`)
- **Feed Sources:** Live: Greenhouse (`1609`), Live: Ashby (`600`), Live: RemoteOK (`94`), Live: Jobicy (`46`), Live: Lever (`43`), Live: WorkingNomads (`33`), Live: Himalayas (`20`), Live: Arbeitnow (`14`), Live: Remotive (`14`)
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
| Wpromote | Manager, Performance Creative Strategy | Senior | — | Americas / Canada | 2026-12-01 | [Apply](https://jobicy.com/jobs/158185-manager-performance-creative-strategy) |
| Wpromote | Group Account Director, B2B | Staff / Principal | — | Americas / Canada | 2026-12-01 | [Apply](https://jobicy.com/jobs/158171-group-account-director-b2b) |
| Wpromote | Manager, SEO | Senior | — | Americas / Canada | 2026-12-01 | [Apply](https://jobicy.com/jobs/158192-manager-seo) |
| Welo Global | Japanese Multimedia Content Reviewer (Music) | Mid-Level | — | APAC / India Only | 2026-12-01 | [Apply](https://jobicy.com/jobs/165114-japanese-multimedia-content-reviewer-music) |
| Welo Global | Japanese Multimedia Content Reviewer (Apps/Gaming) | Mid-Level | — | APAC / India Only | 2026-12-01 | [Apply](https://jobicy.com/jobs/165113-japanese-multimedia-content-reviewer-apps-gaming) |
| Welo Global | AI Trainers Network - English | Mid-Level | — | APAC / India Only | 2026-12-01 | [Apply](https://jobicy.com/jobs/158206-ai-trainers-network-english) |
| Welo Global | AI Data Quality Specialist - English (Philippines) | Mid-Level | — | Multi-Region Remote | 2026-12-01 | [Apply](https://jobicy.com/jobs/158203-ai-data-quality-specialist-english-philippines) |
| Welo Global | Ads Quality Rater - Vietnamese (Vietnam) | Mid-Level | — | Multi-Region Remote | 2026-12-01 | [Apply](https://jobicy.com/jobs/158199-ads-quality-rater-vietnamese-vietnam) |
| Voyance | Sales Leads generation Specialist | Mid-Level | — | Worldwide / Anywhere | 2026-12-01 | [Apply](https://himalayas.app/companies/voyance/jobs/sales-leads-generation-specialist?utm_source=api) |
| Twilio | Digital Sales Representative - Activate | Mid-Level | — | Americas / Canada | 2026-12-01 | [Apply](https://jobicy.com/jobs/158244-digital-sales-representative-activate) |
| Twilio | Commercial Finance Manager, Carrier Relations | Senior | — | Americas / Canada | 2026-12-01 | [Apply](https://jobicy.com/jobs/158226-commercial-finance-manager-carrier-relations) |
| Truelogic | Sr. Data Scientist - Marketing Experimentation | Senior | — | LATAM Only | 2026-12-01 | [Apply](https://jobicy.com/jobs/165110-sr-data-scientist-marketing-experimentation) |
| Truelogic | Senior Production Designer - Advertising | Senior | — | LATAM Only | 2026-12-01 | [Apply](https://jobicy.com/jobs/165107-senior-production-designer-advertising) |
| Thumbtack | Product Manager, Pro Integrations & Foundations | Senior | — | Americas / Canada | 2026-12-01 | [Apply](https://jobicy.com/jobs/158247-product-manager-pro-integrations-foundations) |
| Thumbtack | Corporate FP&A Manager | Senior | — | Americas / Canada | 2026-12-01 | [Apply](https://jobicy.com/jobs/158254-corporate-fpa-manager) |
| Thumbtack | Growth Marketing Manager, Paid Social | Senior | — | Americas / Canada | 2026-12-01 | [Apply](https://jobicy.com/jobs/158240-growth-marketing-manager-paid-social) |
| Thumbtack | Application Security Engineer II | Senior | — | Americas / Canada | 2026-12-01 | [Apply](https://jobicy.com/jobs/158220-application-security-engineer-ii) |
| SwissPeak Partners GmbH | Software Test Engineer | Mid-Level | — | Multi-Region Remote | 2026-12-01 | [Apply](https://www.arbeitnow.ch/jobs/companies/swisspeak-partners-gmbh/remote-software-test-engineer-bern-52522) |
| Socket | Account Executive, EMEA | Staff / Principal | — | EMEA / Europe Only | 2026-12-01 | [Apply](https://jobicy.com/jobs/165108-account-executive-emea-5) |
| RTX | Associate Director, HCM Core & Workday Security | Entry / Junior | $157.2k–$298.8k | Americas / Canada | 2026-12-01 | [Apply](https://himalayas.app/companies/rtx/jobs/associate-director-hcm-core-workday-security?utm_source=api) |
| RoX Health | RoX Student Talent Pool: Werkstudent/in oder Praktikant/in (m/w/d) für Digital Health Projekt (Remote/Berlin) | Mid-Level | — | Multi-Region Remote | 2026-12-01 | [Apply](https://www.arbeitnow.com/jobs/companies/rox-health/rox-student-talent-pool-werkstudent-in-oder-praktikant-in-fur-digital-health-projekt-remote-berlin-239842) |
| Rockstardevelopers GmbH | Test Engineer – Testdesign, Testkoordination, Testautomatisierung (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-01 | [Apply](https://www.arbeitnow.com/jobs/companies/rockstardevelopers-gmbh/test-engineer-testdesign-testkoordination-testautomatisierung-berlin-98287) |
| RestaurantSupply.com | Video Editor (Contractor) | Senior | — | Multi-Region Remote | 2026-12-01 | [Apply](https://himalayas.app/companies/restaurantsupply-com/jobs/video-editor-contractor?utm_source=api) |
| PureGym AG | Group Fitness Instructor (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-01 | [Apply](https://www.arbeitnow.ch/jobs/companies/puregym-ag/remote-group-fitness-instructor-geneve-le-bouchet-8082) |
| ProviPanda GmbH | Customer Success Manager (m/w/d) - 100% Remote | Senior | — | Multi-Region Remote | 2026-12-01 | [Apply](https://www.arbeitnow.com/jobs/companies/provipanda-gmbh/customer-success-manager-100-remote-berlin-23041) |

*Showing 25 of 2473 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
