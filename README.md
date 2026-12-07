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
- **Last Synced:** 2026-12-07 (UTC)
- **Live Remote Openings:** 2384 active remote jobs (497 with salary disclosed • 514 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (54 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1008`), Mid-Level (`902`), Staff / Principal (`426`), Entry / Junior (`45`), Intern (`3`)
- **Top Categories:** Engineering (`698`), Sales & Marketing (`459`), AI & Data (`253`), Cloud & DevOps (`178`), Product & Design (`134`)
- **Feed Sources:** Live: Greenhouse (`1548`), Live: Ashby (`589`), Live: RemoteOK (`87`), Live: Jobicy (`47`), Live: Lever (`43`), Live: WorkingNomads (`34`), Live: Himalayas (`19`), Live: Remotive (`14`), Live: Arbeitnow (`3`)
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
| XTEL | Technical Catalyst Lead | Senior | — | Americas / Canada | 2026-12-07 | [Apply](https://himalayas.app/companies/xtel/jobs/technical-catalyst-lead?utm_source=api) |
| Viatris | Director - Product Security Investigations & Special Projects | Staff / Principal | — | EMEA / Europe Only | 2026-12-07 | [Apply](https://himalayas.app/companies/viatris/jobs/director-product-security-investigations-special-projects?utm_source=api) |
| Team Internet | Senior System Engineer - (m/f/d) | Senior | — | EMEA / Europe Only | 2026-12-07 | [Apply](https://himalayas.app/companies/team-internet/jobs/senior-system-engineer-m-f-d?utm_source=api) |
| Talentry, LLC | Sr. Director of Infrastructure (Enterprise) | Staff / Principal | $250k–$300k | Americas / Canada | 2026-12-07 | [Apply](https://himalayas.app/companies/talentry-llc/jobs/sr-director-of-infrastructure-enterprise?utm_source=api) |
| Sysdig | Staff Software Engineer (Monitor Team) | Staff / Principal | €59k–€74k | Multi-Region Remote | 2026-12-07 | [Apply](https://himalayas.app/companies/sysdig/jobs/staff-software-engineer-monitor-team-2104969677?utm_source=api) |
| Projector Creative&Tech Online Institute | Автор/ка курсу «MilTech Legal » (part-time) | Mid-Level | — | EMEA / Europe Only | 2026-12-07 | [Apply](https://himalayas.app/companies/projector-creative-amp-tech-online-institute/jobs/miltech-legal-part-time?utm_source=api) |
| Projector Creative&Tech Online Institute | Автор/ка курсу "AI Product Engineer" (part-time) | Senior | — | EMEA / Europe Only | 2026-12-07 | [Apply](https://himalayas.app/companies/projector-creative-amp-tech-online-institute/jobs/ai-product-engineer-part-time?utm_source=api) |
| MDY | Trabajo Remoto / Atención al Cliente Call Center / Planilla Completa + Bonos con | Entry / Junior | PEN 1.2k | Multi-Region Remote | 2026-12-07 | [Apply](https://himalayas.app/companies/mdy/jobs/trabajo-remoto-atencion-al-cliente-call-center-planilla-completa-bonos-con?utm_source=api) |
| Keyrus | Senior Analytics Engineer | Senior | — | Multi-Region Remote | 2026-12-07 | [Apply](https://himalayas.app/companies/keyrus-tn/jobs/senior-analytics-engineer?utm_source=api) |
| JumpCloud | Engineering Manager, Privileged Access Management (PAM)  - India | Senior | — | APAC / India Only | 2026-12-07 | [Apply](https://himalayas.app/companies/jumpcloud/jobs/engineering-manager-privileged-access-management-pam-india?utm_source=api) |
| Gnosis | Senior DevOps Engineer (Remote from Europe) | Senior | — | Multi-Region Remote | 2026-12-07 | [Apply](https://himalayas.app/companies/gnosis/jobs/senior-devops-engineer-remote-from-europe?utm_source=api) |
| GE Vernova | Power System Protection and Control Engineer | Senior | $98.4k–$164k | Americas / Canada | 2026-12-07 | [Apply](https://himalayas.app/companies/ge-vernova/jobs/power-system-protection-and-control-engineer?utm_source=api) |
| Fortrea | Statistical Programming Opportunities \| Programmer II, Senior & Principal Levels | Staff / Principal | — | Multi-Region Remote | 2026-12-07 | [Apply](https://himalayas.app/companies/fortrea/jobs/statistical-programming-opportunities-programmer-ii-senior-principal-levels?utm_source=api) |
| Binance | KYC & KYB Manager | Senior | — | APAC / India Only | 2026-12-07 | [Apply](https://himalayas.app/companies/binance/jobs/kyc-kyb-manager?utm_source=api) |
| Big Ideas Social Media Inc. | Junior Digital Marketing Manager | Entry / Junior | $9–$11/hr | Multi-Region Remote | 2026-12-07 | [Apply](https://himalayas.app/companies/big-ideas-social-media-inc/jobs/junior-digital-marketing-manager?utm_source=api) |
| Auxmoney Gmbh | Werkstudent im Collections (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-07 | [Apply](https://www.arbeitnow.com/jobs/companies/auxmoney-gmbh/remote-werkstudent-im-collections-dusseldorf-411999) |
| Arpu Telecommunication Services | Carrier Relations Manager -Thailand | Senior | — | Multi-Region Remote | 2026-12-07 | [Apply](https://himalayas.app/companies/arpu-telecommunication-services/jobs/carrier-relations-manager-thailand?utm_source=api) |
| Aretec | Tier 1 Analyst | Entry / Junior | — | Americas / Canada | 2026-12-07 | [Apply](https://himalayas.app/companies/aretec/jobs/tier-1-analyst?utm_source=api) |
| Allsup Employment Services | VA Claims Specialist | Entry / Junior | $35.4k–$45k | Americas / Canada | 2026-12-07 | [Apply](https://himalayas.app/companies/allsup-employment-services/jobs/va-claims-specialist?utm_source=api) |
| Adaptive Biotechnologies | Insurance Specialist | Mid-Level | $22–$27/hr | Americas / Canada | 2026-12-07 | [Apply](https://himalayas.app/companies/adaptive-biotechnologies/jobs/insurance-specialist?utm_source=api) |
| Valdera | Senior Manager, Value Creation (Europe) | Senior | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167778-senior-manager-value-creation-europe) |
| Valdera | Customer Success Manager (Europe) | Senior | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167773-customer-success-manager-europe-2) |
| Twilio | Staff Software Engineer, Developer Success | Staff / Principal | — | US Work Auth Only | 2026-12-06 | [Apply](https://remoteOK.com/remote-jobs/remote-staff-software-engineer-developer-success-twilio-1138632) |
| Trading 212 | AML & Financial Crime Manager | Senior | — | Multi-Region Remote | 2026-12-06 | [Apply](https://jobicy.com/jobs/167738-aml-financial-crime-manager) |
| Trading 212 | Senior Product Manager | Senior | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://jobicy.com/jobs/167734-senior-product-manager-22) |

*Showing 25 of 2384 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
