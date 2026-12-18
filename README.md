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
- **Last Synced:** 2026-12-18 (UTC)
- **Live Remote Openings:** 2327 active remote jobs (462 with salary disclosed • 505 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (51 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`976`), Mid-Level (`918`), Staff / Principal (`390`), Entry / Junior (`41`), Intern (`2`)
- **Top Categories:** Engineering (`695`), Sales & Marketing (`476`), AI & Data (`230`), Cloud & DevOps (`148`), Product & Design (`129`)
- **Feed Sources:** Live: Greenhouse (`1521`), Live: Ashby (`550`), Live: RemoteOK (`92`), Live: Jobicy (`50`), Live: WorkingNomads (`40`), Live: Arbeitnow (`23`), Live: Himalayas (`20`), Live: Lever (`18`), Live: Remotive (`13`)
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
| Xtentio Consulting GmbH | MDM Consultant | Mid-Level | — | Multi-Region Remote | 2026-12-18 | [Apply](https://www.arbeitnow.com/jobs/companies/xtentio-consulting-gmbh/mdm-consultant-berlin-463565) |
| Xsolla | Senior Database Administrator | Senior | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://himalayas.app/companies/xsolla/jobs/senior-database-administrator?utm_source=api) |
| Xsolla | Developer Evangelist - Community | Mid-Level | $150k–$175k | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/xsolla/jobs/developer-evangelist-community?utm_source=api) |
| Wikimedia Foundation | Election Liaison (Contract) | Mid-Level | — | Worldwide / Anywhere | 2026-12-18 | [Apply](https://job-boards.greenhouse.io/wikimedia/jobs/8357083) |
| WeVote | Product Marketing Lead | Senior | — | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/wevote/jobs/product-marketing-lead?utm_source=api) |
| Welo Global | MSR Project - Spanish (Spain) Culture Expert (V2) | Mid-Level | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169849-msr-project-spanish-spain-culture-expert-v2) |
| Welo Global | MSR Project - Korean Culture Expert (V2) | Mid-Level | — | Multi-Region Remote | 2026-12-18 | [Apply](https://jobicy.com/jobs/169847-msr-project-korean-culture-expert-v2) |
| Welo Global | MSR Project - German Quality Control | Mid-Level | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169845-msr-project-german-quality-control) |
| Welo Global | MSR Project - German Culture Expert (V2) | Mid-Level | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169843-msr-project-german-culture-expert-v2) |
| Welo Global | MSR Project - French (France) Culture Expert (V2) | Mid-Level | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169841-msr-project-french-france-culture-expert-v2) |
| Welo Global | MSR Project - English (United Kingdom) Quality Control | Mid-Level | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169839-msr-project-english-united-kingdom-quality-control) |
| Welo Global | MSR Project - English (United Kingdom) Culture Expert (V2) | Mid-Level | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169837-msr-project-english-united-kingdom-culture-expert-v2) |
| Welo Global | Lithuanian Localization QA Tester / Proofreader | Mid-Level | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169835-lithuanian-localization-qa-tester-proofreader) |
| Welo Global | Life Sciences Project Manager | Senior | — | LATAM Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169833-life-sciences-project-manager) |
| Welo Global | Kazakh Localization QA Tester / Proofreader | Mid-Level | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169831-kazakh-localization-qa-tester-proofreader-2) |
| Welo Global | Global Sales Manager - Life Sciences | Senior | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169828-global-sales-manager-life-sciences) |
| Welo Global | German to English Linguists for Patent | Mid-Level | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169826-german-to-english-linguists-for-patent) |
| Welo Global | English to Ukrainian Linguist & Copy Editor for UI, Product & Marketing Content | Mid-Level | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169823-english-to-ukrainian-linguist-copy-editor-for-ui-product-marketing-content) |
| Welo Global | English to Latvian Review Lead for UI, Marketing & Product Content | Senior | — | APAC / India Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169821-english-to-latvian-review-lead-for-ui-marketing-product-content-2) |
| Welo Global | English to Korean Linguist & Copy Editor for UI, Product & Marketing Content | Mid-Level | — | Multi-Region Remote | 2026-12-18 | [Apply](https://jobicy.com/jobs/169819-english-to-korean-linguist-copy-editor-for-ui-product-marketing-content) |
| Welo Global | Data Annotation Project Manager | Senior | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169816-data-annotation-project-manager) |
| Welo Global | Bulgarian Localization QA Tester / Proofreader | Mid-Level | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169814-bulgarian-localization-qa-tester-proofreader-2) |
| Welo Global | Bellatrix: Japanese > Simplified Chinese Lyric Translation Reviewer | Mid-Level | — | Multi-Region Remote | 2026-12-18 | [Apply](https://jobicy.com/jobs/169812-bellatrix-japanese-simplified-chinese-lyric-translation-reviewer) |
| Welo Global | Bellatrix: Japanese > Korean Lyric Translation Reviewer | Mid-Level | — | Multi-Region Remote | 2026-12-18 | [Apply](https://jobicy.com/jobs/169810-bellatrix-japanese-korean-lyric-translation-reviewer) |
| Welo Global | Bellatrix: English > Turkish Lyric Translation Reviewer | Mid-Level | — | Multi-Region Remote | 2026-12-18 | [Apply](https://jobicy.com/jobs/169808-bellatrix-english-turkish-lyric-translation-reviewer) |

*Showing 25 of 2327 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
