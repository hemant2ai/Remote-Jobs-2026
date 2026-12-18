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
- **Live Remote Openings:** 2298 active remote jobs (455 with salary disclosed • 510 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (51 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`973`), Mid-Level (`888`), Staff / Principal (`392`), Entry / Junior (`42`), Intern (`3`)
- **Top Categories:** Engineering (`687`), Sales & Marketing (`470`), AI & Data (`220`), Cloud & DevOps (`153`), Product & Design (`127`)
- **Feed Sources:** Live: Greenhouse (`1521`), Live: Ashby (`547`), Live: RemoteOK (`92`), Live: Jobicy (`40`), Live: WorkingNomads (`40`), Live: Himalayas (`20`), Live: Lever (`18`), Live: Remotive (`13`), Live: Arbeitnow (`7`)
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
| Zocks | Principal Content Marketer | Staff / Principal | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169749-principal-content-marketer) |
| Zocks | Enterprise Account Executive | Staff / Principal | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169745-enterprise-account-executive-57) |
| Voltera Power | Design Manager (EV Infrastructure) | Senior | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169702-design-manager-ev-infrastructure) |
| Vestis | Director, Digital Marketing | Staff / Principal | — | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/vestis/jobs/director-digital-marketing-9980512035?utm_source=api) |
| Verse | Customer Success Manager | Senior | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169743-customer-success-manager-11) |
| Veeam Software | Sovereign Cloud Manager | Senior | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169729-sovereign-cloud-manager) |
| Veeam Software | Senior Account Executive, Commercial Accounts | Senior | — | Multi-Region Remote | 2026-12-18 | [Apply](https://jobicy.com/jobs/169726-senior-account-executive-commercial-accounts) |
| Veeam Software | Director, Public Sector – UK&I | Staff / Principal | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169724-director-public-sector-uk-i) |
| Vanta | Founding Mid Market Account Executive, Canada | Mid-Level | CA$286k–CA$336k | Americas / Canada | 2026-12-18 | [Apply](https://jobs.ashbyhq.com/vanta/7ac110f0-8f6d-4edb-81ad-e0f8530326b2) |
| Vanilla Technologies | Senior Product Manager | Senior | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169747-senior-product-manager-25) |
| Upwork | Executive Assistant to Chief Operating and Legal Officer | Staff / Principal | — | Americas / Canada | 2026-12-18 | [Apply](https://job-boards.greenhouse.io/upwork/jobs/8221084003) |
| Theknotworldwide | Account Executive New Business, French Market (based in Barcelona) | Mid-Level | — | Worldwide / Anywhere | 2026-12-18 | [Apply](https://www.arbeitnow.fr/jobs/companies/theknotworldwide/remote-account-executive-new-business-french-market-based-in-barcelona-288298) |
| Tendo | Principal Data Analyst | Staff / Principal | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169750-principal-data-analyst) |
| Tendo | Clinical Documentation Specialist (CDS) | Mid-Level | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169746-clinical-documentation-specialist-cds) |
| Submittable | Director, Technical Program Management | Staff / Principal | $145k–$165k | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/submittable/jobs/director-technical-program-management?utm_source=api) |
| StackAdapt | Commercial Counsel | Staff / Principal | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169751-commercial-counsel-8) |
| StackAdapt | Account Manager, Quebec | Senior | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169748-account-manager-quebec) |
| StackAdapt | Account Manager, PNW | Senior | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169742-account-manager-pnw) |
| SEIDOR | Data Specialist | Senior | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://himalayas.app/companies/seidor/jobs/data-specialist?utm_source=api) |
| Rillet | Head of Security | Staff / Principal | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169744-head-of-security-2) |
| Real Gaming | Director of Growth Marketing | Staff / Principal | $8k–$12k | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/real-gaming/jobs/director-of-growth-marketing?utm_source=api) |
| Qualified Digital | Lead Adobe Journey Optimizer (AJO) Architect | Senior | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169707-lead-adobe-journey-optimizer-ajo-architect) |
| Qualified Digital | Lead Adobe Experience Platform (AEP) Architect | Senior | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169704-lead-adobe-experience-platform-aep-architect) |
| Prophecy | Enterprise Account Executive | Staff / Principal | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169700-enterprise-account-executive-56) |
| Proof | Client Service Operations Manager, Creditors Rights | Senior | — | Americas / Canada | 2026-12-18 | [Apply](https://jobicy.com/jobs/169705-client-service-operations-manager-creditors-rights) |

*Showing 25 of 2298 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
