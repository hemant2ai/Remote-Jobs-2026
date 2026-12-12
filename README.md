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
- **Last Synced:** 2026-12-12 (UTC)
- **Live Remote Openings:** 2339 active remote jobs (481 with salary disclosed • 529 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (51 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`982`), Mid-Level (`910`), Staff / Principal (`402`), Entry / Junior (`44`), Intern (`1`)
- **Top Categories:** Engineering (`710`), Sales & Marketing (`455`), AI & Data (`237`), Cloud & DevOps (`176`), Product & Design (`121`)
- **Feed Sources:** Live: Greenhouse (`1530`), Live: Ashby (`562`), Live: RemoteOK (`93`), Live: Jobicy (`46`), Live: WorkingNomads (`35`), Live: Arbeitnow (`22`), Live: Himalayas (`20`), Live: Lever (`19`), Live: Remotive (`12`)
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
| Weiler Consult GmbH | Senior Power BI, Fabric & Datenbank Experte (m/w/d) | Senior | — | Multi-Region Remote | 2026-12-12 | [Apply](https://www.arbeitnow.com/jobs/companies/weiler-consult-gmbh/senior-power-bi-fabric-datenbank-experte-berlin-269405) |
| Truelogic | Junior Back-End Engineer - Management Solutions (Mexico) | Entry / Junior | — | LATAM Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168603-junior-back-end-engineer-management-solutions-mexico) |
| Truelogic | Junior Back-End Engineer - Management Solutions (Brazil) | Entry / Junior | — | LATAM Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168602-junior-back-end-engineer-management-solutions-brazil) |
| Truelogic | Talent Sourcer (Design & Creative) - Technology & Creative Network | Staff / Principal | — | LATAM Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168601-talent-sourcer-design-creative-technology-creative-network) |
| Truelogic | Talent Sourcer (Strategy & Consulting) - Technology & Creative Network | Staff / Principal | — | LATAM Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168599-talent-sourcer-strategy-consulting-technology-creative-network) |
| TRM Labs | Customer Success Systems, Revenue Ops | Mid-Level | — | Americas / Canada | 2026-12-12 | [Apply](https://jobicy.com/jobs/168584-customer-success-systems-revenue-ops) |
| Trading 212 | Internal Audit Manager | Senior | — | EMEA / Europe Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168596-internal-audit-manager) |
| tbo | Partner Lead Experience | Senior | — | LATAM Only | 2026-12-12 | [Apply](https://himalayas.app/companies/tbo/jobs/partner-lead-experience?utm_source=api) |
| Sutherland | Network Engineer \| Bulgaria \| Remote \| USA EST or CST working hours | Senior | — | Multi-Region Remote | 2026-12-12 | [Apply](https://himalayas.app/companies/sutherland/jobs/network-engineer-bulgaria-remote-usa-est-or-cst-working-hours?utm_source=api) |
| Stichting GGZ inGeest | Solution Architect Amsterdam | Mid-Level | — | Multi-Region Remote | 2026-12-12 | [Apply](https://www.arbeitnow.nl/jobs/companies/stichting-ggz-ingeest/remote-solution-architect-amsterdam-469417) |
| StackAdapt | Senior Account Executive | Senior | — | APAC / India Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168600-senior-account-executive-20) |
| StackAdapt | Head of APAC Client Services | Staff / Principal | — | APAC / India Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168598-head-of-apac-client-services-2) |
| Sonicwall | Solutions Engineer | Mid-Level | — | Worldwide / Anywhere | 2026-12-12 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/sonicwall/remote-solutions-engineer-46525) |
| ShopFully | Senior Application Security Engineer | Senior | — | EMEA / Europe Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168597-senior-application-security-engineer-7) |
| SafeLease | Account Manager | Senior | — | Americas / Canada | 2026-12-12 | [Apply](https://jobicy.com/jobs/168646-account-manager-26) |
| SafeLease | Business Development Representative | Mid-Level | — | Americas / Canada | 2026-12-12 | [Apply](https://jobicy.com/jobs/168639-business-development-representative-31) |
| RH Partners | Stage – IA générative & création de vidéos d’Activité Physique Adaptée (APA) | Mid-Level | — | Multi-Region Remote | 2026-12-12 | [Apply](https://www.arbeitnow.fr/jobs/companies/rh-partners/remote-stage-ia-generative-creation-de-videos-dactivite-physique-adaptee-apa-bordeaux-298045) |
| Recare Deutschland GmbH | Site Reliability Engineer (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-12 | [Apply](https://www.arbeitnow.com/jobs/companies/recare-deutschland-gmbh/remote-site-reliability-engineer-berlin-281565) |
| RCM Staff LLC | Patient Care Coordinator (athenahealth, Neurology) | Entry / Junior | — | Multi-Region Remote | 2026-12-12 | [Apply](https://himalayas.app/companies/rcm-staff-llc/jobs/patient-care-coordinator-athenahealth-neurology?utm_source=api) |
| Pigment | Talent Acquisition Manager GTM | Senior | — | EMEA / Europe Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168590-talent-acquisition-manager-gtm) |
| Pigment | Solution Consultant - Switzerland | Staff / Principal | — | EMEA / Europe Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168583-solution-consultant-switzerland) |
| Okta | Senior Manager, Customer Success | Senior | — | EMEA / Europe Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168630-senior-manager-customer-success-4) |
| Okta | Regional Alliance Manager, Mexico | Senior | — | LATAM Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168626-regional-alliance-manager-mexico) |
| NTConsult | Automação de Testes Pleno | Mid-Level | — | LATAM Only | 2026-12-12 | [Apply](https://himalayas.app/companies/ntconsult/jobs/automacao-de-testes-pleno?utm_source=api) |
| Newsweek | Director of Technology, Ad Tech | Staff / Principal | — | LATAM Only | 2026-12-12 | [Apply](https://jobicy.com/jobs/168633-director-of-technology-ad-tech) |

*Showing 25 of 2339 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
