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
- **Last Synced:** 2026-12-08 (UTC)
- **Live Remote Openings:** 2387 active remote jobs (493 with salary disclosed • 517 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (54 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1007`), Mid-Level (`907`), Staff / Principal (`423`), Entry / Junior (`46`), Intern (`4`)
- **Top Categories:** Engineering (`693`), Sales & Marketing (`457`), AI & Data (`248`), Cloud & DevOps (`181`), Operations & People (`132`)
- **Feed Sources:** Live: Greenhouse (`1559`), Live: Ashby (`579`), Live: RemoteOK (`83`), Live: Jobicy (`49`), Live: Lever (`42`), Live: WorkingNomads (`34`), Live: Himalayas (`20`), Live: Remotive (`14`), Live: Arbeitnow (`7`)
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
| Wipfli | Senior Consultant, Healthcare - Facility and Capital Planning | Senior | $80k–$108k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/wipfli/jobs/senior-consultant-healthcare-facility-and-capital-planning?utm_source=api) |
| Walmart - Internal | Senior Manager, Business Analysis and Insights | Senior | $80k–$155k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/walmart-com/jobs/senior-manager-business-analysis-and-insights?utm_source=api) |
| Walmart - Internal | (USA) Director, People | Staff / Principal | $143k–$286k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/walmart-com/jobs/usa-director-people?utm_source=api) |
| Teleperformance | Property & Casualty Licensed Insurance Representative -- Remote | Entry / Junior | — | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/teleperformanceusa/jobs/property-casualty-licensed-insurance-representative-remote-3848014194?utm_source=api) |
| Talenom Spain | Asesor/a laboral | Mid-Level | — | EMEA / Europe Only | 2026-12-08 | [Apply](https://himalayas.app/companies/talenom-spain/jobs/asesor-a-laboral?utm_source=api) |
| Stripe | Deal Pricing Lead | Senior | — | Multi-Region Remote | 2026-12-08 | [Apply](https://stripe.com/jobs/search?gh_jid=8397983) |
| SPIRIT/21 | SAP Public Cloud Consultant (w/m/d) - intern | Intern | — | EMEA / Europe Only | 2026-12-08 | [Apply](https://himalayas.app/companies/spirit-21/jobs/sap-public-cloud-consultant-w-m-d-intern?utm_source=api) |
| Rippling | Partner Manager, Private Equity | Senior | $320k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/rippling/jobs/partner-manager-private-equity?utm_source=api) |
| Piedmont Healthcare | Physician Recruitment Coordinator | Entry / Junior | — | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/piedmont-healthcare/jobs/physician-recruitment-coordinator?utm_source=api) |
| Nomios | Senior Sales Executive | Senior | — | Multi-Region Remote | 2026-12-08 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/nomios/remote-senior-sales-executive-scotland-103807) |
| Motorola Solutions | Product Marketing Manager | Senior | — | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/motorola-solutions/jobs/product-marketing-manager?utm_source=api) |
| Modern Campus | Implementation Consultant | Mid-Level | — | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/modern-campus/jobs/implementation-consultant?utm_source=api) |
| Mercor | Audio Engineer - Fully Remote \| Upto $15/hr | Mid-Level | $15/hr | Multi-Region Remote | 2026-12-08 | [Apply](https://himalayas.app/companies/mercor/jobs/audio-engineer-fully-remote-upto-15-hr-6652492898?utm_source=api) |
| Mercor | Applied Mathematics Specialist - Fully Remote \| Upto $90/hr | Mid-Level | $70–$90/hr | Multi-Region Remote | 2026-12-08 | [Apply](https://himalayas.app/companies/mercor/jobs/applied-mathematics-specialist-fully-remote-upto-90-hr-3649131786?utm_source=api) |
| Intero Integrity Services | Senior Integrity Engineer | Senior | — | Multi-Region Remote | 2026-12-08 | [Apply](https://www.arbeitnow.nl/jobs/companies/intero-integrity-services/remote-senior-integrity-engineer-tricht-19744) |
| Hexaware Technologies Limited | Technical Scrum Master | Senior | — | LATAM Only | 2026-12-08 | [Apply](https://himalayas.app/companies/hexaware-technologies-limited/jobs/technical-scrum-master?utm_source=api) |
| Hexaware Technologies Limited | Cloud Engineering Lead - .Net/Azure | Senior | — | LATAM Only | 2026-12-08 | [Apply](https://himalayas.app/companies/hexaware-technologies-limited/jobs/cloud-engineering-lead-net-azure?utm_source=api) |
| Grupo Financiero Inbursa | Agente digital de seguros | Entry / Junior | — | LATAM Only | 2026-12-08 | [Apply](https://himalayas.app/companies/grupo-financiero-inbursa/jobs/agente-digital-de-seguros?utm_source=api) |
| GE Vernova | Senior Technical Lead | Senior | — | Multi-Region Remote | 2026-12-08 | [Apply](https://himalayas.app/companies/ge-vernova/jobs/senior-technical-lead?utm_source=api) |
| Emumba | Senior Software Engineer – Networking (C/C++, DPDK/VPP) | Senior | — | Multi-Region Remote | 2026-12-08 | [Apply](https://himalayas.app/companies/emumba/jobs/senior-software-engineer-networking-c-c-dpdk-vpp?utm_source=api) |
| Elastic | Site Reliability Engineer, Platform Infrastructure | Mid-Level | — | APAC / India Only | 2026-12-08 | [Apply](https://jobs.elastic.co/jobs?gh_jid=8457046&gh_jid=8457046) |
| Elastic | Sr. Software Engineer - IT Software Engineering | Senior | — | Americas / Canada | 2026-12-08 | [Apply](https://jobs.elastic.co/jobs?gh_jid=8350342&gh_jid=8350342) |
| Crowe | Senior Databricks Security Engineer and AI Automation | Senior | — | LATAM Only | 2026-12-08 | [Apply](https://himalayas.app/companies/crowe/jobs/senior-databricks-security-engineer-and-ai-automation?utm_source=api) |
| Compass Group | REMOTE SENIOR SOURCING / PROCUREMENT ANALYST (Magnolia, TX, US, 77354-3860) | Senior | $80k–$90k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/compass-group-be/jobs/remote-senior-sourcing-procurement-analyst-magnolia-tx-us-77354-3860?utm_source=api) |
| Alliance Biotech Solutions LLC | CSV Engineer - LabWare Upgrade | Senior | — | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/alliance-biotech-solutions-llc/jobs/csv-engineer-labware-upgrade?utm_source=api) |

*Showing 25 of 2387 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
