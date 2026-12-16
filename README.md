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
- **Last Synced:** 2026-12-16 (UTC)
- **Live Remote Openings:** 2314 active remote jobs (463 with salary disclosed • 515 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (50 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`980`), Mid-Level (`899`), Staff / Principal (`393`), Entry / Junior (`39`), Intern (`3`)
- **Top Categories:** Engineering (`702`), Sales & Marketing (`460`), AI & Data (`225`), Cloud & DevOps (`160`), Product & Design (`123`)
- **Feed Sources:** Live: Greenhouse (`1522`), Live: Ashby (`557`), Live: RemoteOK (`92`), Live: Jobicy (`44`), Live: WorkingNomads (`40`), Live: Himalayas (`20`), Live: Arbeitnow (`16`), Live: Remotive (`12`), Live: Lever (`11`)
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
| Versapay | Customer Success Manager, Digital (Payments) | Senior | CA$80k–CA$100k | Americas / Canada | 2026-12-16 | [Apply](https://himalayas.app/companies/versapay/jobs/customer-success-manager-digital-payments-6259924918?utm_source=api) |
| VDK Groep B.V. | Teamleider Werktuigbouwkundige Installaties | Mid-Level | — | Multi-Region Remote | 2026-12-16 | [Apply](https://www.arbeitnow.nl/jobs/companies/vdk-groep-bv/remote-teamleider-werktuigbouwkundige-installaties-barneveld-384081) |
| Twtspain | Analista Programador/a Java - 100% Remoto (España) | Mid-Level | €22k–€24k | EMEA / Europe Only | 2026-12-16 | [Apply](https://himalayas.app/companies/twtspain/jobs/analista-programador-a-java-100-remoto-espana?utm_source=api) |
| Tenable | Territory Account Manager - Enterprise | Senior | — | LATAM Only | 2026-12-16 | [Apply](https://jobicy.com/jobs/169471-territory-account-manager-enterprise) |
| Tenable | Technical Support Engineer - Bilingual English/Portuguese – Brasil/ São Paulo | Senior | — | LATAM Only | 2026-12-16 | [Apply](https://jobicy.com/jobs/169466-technical-support-engineer-bilingual-english-portuguese-brasil-sao-paulo) |
| Tenable | Channel Account Manager | Senior | — | Multi-Region Remote | 2026-12-16 | [Apply](https://jobicy.com/jobs/169457-channel-account-manager-7) |
| TEACHY Education | Account Manager / Customer Success (m/w/d) \| Psychologie & Bildung \| Vollzeit \| remote | Senior | — | Multi-Region Remote | 2026-12-16 | [Apply](https://www.arbeitnow.com/jobs/companies/teachy-education/account-manager-customer-success-psychologie-bildung-vollzeit-remote-berlin-318871) |
| Tailscale | ABM Campaign Manager | Senior | — | EMEA / Europe Only | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4750008005) |
| Tailscale | Billing Engineer | Mid-Level | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4740934005) |
| Tailscale | Commercial Legal Counsel | Mid-Level | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4735278005) |
| Tailscale | Community Engagement and Advocacy Manager | Senior | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4751829005) |
| Tailscale | Customer Account Executive | Mid-Level | — | EMEA / Europe Only | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4756281005) |
| Tailscale | Customer Reliability Engineer | Mid-Level | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4715160005) |
| Tailscale | Developer Relations Engineer | Mid-Level | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4754059005) |
| Tailscale | Director, APAC Go-to-Market | Staff / Principal | — | APAC / India Only | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4726020005) |
| Tailscale | Director, People Platforms & Operations | Staff / Principal | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4760478005) |
| Tailscale | Director, Production Engineering | Staff / Principal | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4762896005) |
| Tailscale | Director, Revenue Enablement | Staff / Principal | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4756274005) |
| Tailscale | Documentation Platform Engineer | Mid-Level | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4750594005) |
| Tailscale | Enterprise Account Executive | Mid-Level | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4738677005) |
| Tailscale | Forward Deployed Engineer | Mid-Level | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4724897005) |
| Tailscale | Global Benefits Specialist | Mid-Level | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4761034005) |
| Tailscale | GTM Engineer | Mid-Level | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4761527005) |
| Tailscale | Head of Communications | Staff / Principal | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4746913005) |
| Tailscale | Head of Legal | Staff / Principal | — | Americas / Canada | 2026-12-16 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4735072005) |

*Showing 25 of 2314 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
