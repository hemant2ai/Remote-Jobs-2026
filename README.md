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
- **Last Synced:** 2026-12-15 (UTC)
- **Live Remote Openings:** 2321 active remote jobs (478 with salary disclosed • 534 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (51 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`977`), Mid-Level (`911`), Staff / Principal (`390`), Entry / Junior (`41`), Intern (`2`)
- **Top Categories:** Engineering (`717`), Sales & Marketing (`448`), AI & Data (`229`), Cloud & DevOps (`165`), Product & Design (`119`)
- **Feed Sources:** Live: Greenhouse (`1519`), Live: Ashby (`562`), Live: RemoteOK (`94`), Live: Jobicy (`47`), Live: WorkingNomads (`37`), Live: Himalayas (`20`), Live: Lever (`18`), Live: Arbeitnow (`13`), Live: Remotive (`11`)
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
| YOUNG & Associates | Forensic Accountant, Manager/Partner | Senior | — | Americas / Canada | 2026-12-15 | [Apply](https://himalayas.app/companies/young-associates/jobs/forensic-accountant-manager-partner?utm_source=api) |
| Workera AI | Enterprise Account Executive, EU | Staff / Principal | — | EMEA / Europe Only | 2026-12-15 | [Apply](https://jobicy.com/jobs/169207-enterprise-account-executive-eu-3) |
| Welo Global | Generative AI Analyst \| Spanish (US) | Mid-Level | $15/hr | Americas / Canada | 2026-12-15 | [Apply](https://himalayas.app/companies/welo-global/jobs/generative-ai-analyst-spanish-us?utm_source=api) |
| Wellhub | Senior PR Manager, Europe (m/w/d) | Senior | — | EMEA / Europe Only | 2026-12-15 | [Apply](https://jobicy.com/jobs/169235-senior-pr-manager-europe-m-w-d) |
| Wellhub | Senior PR Manager, Europe | Senior | — | EMEA / Europe Only | 2026-12-15 | [Apply](https://jobicy.com/jobs/169233-senior-pr-manager-europe) |
| Wellhub | Legal Counsel- (German-Speaking) | Mid-Level | — | Multi-Region Remote | 2026-12-15 | [Apply](https://jobicy.com/jobs/169224-legal-counsel-german-speaking-2) |
| Wellhub | Legal Counsel (German-Speaking) | Mid-Level | — | EMEA / Europe Only | 2026-12-15 | [Apply](https://jobicy.com/jobs/169216-legal-counsel-german-speaking) |
| Walmart - Internal | (USA) Principal, Data Scientist | Staff / Principal | $132k–$286k | Americas / Canada | 2026-12-15 | [Apply](https://himalayas.app/companies/walmart-com/jobs/usa-principal-data-scientist-4717660727?utm_source=api) |
| virtual7 GmbH | Strategic Account Manager Public Sector (m/w/d) | Senior | — | Multi-Region Remote | 2026-12-15 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-strategic-account-manager-public-sector-karlsruhe-484437) |
| Veeco | Financial Analyst - Corporate FP&A (US - Remote) | Mid-Level | $82k–$105k | Americas / Canada | 2026-12-15 | [Apply](https://himalayas.app/companies/veeco/jobs/financial-analyst-corporate-fp-a-us-remote?utm_source=api) |
| Upstart | Account Executive - HELOC | Mid-Level | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8332411) |
| Upstart | Applied Scientist | Mid-Level | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8360595) |
| Upstart | Applied Scientist Intern | Intern | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8213476) |
| Upstart | Associate, Regulatory Reporting & Data Specialist | Entry / Junior | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8460862) |
| Upstart | Business Development Representative, Auto Retail | Mid-Level | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8318333) |
| Upstart | Capital Markets Manager | Senior | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8328580) |
| Upstart | Director of Privacy & Data Governance Risk | Staff / Principal | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8396528) |
| Upstart | Director of Product, Machine Learning & Decisioning Platforms | Staff / Principal | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8189183) |
| Upstart | Frontend Software Engineer, Personal Loans | Mid-Level | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8274702) |
| Upstart | IAM Analyst Lead | Senior | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8449657) |
| Upstart | Join our Product Talent Community! | Mid-Level | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=6829218) |
| Upstart | Lead Accountant | Senior | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8319647) |
| Upstart | Lead Legal Counsel, Capital Markets | Senior | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8374194) |
| Upstart | Lead Legal Counsel - HELOC | Senior | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8056113) |
| Upstart | Manager, People Technology | Senior | — | Americas / Canada | 2026-12-15 | [Apply](https://careers.upstart.com/jobs?gh_jid=8443366) |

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
