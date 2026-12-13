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
- **Last Synced:** 2026-12-13 (UTC)
- **Live Remote Openings:** 2326 active remote jobs (483 with salary disclosed • 539 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (51 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`979`), Mid-Level (`899`), Staff / Principal (`406`), Entry / Junior (`40`), Intern (`2`)
- **Top Categories:** Engineering (`719`), Sales & Marketing (`451`), AI & Data (`231`), Cloud & DevOps (`170`), Product & Design (`120`)
- **Feed Sources:** Live: Greenhouse (`1528`), Live: Ashby (`562`), Live: RemoteOK (`94`), Live: WorkingNomads (`35`), Live: Jobicy (`32`), Live: Arbeitnow (`24`), Live: Himalayas (`20`), Live: Lever (`19`), Live: Remotive (`12`)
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
| Vivenu | (Senior) Sales Manager (d/f/m) – Live Entertainment | Senior | — | Worldwide / Anywhere | 2026-12-13 | [Apply](https://www.arbeitnow.com/jobs/companies/vivenu/remote-senior-sales-manager-live-entertainment-81236) |
| Vio | Disputes & Chargebacks Manager | Senior | — | Worldwide / Anywhere | 2026-12-13 | [Apply](https://www.arbeitnow.nl/jobs/companies/vio/remote-disputes-chargebacks-manager-379117) |
| VertiGIS Group | Senior Geospatial Consultant (FME) | Senior | — | Multi-Region Remote | 2026-12-13 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/vertigis-group/remote-senior-geospatial-consultant-fme-cambridge-475456) |
| Veradigm | AVP Account Executive | Staff / Principal | $163k–$216.3k | Americas / Canada | 2026-12-13 | [Apply](https://himalayas.app/companies/veradigm/jobs/avp-account-executive?utm_source=api) |
| Updater | VP, Strategic Finance & Business Operations | Staff / Principal | — | Americas / Canada | 2026-12-13 | [Apply](https://jobicy.com/jobs/161695-vp-strategic-finance-business-operations) |
| Twilio | Staff Software Engineer (L4) | Staff / Principal | — | EMEA / Europe Only | 2026-12-13 | [Apply](https://jobicy.com/jobs/161641-staff-software-engineer-l4) |
| Superside | Senior Account Manager | Senior | — | LATAM Only | 2026-12-13 | [Apply](https://jobicy.com/jobs/161657-senior-account-manager-2) |
| Standard Bots | Applications Engineering Manager (West Coast) | Senior | — | Americas / Canada | 2026-12-13 | [Apply](https://jobicy.com/jobs/161607-applications-engineering-manager-west-coast) |
| Standard Bots | Senior Applications Engineer (West Coast) | Senior | — | Americas / Canada | 2026-12-13 | [Apply](https://jobicy.com/jobs/161605-senior-applications-engineer-west-coast) |
| Spines | AI Video Trailer Creator / Multimedia Content Specialist | Mid-Level | — | LATAM Only | 2026-12-13 | [Apply](https://himalayas.app/companies/spines/jobs/ai-video-trailer-creator-multimedia-content-specialist?utm_source=api) |
| Softtek | Prod Func Cons SAP Finance & Control Ma | Senior | — | APAC / India Only | 2026-12-13 | [Apply](https://himalayas.app/companies/softtek/jobs/prod-func-cons-sap-finance-control-ma?utm_source=api) |
| Sayari | Field Intelligence Analyst (Remote, UAE) | Mid-Level | — | Multi-Region Remote | 2026-12-13 | [Apply](https://jobicy.com/jobs/161636-field-intelligence-analyst-remote-uae) |
| Satellite Office | GK POS Developer | Mid-Level | PHP 300k–PHP 400k | Multi-Region Remote | 2026-12-13 | [Apply](https://himalayas.app/companies/satellite-office/jobs/gk-pos-developer?utm_source=api) |
| Sakinatou Agency | Independent Business Development Partner | Mid-Level | — | Multi-Region Remote | 2026-12-13 | [Apply](https://www.arbeitnow.ch/jobs/companies/sakinatou-agency/independent-business-development-partner-zurich-344958) |
| Relevate Health | Director, Marketing Operations | Staff / Principal | — | Americas / Canada | 2026-12-13 | [Apply](https://himalayas.app/companies/relevate-health/jobs/director-marketing-operations?utm_source=api) |
| Qventus | Director, Client Success | Staff / Principal | — | Americas / Canada | 2026-12-13 | [Apply](https://jobicy.com/jobs/161701-director-client-success) |
| Pylon | Technical Oversight - Post Closing | Mid-Level | — | Americas / Canada | 2026-12-13 | [Apply](https://jobicy.com/jobs/161700-technical-oversight-post-closing) |
| Prosegur | Desarrollador de Soluciones Digitales 2 - Desarrollador de Soluciones Digitales | Entry / Junior | — | Multi-Region Remote | 2026-12-13 | [Apply](https://himalayas.app/companies/prosegur/jobs/desarrollador-de-soluciones-digitales-2-desarrollador-de-soluciones-digitales?utm_source=api) |
| Prosci | Senior Specialist, Cloud Engineer - Canada | Senior | CA$100k–CA$120k | Americas / Canada | 2026-12-13 | [Apply](https://himalayas.app/companies/prosci/jobs/senior-specialist-cloud-engineer-canada?utm_source=api) |
| Particle41 | JD Edwards Data & ERP Consultant | Senior | — | LATAM Only | 2026-12-13 | [Apply](https://jobicy.com/jobs/161620-jd-edwards-data-erp-consultant) |
| Particle41 | Lead DevOps Engineer | Senior | — | Americas / Canada | 2026-12-13 | [Apply](https://jobicy.com/jobs/161625-lead-devops-engineer) |
| Pack.com | Marketing Operations & CRM Specialist | Mid-Level | — | LATAM Only | 2026-12-13 | [Apply](https://himalayas.app/companies/pack-com/jobs/marketing-operations-crm-specialist?utm_source=api) |
| OutSystems | Senior Solution Architect | Senior | — | LATAM Only | 2026-12-13 | [Apply](https://himalayas.app/companies/outsystems/jobs/senior-solution-architect-4357239646?utm_source=api) |
| On City | On City selecciona Desarrollador RPA | Mid-Level | — | LATAM Only | 2026-12-13 | [Apply](https://himalayas.app/companies/on-city/jobs/on-city-selecciona-desarrollador-rpa?utm_source=api) |
| Neros Technologies | Field Instructor | Senior | — | Americas / Canada | 2026-12-13 | [Apply](https://jobicy.com/jobs/161661-field-instructor) |

*Showing 25 of 2326 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
