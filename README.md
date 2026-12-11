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
- **Last Synced:** 2026-12-11 (UTC)
- **Live Remote Openings:** 2347 active remote jobs (488 with salary disclosed • 542 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (51 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`990`), Mid-Level (`904`), Staff / Principal (`406`), Entry / Junior (`45`), Intern (`2`)
- **Top Categories:** Engineering (`704`), Sales & Marketing (`455`), AI & Data (`245`), Cloud & DevOps (`177`), Product & Design (`121`)
- **Feed Sources:** Live: Greenhouse (`1539`), Live: Ashby (`563`), Live: RemoteOK (`94`), Live: Jobicy (`43`), Live: WorkingNomads (`35`), Live: Arbeitnow (`21`), Live: Himalayas (`20`), Live: Lever (`19`), Live: Remotive (`13`)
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
| WorkWave | Customer Success Specialist | Mid-Level | $65k–$75k | Americas / Canada | 2026-12-11 | [Apply](https://himalayas.app/companies/workwave/jobs/customer-success-specialist?utm_source=api) |
| Workera | Enterprise Account Executive, EU | Mid-Level | — | EMEA / Europe Only | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/workera/jobs/4763208005) |
| Workera | Skills Strategy Manager | Senior | — | Worldwide / Anywhere | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/workera/jobs/4759208005) |
| Wikimedia Foundation | Product Marketing Designer (Contract) | Mid-Level | — | Worldwide / Anywhere | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/wikimedia/jobs/8472765) |
| Wikimedia Foundation | Trust & Safety Lead, Product and Community Practice | Senior | — | Worldwide / Anywhere | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/wikimedia/jobs/8473395) |
| WEPAYMENTS | Analista de PLD e Compliance Sênior | Senior | — | LATAM Only | 2026-12-11 | [Apply](https://himalayas.app/companies/wepayments/jobs/analista-de-pld-e-compliance-senior?utm_source=api) |
| Welo Global | Bellatrix: English > Turkish Lyric Translation Reviewer | Mid-Level | $5/hr | Multi-Region Remote | 2026-12-11 | [Apply](https://himalayas.app/companies/welo-global/jobs/bellatrix-english-turkish-lyric-translation-reviewer?utm_source=api) |
| Weiler Consult GmbH | AI Engineer, Agentic AI (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-11 | [Apply](https://www.arbeitnow.com/jobs/companies/weiler-consult-gmbh/ai-engineer-agentic-ai-berlin-31383) |
| Upstart | Software Engineer, Site Reliability | Mid-Level | — | Americas / Canada | 2026-12-11 | [Apply](https://careers.upstart.com/jobs?gh_jid=8223417) |
| TRM Labs | Senior Software Engineer, Internal Tools & AI Automation | Senior | — | Americas / Canada | 2026-12-11 | [Apply](https://jobicy.com/jobs/168527-senior-software-engineer-internal-tools-ai-automation) |
| TRM Labs | Customer Success Manager, Public Sector (German Speaking) | Senior | — | EMEA / Europe Only | 2026-12-11 | [Apply](https://jobicy.com/jobs/168521-customer-success-manager-public-sector-german-speaking) |
| TINET | Desarrollador Mobile Android | Mid-Level | — | Multi-Region Remote | 2026-12-11 | [Apply](https://himalayas.app/companies/tinet/jobs/desarrollador-mobile-android?utm_source=api) |
| Think Academy US | Early Childhood Math Teacher (PT) | Senior | — | Worldwide / Anywhere | 2026-12-11 | [Apply](https://jobicy.com/jobs/168496-early-childhood-math-teacher-pt) |
| TEACHY Education | Account Manager / Customer Success (m/w/d) \| Psychologie & Bildung \| Teilzeit oder Vollzeit \| remote | Senior | — | Multi-Region Remote | 2026-12-11 | [Apply](https://www.arbeitnow.com/jobs/companies/teachy-education/account-manager-customer-success-psychologie-bildung-teilzeit-oder-vollzeit-remote-berlin-126592) |
| Talk360 | Senior Voice Routing Specialist | Senior | — | Multi-Region Remote | 2026-12-11 | [Apply](https://www.arbeitnow.nl/jobs/companies/talk360/remote-senior-voice-routing-specialist-amsterdam-35365) |
| Tailscale | ABM Campaign Manager | Senior | — | Americas / Canada | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4750007005) |
| Tailscale | Billing Engineer | Mid-Level | — | Americas / Canada | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4740934005) |
| Tailscale | Commercial Legal Counsel | Mid-Level | — | Americas / Canada | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4735278005) |
| Tailscale | Community Engagement and Advocacy Manager | Senior | — | Americas / Canada | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4751877005) |
| Tailscale | Customer Account Executive | Mid-Level | — | EMEA / Europe Only | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4756281005) |
| Tailscale | Customer Reliability Engineer | Mid-Level | — | Americas / Canada | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4715148005) |
| Tailscale | Developer Relations Engineer | Mid-Level | — | Americas / Canada | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4754059005) |
| Tailscale | Director, APAC Go-to-Market | Staff / Principal | — | APAC / India Only | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4726020005) |
| Tailscale | Director, People Platforms & Operations | Staff / Principal | — | Americas / Canada | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4760478005) |
| Tailscale | Director, Production Engineering | Staff / Principal | — | Americas / Canada | 2026-12-11 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4762896005) |

*Showing 25 of 2347 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
