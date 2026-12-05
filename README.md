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
- **Live Remote Openings:** 2402 active remote jobs (496 with salary disclosed • 528 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (53 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1034`), Mid-Level (`909`), Staff / Principal (`411`), Entry / Junior (`44`), Intern (`4`)
- **Top Categories:** Engineering (`707`), Sales & Marketing (`472`), AI & Data (`252`), Cloud & DevOps (`170`), Operations & People (`131`)
- **Feed Sources:** Live: Greenhouse (`1549`), Live: Ashby (`589`), Live: RemoteOK (`92`), Live: Jobicy (`50`), Live: WorkingNomads (`35`), Live: Lever (`35`), Live: Himalayas (`20`), Live: Arbeitnow (`17`), Live: Remotive (`15`)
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
| TheHiveCareers | Chief Branch Banking Officer | Staff / Principal | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/thehivecareers/jobs/chief-branch-banking-officer-477551591?utm_source=api) |
| TheHiveCareers | Front End Developer | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/thehivecareers/jobs/front-end-developer-360856494?utm_source=api) |
| SonicWall | Renewals Inside Sales Rep | Entry / Junior | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/sonicwall/jobs/renewals-inside-sales-rep-9046499264?utm_source=api) |
| Solvo Global | HR Assistant (Remote Colombia) | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/solvo-global/jobs/hr-assistant-remote-colombia?utm_source=api) |
| Solvo Global | recruiter bilingue remoto | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/solvo-global/jobs/recruiter-bilingue-remoto?utm_source=api) |
| Solvo Global | Underwriter / Bilingual and Remote | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/solvo-global/jobs/underwriter-bilingual-and-remote?utm_source=api) |
| Replit | Senior Field & Event Marketing Manager | Senior | $150k–$180k | Multi-Region Remote | 2026-12-05 | [Apply](https://jobs.ashbyhq.com/replit/673adeda-0d98-47a2-b737-071b2382d86b) |
| purestorage | Account Executive, Commercial - East Germany | Mid-Level | — | Worldwide / Anywhere | 2026-12-05 | [Apply](https://www.arbeitnow.com/jobs/companies/purestorage/remote-account-executive-commercial-east-germany-446792) |
| Parexel | Site Contracts Associate I/II - GERMAN LANGUAGE REQUIRED | Entry / Junior | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/parexel/jobs/site-contracts-associate-i-ii-german-language-required?utm_source=api) |
| Mindrift | US Adult with Health Insurance - Freelance AI Data Contributor | Entry / Junior | — | Americas / Canada | 2026-12-05 | [Apply](https://himalayas.app/companies/mindrift/jobs/us-adult-with-health-insurance-freelance-ai-data-contributor?utm_source=api) |
| Makersite GmbH | Senior Data Scientist - Research EU/UK (m/f/x) | Senior | — | Multi-Region Remote | 2026-12-05 | [Apply](https://www.arbeitnow.com/jobs/companies/makersite-gmbh/remote-senior-data-scientist-research-eu-uk-berlin-48522) |
| Lifelancer | Medical Science Liaison - Sao Paulo and South Region (POA and Region) | Senior | — | LATAM Only | 2026-12-05 | [Apply](https://himalayas.app/companies/lifelancer/jobs/medical-science-liaison-sao-paulo-and-south-region-poa-and-region?utm_source=api) |
| Lifelancer | Senior Integration Manager | Senior | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/lifelancer/jobs/senior-integration-manager-7338313173?utm_source=api) |
| Lemonway | Technical Support Engineer, L2 | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://www.arbeitnow.fr/jobs/companies/lemonway/remote-technical-support-engineer-l2-paris-343391) |
| HARMAN International | Intern - Graphic Design | Intern | $19–$28/hr | Americas / Canada | 2026-12-05 | [Apply](https://himalayas.app/companies/harman-international/jobs/intern-graphic-design?utm_source=api) |
| GE HealthCare | Sr. Program Manager - Digital Supply Chain | Senior | $133.6k–$200.4k | Americas / Canada | 2026-12-05 | [Apply](https://himalayas.app/companies/ge-healthcare/jobs/sr-program-manager-digital-supply-chain?utm_source=api) |
| Foundever | Customer Services Collections Work At Home - Cali, Barranquilla, Bogotá | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/foundever/jobs/customer-services-collections-work-at-home-cali-barranquilla-bogota?utm_source=api) |
| FanFixApp, LLC | Senior Full-Stack Engineer | Senior | $160k–$200k | Americas / Canada | 2026-12-05 | [Apply](https://himalayas.app/companies/fanfixapp-llc/jobs/senior-full-stack-engineer?utm_source=api) |
| Fal Ai | Event Marketing Lead, Experiential & Partner Events | Senior | — | Worldwide / Anywhere | 2026-12-05 | [Apply](https://www.arbeitnow.com/jobs/companies/fal-ai/remote-event-marketing-lead-experiential-partner-events-456831) |
| Fal Ai | Event Marketing Manager, Integrated Programs | Senior | — | Worldwide / Anywhere | 2026-12-05 | [Apply](https://www.arbeitnow.com/jobs/companies/fal-ai/remote-event-marketing-manager-integrated-programs-499772) |
| Elastic | Senior Solutions Architect (NATO) | Senior | — | Worldwide / Anywhere | 2026-12-05 | [Apply](https://jobs.elastic.co/jobs?gh_jid=7349982&gh_jid=7349982) |
| Description Ciklum | Senior Data Base Reliability Engineer | Senior | — | LATAM Only | 2026-12-05 | [Apply](https://himalayas.app/companies/description-ciklum/jobs/senior-data-base-reliability-engineer?utm_source=api) |
| Constructor | Head of Talent | Staff / Principal | — | Worldwide / Anywhere | 2026-12-05 | [Apply](https://jobs.ashbyhq.com/constructor/f46a4e59-a937-4afe-a575-f1c6fbd13b80) |
| Cardinal Health | Customer Success, SR Specialist Account Management | Senior | $57k–$81.6k | Americas / Canada | 2026-12-05 | [Apply](https://himalayas.app/companies/cardinal-health/jobs/customer-success-sr-specialist-account-management?utm_source=api) |
| Camunda | Enterprise Account Executive III - NA | Senior | — | Worldwide / Anywhere | 2026-12-05 | [Apply](https://www.arbeitnow.com/jobs/companies/camunda/remote-enterprise-account-executive-iii-na-97645) |

*Showing 25 of 2402 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
