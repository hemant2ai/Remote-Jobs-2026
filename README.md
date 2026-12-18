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
- **Live Remote Openings:** 2326 active remote jobs (467 with salary disclosed • 513 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (51 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`990`), Mid-Level (`892`), Staff / Principal (`399`), Entry / Junior (`42`), Intern (`3`)
- **Top Categories:** Engineering (`696`), Sales & Marketing (`476`), AI & Data (`228`), Cloud & DevOps (`158`), Product & Design (`126`)
- **Feed Sources:** Live: Greenhouse (`1525`), Live: Ashby (`551`), Live: RemoteOK (`92`), Live: Jobicy (`49`), Live: WorkingNomads (`41`), Live: Himalayas (`20`), Live: Arbeitnow (`18`), Live: Lever (`18`), Live: Remotive (`12`)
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
| Vanta | Founding Mid Market Account Executive, Canada | Mid-Level | CA$286k–CA$336k | Americas / Canada | 2026-12-18 | [Apply](https://jobs.ashbyhq.com/vanta/7ac110f0-8f6d-4edb-81ad-e0f8530326b2) |
| Trimble | Business Development Manager - Mid-Market | Senior | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://himalayas.app/companies/trimble/jobs/business-development-manager-mid-market?utm_source=api) |
| Theknotworldwide | Account Executive New Business, French Market (based in Barcelona) | Mid-Level | — | Worldwide / Anywhere | 2026-12-18 | [Apply](https://www.arbeitnow.fr/jobs/companies/theknotworldwide/remote-account-executive-new-business-french-market-based-in-barcelona-288298) |
| Swarmaero | Technical Program Manager, Software | Senior | — | Worldwide / Anywhere | 2026-12-18 | [Apply](https://www.arbeitnow.com/jobs/companies/swarmaero/remote-technical-program-manager-software-63170) |
| Perle | Language Lead - German (Bosnia) | Senior | — | Multi-Region Remote | 2026-12-18 | [Apply](https://himalayas.app/companies/perle/jobs/language-lead-german-bosnia?utm_source=api) |
| Otsuka Pharmaceutical | Vice President, Global Clinical Development, NIR | Staff / Principal | $250k–$388.1k | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/otsuka-pharmaceutical/jobs/vice-president-global-clinical-development-nir?utm_source=api) |
| Legion Health | Staff Psychiatrist (MD or DO) — Remote \| Telehealth \| Full-Time or Part-Time \| W | Staff / Principal | $300k–$500k | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/legion-health/jobs/staff-psychiatrist-md-or-do-remote-telehealth-full-time-or-part-time-w?utm_source=api) |
| Kong | Deal Desk Director - International | Staff / Principal | — | Multi-Region Remote | 2026-12-18 | [Apply](https://himalayas.app/companies/kong/jobs/deal-desk-director-international-7509237532?utm_source=api) |
| Kong | Software Engineer AI Gateway | Mid-Level | €63.8k–€78.8k | Multi-Region Remote | 2026-12-18 | [Apply](https://himalayas.app/companies/kong/jobs/software-engineer-ai-gateway-4666465496?utm_source=api) |
| Jerry | Legal Operations Associate, Compliance & Automation | Entry / Junior | $65k–$90k | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/jerry/jobs/legal-operations-associate-compliance-automation-696841897?utm_source=api) |
| Immiland Canada | Desarrollador/a -React Native | Senior | — | Multi-Region Remote | 2026-12-18 | [Apply](https://himalayas.app/companies/immiland-canada/jobs/desarrollador-a-react-native?utm_source=api) |
| GuidePoint Security LLC | Associate IGA Engineer (Remote in the US) | Entry / Junior | — | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/guidepoint-security-llc/jobs/associate-iga-engineer-remote-in-the-us?utm_source=api) |
| Five9 | Public Relations Manager - Contractor | Senior | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://himalayas.app/companies/five9/jobs/public-relations-manager-contractor?utm_source=api) |
| Creative Chaos | Senior Native Developer (iOS & Android) | Senior | — | Multi-Region Remote | 2026-12-18 | [Apply](https://himalayas.app/companies/csquareonline/jobs/senior-native-developer-ios-android?utm_source=api) |
| CorroHealth | Auditing & Education Consultant - Profee | Senior | — | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/corrohealth/jobs/auditing-education-consultant-profee?utm_source=api) |
| Cohere | Software Engineer, Product Infrastructure — Performance and Scalability | Mid-Level | CA$280k–CA$415k | Americas / Canada | 2026-12-18 | [Apply](https://jobs.ashbyhq.com/cohere/35d85b09-5ba2-4855-87b0-eb195e2b6f91) |
| Cohere | Software Engineer, Product Infrastructure — Cloud Platform | Mid-Level | CA$280k–CA$415k | Americas / Canada | 2026-12-18 | [Apply](https://jobs.ashbyhq.com/cohere/4c4ca464-3613-4d3d-96e1-980dc4f6e6c8) |
| Cohere | Software Engineer, Product Infrastructure — Reliability & Observability | Mid-Level | CA$280k–CA$415k | Multi-Region Remote | 2026-12-18 | [Apply](https://jobs.ashbyhq.com/cohere/c0643e5b-41e0-468d-bec9-62f93eae841c) |
| Clera | Senior Technical Sales Lead, Life Sciences | Senior | $150k–$175k | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/clera/jobs/senior-technical-sales-lead-life-sciences-1890988291?utm_source=api) |
| Claritev | Associate Counsel - Vendor Legal | Entry / Junior | $140k–$165k | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/claritev-com/jobs/associate-counsel-vendor-legal?utm_source=api) |
| City Cast | City Cast Madison, 'Keep it Local' Newsletter Writer | Mid-Level | $40/hr | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/city-cast/jobs/city-cast-madison-keep-it-local-newsletter-writer?utm_source=api) |
| CDW | Principal Lead Engineer - Azure AI - Managed Services | Staff / Principal | $156k–$240k | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/cdw/jobs/principal-lead-engineer-azure-ai-managed-services?utm_source=api) |
| Cars.com | Compliance Analyst | Mid-Level | $46.5k–$55.8k | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/cars-com/jobs/compliance-analyst?utm_source=api) |
| Brandwatch | Principal DevOps Engineer | Staff / Principal | — | LATAM Only | 2026-12-18 | [Apply](https://himalayas.app/companies/brandwatch/jobs/principal-devops-engineer?utm_source=api) |
| AmerisourceBergen | Gestionnaire de cas bilingue/Bilingual Reimbursement Specialist | Mid-Level | CA$45.9k–CA$71.9k | Americas / Canada | 2026-12-18 | [Apply](https://himalayas.app/companies/amerisourcebergen/jobs/gestionnaire-de-cas-bilingue-bilingual-reimbursement-specialist?utm_source=api) |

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
