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
- **Last Synced:** 2026-12-05 (UTC)
- **Live Remote Openings:** 2401 active remote jobs (502 with salary disclosed • 522 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (54 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1029`), Mid-Level (`908`), Staff / Principal (`419`), Entry / Junior (`42`), Intern (`3`)
- **Top Categories:** Engineering (`705`), Sales & Marketing (`470`), AI & Data (`253`), Cloud & DevOps (`173`), Product & Design (`136`)
- **Feed Sources:** Live: Greenhouse (`1549`), Live: Ashby (`589`), Live: RemoteOK (`91`), Live: Jobicy (`50`), Live: Lever (`41`), Live: WorkingNomads (`34`), Live: Himalayas (`20`), Live: Remotive (`14`), Live: Arbeitnow (`13`)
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
| Wheel | Senior Product Manager | Senior | — | Americas / Canada | 2026-12-05 | [Apply](https://jobicy.com/jobs/167519-senior-product-manager-21) |
| Wheel | Senior Sales Executive (Data Solutions) | Senior | — | Americas / Canada | 2026-12-05 | [Apply](https://jobicy.com/jobs/167512-senior-sales-executive-data-solutions) |
| UpGuard | IT Operations Analyst | Mid-Level | — | APAC / India Only | 2026-12-05 | [Apply](https://jobicy.com/jobs/167526-it-operations-analyst-2) |
| Tyson & Mendes LLP | Associate Attorney | Entry / Junior | — | Americas / Canada | 2026-12-05 | [Apply](https://jobicy.com/jobs/167513-associate-attorney) |
| TheHiveCareers | Chief Internal Audit Officer (CIAO) | Staff / Principal | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/thehivecareers/jobs/chief-internal-audit-officer-ciao-188332374?utm_source=api) |
| Temporal Technologies | Senior Account Executive, Growth - Australia | Senior | — | APAC / India Only | 2026-12-05 | [Apply](https://jobicy.com/jobs/167551-senior-account-executive-growth-australia) |
| Temporal Technologies | Sales Director, CEMEA | Staff / Principal | — | EMEA / Europe Only | 2026-12-05 | [Apply](https://jobicy.com/jobs/167550-sales-director-cemea) |
| Temporal Technologies | Senior Recruiter, APJ | Senior | — | APAC / India Only | 2026-12-05 | [Apply](https://jobicy.com/jobs/167547-senior-recruiter-apj) |
| talentpluto | EOR Account Executive | Mid-Level | $100k–$125k | Americas / Canada | 2026-12-05 | [Apply](https://himalayas.app/companies/talentpluto/jobs/eor-account-executive-1321631154?utm_source=api) |
| SwissPeak Partners GmbH | Software Test Engineer | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://www.arbeitnow.ch/jobs/companies/swisspeak-partners-gmbh/remote-software-test-engineer-bern-58095) |
| Solvo Global | Remote Scheduler and Customer Service | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/solvo-global/jobs/remote-scheduler-and-customer-service?utm_source=api) |
| RHBrasil | Vendedor Interno | Mid-Level | — | LATAM Only | 2026-12-05 | [Apply](https://himalayas.app/companies/rhbrasil/jobs/vendedor-interno?utm_source=api) |
| Replit | Senior Field & Event Marketing Manager | Senior | $150k–$180k | Multi-Region Remote | 2026-12-05 | [Apply](https://jobs.ashbyhq.com/replit/673adeda-0d98-47a2-b737-071b2382d86b) |
| Renergo GmbH | Associate Project Finance & IPP (m/w/d) | Entry / Junior | — | Multi-Region Remote | 2026-12-05 | [Apply](https://www.arbeitnow.com/jobs/companies/renergo-gmbh/associate-project-finance-ipp-berlin-25583) |
| Propertyse | Property Manager | Senior | — | LATAM Only | 2026-12-05 | [Apply](https://himalayas.app/companies/propertyse/jobs/property-manager?utm_source=api) |
| ProductNow | Account Executive - Enterprise Insurance | Staff / Principal | — | Americas / Canada | 2026-12-05 | [Apply](https://jobicy.com/jobs/167509-account-executive-enterprise-insurance) |
| Precision Medicine Group | Learning & Development Manager (Clinical Solutions) | Senior | — | LATAM Only | 2026-12-05 | [Apply](https://jobicy.com/jobs/167548-learning-development-manager-clinical-solutions) |
| Phoenix Contact | Technical Industry Development Manager – Cooling | Senior | — | Americas / Canada | 2026-12-05 | [Apply](https://jobicy.com/jobs/167538-technical-industry-development-manager-cooling) |
| Phoenix Contact | Senior Manager, Data Center Technology & Architecture Programs | Senior | — | Americas / Canada | 2026-12-05 | [Apply](https://jobicy.com/jobs/167534-senior-manager-data-center-technology-architecture-programs) |
| Pairedrecruiting | Senior Marketing Manager (SEO, GEO & Social) for a DTC brand (US-Based/Remote) | Senior | — | EMEA / Europe Only | 2026-12-05 | [Apply](https://www.arbeitnow.nl/jobs/companies/pairedrecruiting/senior-marketing-manager-seo-geo-social-for-a-dtc-brand-us-based-remote-netherlands-220470) |
| NeoWork | Sales Development Representative (SDR) | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/neowork/jobs/sales-development-representative-sdr-7205427845?utm_source=api) |
| micro1 | Military Operations Expert – UK | Senior | $80–$170/hr | EMEA / Europe Only | 2026-12-05 | [Apply](https://himalayas.app/companies/micro1/jobs/military-operations-expert-uk?utm_source=api) |
| micro1 | Intelligence & Surveillance Expert – EU | Senior | $80–$170/hr | Worldwide / Anywhere | 2026-12-05 | [Apply](https://himalayas.app/companies/micro1/jobs/intelligence-surveillance-expert-eu?utm_source=api) |
| micro1 | Military Operations Expert – EU | Senior | $90–$170/hr | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/micro1/jobs/military-operations-expert-eu?utm_source=api) |
| micro1 | Insurance Claims Expert, Liability and Property | Senior | $20–$60/hr | Worldwide / Anywhere | 2026-12-05 | [Apply](https://himalayas.app/companies/micro1/jobs/insurance-claims-expert-liability-and-property?utm_source=api) |

*Showing 25 of 2401 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
