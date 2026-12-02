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
- **Last Synced:** 2026-12-02 (UTC)
- **Live Remote Openings:** 2471 active remote jobs (522 with salary disclosed • 515 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (54 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1050`), Mid-Level (`946`), Staff / Principal (`431`), Entry / Junior (`41`), Intern (`3`)
- **Top Categories:** Engineering (`732`), Sales & Marketing (`475`), AI & Data (`268`), Cloud & DevOps (`177`), Product & Design (`135`)
- **Feed Sources:** Live: Greenhouse (`1603`), Live: Ashby (`603`), Live: RemoteOK (`92`), Live: Jobicy (`45`), Live: Lever (`42`), Live: WorkingNomads (`35`), Live: Himalayas (`20`), Live: Arbeitnow (`16`), Live: Remotive (`15`)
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
| Zscaler | Sales Account Executive Enterprise- Expansion | Staff / Principal | — | EMEA / Europe Only | 2026-12-02 | [Apply](https://jobicy.com/jobs/165382-sales-account-executive-enterprise-expansion) |
| Zscaler | Principal Sales Engineer - France | Staff / Principal | — | EMEA / Europe Only | 2026-12-02 | [Apply](https://jobicy.com/jobs/165380-principal-sales-engineer-france) |
| Zip | Solutions Delivery Manager - German Fluency | Senior | — | EMEA / Europe Only | 2026-12-02 | [Apply](https://jobicy.com/jobs/165368-solutions-delivery-manager-german-fluency) |
| Welo Global | AI Trainers Network - Korean | Mid-Level | — | APAC / India Only | 2026-12-02 | [Apply](https://jobicy.com/jobs/158328-ai-trainers-network-korean) |
| Welo Global | AI Trainers Network - Flemish | Mid-Level | — | Multi-Region Remote | 2026-12-02 | [Apply](https://jobicy.com/jobs/158352-ai-trainers-network-flemish) |
| Welo Global | AI Trainers Network - Greek | Mid-Level | — | Multi-Region Remote | 2026-12-02 | [Apply](https://jobicy.com/jobs/158367-ai-trainers-network-greek) |
| Welo Global | AI Trainers Network - German | Mid-Level | — | EMEA / Europe Only | 2026-12-02 | [Apply](https://jobicy.com/jobs/158364-ai-trainers-network-german) |
| Welo Global | AI Trainers Network - Georgian | Mid-Level | — | EMEA / Europe Only | 2026-12-02 | [Apply](https://jobicy.com/jobs/158361-ai-trainers-network-georgian) |
| Welo Global | AI Trainers Network - Galician | Mid-Level | — | EMEA / Europe Only | 2026-12-02 | [Apply](https://jobicy.com/jobs/158358-ai-trainers-network-galician) |
| Vonage | Customer Success Manager (API) | Senior | — | EMEA / Europe Only | 2026-12-02 | [Apply](https://jobicy.com/jobs/165347-customer-success-manager-api) |
| virtual7 GmbH | Practice Lead Public Sector (m/w/d) | Senior | — | Multi-Region Remote | 2026-12-02 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-practice-lead-public-sector-karlsruhe-226693) |
| virtual7 GmbH | Strategic Account Manager Public Sector (m/w/d) | Senior | — | Multi-Region Remote | 2026-12-02 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-strategic-account-manager-public-sector-karlsruhe-118891) |
| Vesta Innovations Inc. | Talent Sourcing Specialist | Mid-Level | — | Americas / Canada | 2026-12-02 | [Apply](https://jobicy.com/jobs/165348-talent-sourcing-specialist) |
| Vesta Innovations Inc. | Sr Manager, People | Senior | — | Americas / Canada | 2026-12-02 | [Apply](https://jobicy.com/jobs/165342-sr-manager-people) |
| Veriff | Lead Product Manager, Veriff Network | Senior | — | Americas / Canada | 2026-12-02 | [Apply](https://jobicy.com/jobs/165360-lead-product-manager-veriff-network-2) |
| UpGuard | Channel Manager, APAC | Senior | — | APAC / India Only | 2026-12-02 | [Apply](https://jobicy.com/jobs/165352-channel-manager-apac) |
| Think Academy US | 1-on-1 Math Tutor for Grades 5-8 | Mid-Level | — | Americas / Canada | 2026-12-02 | [Apply](https://jobicy.com/jobs/165349-1-on-1-math-tutor-for-grades-5-8-2) |
| Think Academy US | 1 on 1 AMC Tutor (Remote in US) | Mid-Level | — | Americas / Canada | 2026-12-02 | [Apply](https://jobicy.com/jobs/165343-1-on-1-amc-tutor-remote-in-us-4) |
| The Cigna Group | Senior Software Development Engineer - Verity Solutions - Remote | Senior | $130.2k–$217k | Americas / Canada | 2026-12-02 | [Apply](https://himalayas.app/companies/the-cigna-group/jobs/senior-software-development-engineer-verity-solutions-remote?utm_source=api) |
| Tenable | Manager, Security Engineering | Senior | — | EMEA / Europe Only | 2026-12-02 | [Apply](https://jobicy.com/jobs/165371-manager-security-engineering) |
| TELUS Digital | Personalized Internet Assessor - German | Mid-Level | — | EMEA / Europe Only | 2026-12-02 | [Apply](https://www.workingnomads.com/job/go/2065530/) |
| TELUS Digital | Personalized Internet Assessor - Spanish Speaker in US | Mid-Level | — | Americas / Canada | 2026-12-02 | [Apply](https://www.workingnomads.com/job/go/2065529/) |
| TechBiz Global GmbH | Senior Sales Manager | Senior | — | Multi-Region Remote | 2026-12-02 | [Apply](https://www.arbeitnow.com/jobs/companies/techbiz-global-gmbh/remote-senior-sales-manager-aachen-361075) |
| TechBiz Global GmbH | Senior/Leading Software Engineer (fintech) | Senior | — | Multi-Region Remote | 2026-12-02 | [Apply](https://www.arbeitnow.com/jobs/companies/techbiz-global-gmbh/remote-senior-leading-software-engineer-fintech-berlin-499435) |
| Superside | Head of Performance Creative | Staff / Principal | — | EMEA / Europe Only | 2026-12-02 | [Apply](https://jobicy.com/jobs/165369-head-of-performance-creative) |

*Showing 25 of 2471 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
