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
- **Last Synced:** 2026-11-29 (UTC)
- **Live Remote Openings:** 2546 active remote jobs (559 with salary disclosed • 533 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (55 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1070`), Mid-Level (`988`), Staff / Principal (`439`), Entry / Junior (`43`), Intern (`6`)
- **Top Categories:** Engineering (`749`), Sales & Marketing (`493`), AI & Data (`286`), Cloud & DevOps (`176`), Product & Design (`138`)
- **Feed Sources:** Live: Greenhouse (`1620`), Live: Ashby (`655`), Live: RemoteOK (`93`), Live: Jobicy (`50`), Live: Lever (`43`), Live: WorkingNomads (`33`), Live: Himalayas (`20`), Live: Arbeitnow (`17`), Live: Remotive (`15`)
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
| Wipro Limited | Senior ADP WorkForce Software Consultant (Austin, USA-TX, US, 78753) | Senior | $80k–$158k | Americas / Canada | 2026-11-29 | [Apply](https://himalayas.app/companies/wipro-limited/jobs/senior-adp-workforce-software-consultant-austin-usa-tx-us-78753?utm_source=api) |
| Welo Global | Sterrennacht Catalan - Audio Transcription Generalist | Mid-Level | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164877-sterrennacht-catalan-audio-transcription-generalist) |
| Welo Global | Sterrennacht Catalan - Audio Transcription Adjudicator | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164876-sterrennacht-catalan-audio-transcription-adjudicator) |
| Welo Global | Senior German Patent Linguist | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164875-senior-german-patent-linguist) |
| Welo Global | Romanian Linguist | Senior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://jobicy.com/jobs/164874-romanian-linguist) |
| Welo Global | Partner Lead Experience | Senior | — | LATAM Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164873-partner-lead-experience) |
| Welo Global | MSR Project - Chinese Culture Expert | Mid-Level | — | APAC / India Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164872-msr-project-chinese-culture-expert) |
| Welo Global | English to Spanish Latin America Automotive Linguist | Mid-Level | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164871-english-to-spanish-latin-america-automotive-linguist) |
| Welo Global | English to Serbian (Cyrillic) Review Lead for UI, Marketing & Product Content | Senior | — | APAC / India Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164870-english-to-serbian-cyrillic-review-lead-for-ui-marketing-product-content-2) |
| Welo Global | Ads Quality Rater - Bulgarian (Bulgaria) | Mid-Level | — | Multi-Region Remote | 2026-11-29 | [Apply](https://jobicy.com/jobs/164869-ads-quality-rater-bulgarian-bulgaria-3) |
| Veracyte | Medical Science Liaison | Mid-Level | — | Americas / Canada | 2026-11-29 | [Apply](https://jobicy.com/jobs/164867-medical-science-liaison-2) |
| Veracyte | Manager Software Test Automation | Senior | — | Americas / Canada | 2026-11-29 | [Apply](https://jobicy.com/jobs/164860-manager-software-test-automation-2) |
| Transreport Limited | AI Agent Builder Intern (Student Project / 3- 6 Months) | Intern | — | Multi-Region Remote | 2026-11-29 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/transreport-limited/ai-agent-builder-intern-student-project-3-6-months-london-91002) |
| TEACHY Education | Praktikum CEO Assistenz / Founder's Associate (m/w/d) - 100% Remote - direkt mit dem Gründer | Entry / Junior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://www.arbeitnow.com/jobs/companies/teachy-education/praktikum-ceo-assistenz-founders-associate-100-remote-direkt-mit-dem-grunder-berlin-153742) |
| Talentwelove | SAP ABAP Developer | Mid-Level | — | Multi-Region Remote | 2026-11-29 | [Apply](https://himalayas.app/companies/talentwelove/jobs/sap-abap-developer?utm_source=api) |
| Tala | Manager, CCR Analytics | Senior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://jobicy.com/jobs/164880-manager-ccr-analytics) |
| SyncVR Medical B.V. / GmbH / ApS / Ltd. | Talent & Recruitment Internship | Intern | — | Multi-Region Remote | 2026-11-29 | [Apply](https://www.arbeitnow.nl/jobs/companies/syncvr-medical-bv-gmbh-aps-ltd/talent-recruitment-internship-utrecht-158027) |
| STREET | Sales Manager Retail & Fashion (Equity Based) | Senior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/street/sales-manager-retail-fashion-equity-based-london-194447) |
| Standard Bots | Accounts Payable/Receivable Associate | Entry / Junior | — | Americas / Canada | 2026-11-29 | [Apply](https://jobicy.com/jobs/164864-accounts-payable-receivable-associate) |
| St. Publius Corporate Services Limited | Telefonist/in | Mid-Level | — | Multi-Region Remote | 2026-11-29 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/st-publius-corporate-services-limited/telefonist-in-london-407102) |
| Sezzle | Practicante en Product Management | Entry / Junior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://himalayas.app/companies/sezzle/jobs/practicante-en-product-management?utm_source=api) |
| Scopely | Senior Producer | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164881-senior-producer) |
| RTX | Principle Specialist, Business Systems & Transformation - SAP GTS | Senior | $86.8k–$165.2k | Americas / Canada | 2026-11-29 | [Apply](https://himalayas.app/companies/rtx/jobs/principle-specialist-business-systems-transformation-sap-gts?utm_source=api) |
| RTX | Multifactor Authentication (MFA) Engineer | Mid-Level | $86.8k–$165.2k | Americas / Canada | 2026-11-29 | [Apply](https://himalayas.app/companies/rtx/jobs/multifactor-authentication-mfa-engineer?utm_source=api) |
| Renergo GmbH | Pflicht-Praktikum (m/w/d) Finance & Modelling – Erneuerbare Energien | Mid-Level | — | Multi-Region Remote | 2026-11-29 | [Apply](https://www.arbeitnow.com/jobs/companies/renergo-gmbh/pflicht-praktikum-finance-modelling-erneuerbare-energien-berlin-426652) |

*Showing 25 of 2546 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
