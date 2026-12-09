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
- **Last Synced:** 2026-12-09 (UTC)
- **Live Remote Openings:** 2335 active remote jobs (499 with salary disclosed • 511 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (52 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`974`), Mid-Level (`904`), Staff / Principal (`415`), Entry / Junior (`41`), Intern (`1`)
- **Top Categories:** Engineering (`684`), Sales & Marketing (`448`), AI & Data (`243`), Cloud & DevOps (`173`), Operations & People (`128`)
- **Feed Sources:** Live: Greenhouse (`1545`), Live: Ashby (`570`), Live: RemoteOK (`85`), Live: Jobicy (`47`), Live: Himalayas (`19`), Live: WorkingNomads (`19`), Live: Lever (`19`), Live: Arbeitnow (`18`), Live: Remotive (`13`)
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
| Wikimedia Foundation | Lead HR Business Partner (Contract) | Senior | — | Worldwide / Anywhere | 2026-12-09 | [Apply](https://job-boards.greenhouse.io/wikimedia/jobs/8465178) |
| Vermont Mutual | Commercial Lines Underwriting Supervisor | Senior | $100k–$125k | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/vermont-mutual/jobs/commercial-lines-underwriting-supervisor?utm_source=api) |
| Vercel | Security Engineer, Cloud | Mid-Level | — | Americas / Canada | 2026-12-09 | [Apply](https://job-boards.greenhouse.io/vercel/jobs/6102335004) |
| Vercel | Security Software Engineer, Detection & Response | Mid-Level | $208k–$312k | Americas / Canada | 2026-12-09 | [Apply](https://job-boards.greenhouse.io/vercel/jobs/6273062004) |
| Veeam Software | Senior Account Executive, Enterprise | Senior | — | EMEA / Europe Only | 2026-12-09 | [Apply](https://jobicy.com/jobs/168183-senior-account-executive-enterprise-5) |
| Vanta | Senior Product Manager, GRC Platform | Senior | $207k–$244k | Multi-Region Remote | 2026-12-09 | [Apply](https://jobs.ashbyhq.com/vanta/7816b5fe-e916-43b8-9200-d0d45298ba9f) |
| Valsoft Corporation | Senior Accountant | Senior | — | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/valsoft-corporation/jobs/senior-accountant?utm_source=api) |
| Uvvo UG (haftungsbeschränkt) | Freelance Recruiter (m/w/d) – auf Provisionsbasis | Mid-Level | — | Multi-Region Remote | 2026-12-09 | [Apply](https://www.arbeitnow.com/jobs/companies/uvvo-ug-haftungsbeschrankt/freelance-recruiter-auf-provisionsbasis-hanover-454123) |
| Upwork | Senior Lead, Governance, Risk and Compliance | Senior | — | Americas / Canada | 2026-12-09 | [Apply](https://job-boards.greenhouse.io/upwork/jobs/8229754003) |
| Ultima Genomics | Senior Field Application Scientist | Senior | — | Americas / Canada | 2026-12-09 | [Apply](https://jobicy.com/jobs/168236-senior-field-application-scientist) |
| Ultima Genomics | Sales Manager, Genomic Tools & Applications, NorCal | Senior | — | Americas / Canada | 2026-12-09 | [Apply](https://jobicy.com/jobs/168227-sales-manager-genomic-tools-applications-norcal) |
| The Business Year | Project Assistant | Mid-Level | — | Multi-Region Remote | 2026-12-09 | [Apply](https://himalayas.app/companies/the-business-year/jobs/project-assistant?utm_source=api) |
| Tebra | AI Senior Forward Deployed Engineer | Senior | $179.5k–$205k | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/tebra/jobs/ai-senior-forward-deployed-engineer?utm_source=api) |
| SwissPeak Partners GmbH | Software Test Engineer | Mid-Level | — | Multi-Region Remote | 2026-12-09 | [Apply](https://www.arbeitnow.ch/jobs/companies/swisspeak-partners-gmbh/remote-software-test-engineer-bern-497135) |
| Stripe | Engineering Manager, Stream Analytics | Senior | — | Multi-Region Remote | 2026-12-09 | [Apply](https://stripe.com/jobs/search?gh_jid=8317310) |
| Stripe | Integrated Campaigns Manager, OpenRouter | Senior | — | Americas / Canada | 2026-12-09 | [Apply](https://stripe.com/jobs/search?gh_jid=8445140) |
| Stepan Company | Senior Field Sales Executive (Remote, US) | Senior | $106k–$167k | Americas / Canada | 2026-12-09 | [Apply](https://himalayas.app/companies/stepan-company/jobs/senior-field-sales-executive-remote-us-1412756455?utm_source=api) |
| Scopely | Principal UX Designer | Staff / Principal | — | Americas / Canada | 2026-12-09 | [Apply](https://jobicy.com/jobs/168235-principal-ux-designer-2) |
| Scopely | Lead UI Designer | Senior | — | Americas / Canada | 2026-12-09 | [Apply](https://jobicy.com/jobs/168226-lead-ui-designer) |
| Rigetti Computing | Senior Counsel, Commercial & Government Contracts | Senior | — | Americas / Canada | 2026-12-09 | [Apply](https://jobicy.com/jobs/168233-senior-counsel-commercial-government-contracts) |
| Redgate | VP Strategic Partners & Alliances | Staff / Principal | — | Americas / Canada | 2026-12-09 | [Apply](https://jobicy.com/jobs/168231-vp-strategic-partners-alliances) |
| Rare Emotion UG | Fashion Designer (m/w/d) – Kollektionsentwicklung | Mid-Level | — | Multi-Region Remote | 2026-12-09 | [Apply](https://www.arbeitnow.com/jobs/companies/rare-emotion-ug/fashion-designer-kollektionsentwicklung-berlin-361557) |
| Rare Emotion UG | Content Creator (m/w/d) – Fashion | Mid-Level | — | Multi-Region Remote | 2026-12-09 | [Apply](https://www.arbeitnow.com/jobs/companies/rare-emotion-ug/content-creator-fashion-berlin-367308) |
| Ramp | Technical Consultant \| Enterprise | Mid-Level | — | Americas / Canada | 2026-12-09 | [Apply](https://jobicy.com/jobs/168230-technical-consultant-enterprise) |
| Polly English | Looking For Online ESL Teachers - Remote- Joining Rewards of up to USD $100 | Mid-Level | — | Americas / Canada | 2026-12-09 | [Apply](https://www.workingnomads.com/job/go/2083667/) |

*Showing 25 of 2335 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
