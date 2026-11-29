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
- **Live Remote Openings:** 2549 active remote jobs (563 with salary disclosed • 531 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (55 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1079`), Mid-Level (`990`), Staff / Principal (`437`), Entry / Junior (`40`), Intern (`3`)
- **Top Categories:** Engineering (`744`), Sales & Marketing (`494`), AI & Data (`288`), Cloud & DevOps (`175`), Product & Design (`141`)
- **Feed Sources:** Live: Greenhouse (`1621`), Live: Ashby (`656`), Live: RemoteOK (`93`), Live: Jobicy (`50`), Live: Lever (`43`), Live: WorkingNomads (`33`), Live: Himalayas (`20`), Live: Arbeitnow (`18`), Live: Remotive (`15`)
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
| Welo Global | Sterrennacht Catalan - Audio Transcription Generalist | Mid-Level | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164877-sterrennacht-catalan-audio-transcription-generalist) |
| Welo Global | Sterrennacht Catalan - Audio Transcription Adjudicator | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164876-sterrennacht-catalan-audio-transcription-adjudicator) |
| Welo Global | Senior German Patent Linguist | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164875-senior-german-patent-linguist) |
| Welo Global | Romanian Linguist | Senior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://jobicy.com/jobs/164874-romanian-linguist) |
| Welo Global | Partner Lead Experience | Senior | — | LATAM Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164873-partner-lead-experience) |
| Welo Global | MSR Project - Chinese Culture Expert | Mid-Level | — | APAC / India Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164872-msr-project-chinese-culture-expert) |
| Welo Global | English to Spanish Latin America Automotive Linguist | Mid-Level | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164871-english-to-spanish-latin-america-automotive-linguist) |
| Welo Global | English to Serbian (Cyrillic) Review Lead for UI, Marketing & Product Content | Senior | — | APAC / India Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164870-english-to-serbian-cyrillic-review-lead-for-ui-marketing-product-content-2) |
| Welo Global | Ads Quality Rater - Bulgarian (Bulgaria) | Mid-Level | — | Multi-Region Remote | 2026-11-29 | [Apply](https://jobicy.com/jobs/164869-ads-quality-rater-bulgarian-bulgaria-3) |
| virtual7 GmbH | AI Solution Architect (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-11-29 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-ai-solution-architect-nurnberg-mittelfranken-435927) |
| virtual7 GmbH | Senior Oracle Data Engineer (m/w/d) | Senior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-senior-oracle-data-engineer-karlsruhe-430239) |
| virtual7 GmbH | Detection & Security Automation Engineer (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-11-29 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-detection-security-automation-engineer-bonn-178409) |
| Veracyte | Medical Science Liaison | Mid-Level | — | Americas / Canada | 2026-11-29 | [Apply](https://jobicy.com/jobs/164867-medical-science-liaison-2) |
| Veracyte | Manager Software Test Automation | Senior | — | Americas / Canada | 2026-11-29 | [Apply](https://jobicy.com/jobs/164860-manager-software-test-automation-2) |
| veeamsoftware | Senior Counsel, EMEA Employment | Senior | — | Worldwide / Anywhere | 2026-11-29 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/veeamsoftware/remote-senior-counsel-emea-employment-434831) |
| Tala | Manager, CCR Analytics | Senior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://jobicy.com/jobs/164880-manager-ccr-analytics) |
| Standard Bots | Accounts Payable/Receivable Associate | Entry / Junior | — | Americas / Canada | 2026-11-29 | [Apply](https://jobicy.com/jobs/164864-accounts-payable-receivable-associate) |
| Scopely | Senior Producer | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164881-senior-producer) |
| Runware | Senior Security Engineer | Senior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://himalayas.app/companies/runware/jobs/senior-security-engineer-1140687587?utm_source=api) |
| RTX | .NET_Middleware Support Analyst | Mid-Level | $86.8k–$165.2k | Americas / Canada | 2026-11-29 | [Apply](https://himalayas.app/companies/rtx/jobs/net_middleware-support-analyst?utm_source=api) |
| QuBit Consulting & Solutions AG | Senior AI Engineer Kunden-Service | Senior | — | Multi-Region Remote | 2026-11-29 | [Apply](https://www.arbeitnow.ch/jobs/companies/qubit-consulting-solutions-ag/remote-senior-ai-engineer-kunden-service-bern-487704) |
| purestorage | Presales System Engineer, Territory - PACA (Remote: Marseille or Aix-based) | Mid-Level | — | Worldwide / Anywhere | 2026-11-29 | [Apply](https://www.arbeitnow.fr/jobs/companies/purestorage/presales-system-engineer-territory-paca-remote-marseille-or-aix-based-352246) |
| Playson | Senior People Business Partner | Senior | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164888-senior-people-business-partner-4) |
| Playson | Manual QA Engineer (Game Client) | Mid-Level | — | EMEA / Europe Only | 2026-11-29 | [Apply](https://jobicy.com/jobs/164887-manual-qa-engineer-game-client-3) |
| Northrop Grumman | Manager Innovation Engineering 3 | Senior | $166.7k–$276.5k | Americas / Canada | 2026-11-29 | [Apply](https://himalayas.app/companies/northrop-grumman/jobs/manager-innovation-engineering-3?utm_source=api) |

*Showing 25 of 2549 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
