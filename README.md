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
- **Live Remote Openings:** 2403 active remote jobs (495 with salary disclosed • 522 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (54 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1023`), Mid-Level (`910`), Staff / Principal (`421`), Entry / Junior (`45`), Intern (`4`)
- **Top Categories:** Engineering (`705`), Sales & Marketing (`468`), AI & Data (`257`), Cloud & DevOps (`174`), Product & Design (`134`)
- **Feed Sources:** Live: Greenhouse (`1549`), Live: Ashby (`589`), Live: RemoteOK (`90`), Live: Jobicy (`50`), Live: Lever (`43`), Live: WorkingNomads (`34`), Live: Himalayas (`20`), Live: Arbeitnow (`14`), Live: Remotive (`14`)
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
| Zscaler | Information Security Engineer | Senior | — | Multi-Region Remote | 2026-12-05 | [Apply](https://jobicy.com/jobs/167590-information-security-engineer-3) |
| Workato | Senior Rust Developer | Senior | — | EMEA / Europe Only | 2026-12-05 | [Apply](https://jobicy.com/jobs/167581-senior-rust-developer-2) |
| Wintermeyer Ventures | Tax Opportunities, Staff to Director Level | Staff / Principal | $75k–$160k | Americas / Canada | 2026-12-05 | [Apply](https://himalayas.app/companies/wintermeyer-ventures/jobs/tax-opportunities-staff-to-director-level?utm_source=api) |
| virtual7 GmbH | Kubernetes Administrator/Private Cloud Engineer (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-kubernetes-administrator-private-cloud-engineer-karlsruhe-146586) |
| virtual7 GmbH | Senior GCA Infrastructure Engineer (m/w/d) | Senior | — | Multi-Region Remote | 2026-12-05 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-senior-gca-infrastructure-engineer-bonn-263342) |
| virtual7 GmbH | Cloud DevSecOps Engineer – Software Supply Chain Security (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-cloud-devsecops-engineer-software-supply-chain-security-bonn-293150) |
| virtual7 GmbH | Senior Service Mesh Engineer – Linkerd & Multicluster (m/w/d) | Senior | — | Multi-Region Remote | 2026-12-05 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-senior-service-mesh-engineer-linkerd-multicluster-bonn-113468) |
| VAme Ltd | B2B Marketing Specialist – Demand Generation & Outbound Campaigns | Mid-Level | — | Worldwide / Anywhere | 2026-12-05 | [Apply](https://himalayas.app/companies/vame-ltd/jobs/b2b-marketing-specialist-demand-generation-outbound-campaigns?utm_source=api) |
| VAme Ltd | DIGITAL GROWTH INTERN – LUXURY RETAIL | Intern | — | Worldwide / Anywhere | 2026-12-05 | [Apply](https://himalayas.app/companies/vame-ltd/jobs/digital-growth-intern-luxury-retail?utm_source=api) |
| VAme Ltd | Experienced Freight Agent | Mid-Level | — | Worldwide / Anywhere | 2026-12-05 | [Apply](https://himalayas.app/companies/vame-ltd/jobs/experienced-freight-agent-8595828930?utm_source=api) |
| UpGuard | IT Operations Analyst | Mid-Level | — | APAC / India Only | 2026-12-05 | [Apply](https://jobicy.com/jobs/167526-it-operations-analyst-2) |
| TheHiveCareers | Chief AML Officer | Staff / Principal | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/thehivecareers/jobs/chief-aml-officer-9801812317?utm_source=api) |
| TheHiveCareers | Chief Regulatory Affairs Officer (CRAO) | Staff / Principal | — | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/thehivecareers/jobs/chief-regulatory-affairs-officer-crao-6390034701?utm_source=api) |
| The Ricky Joy Company | Bilingual Administrative Assistant | Mid-Level | COP 3500k | Multi-Region Remote | 2026-12-05 | [Apply](https://himalayas.app/companies/the-ricky-joy-company/jobs/bilingual-administrative-assistant?utm_source=api) |
| The Descartes | Business Development Representative (US) | Mid-Level | CA$50k–CA$55k | Americas / Canada | 2026-12-05 | [Apply](https://himalayas.app/companies/the-descartes/jobs/business-development-representative-us?utm_source=api) |
| Tenable | Technical Support Engineer | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://jobicy.com/jobs/167580-technical-support-engineer-11) |
| Temporal Technologies | Senior Account Executive, Growth - Australia | Senior | — | APAC / India Only | 2026-12-05 | [Apply](https://jobicy.com/jobs/167551-senior-account-executive-growth-australia) |
| Temporal Technologies | Sales Director, CEMEA | Staff / Principal | — | EMEA / Europe Only | 2026-12-05 | [Apply](https://jobicy.com/jobs/167550-sales-director-cemea) |
| Temporal Technologies | Senior Recruiter, APJ | Senior | — | APAC / India Only | 2026-12-05 | [Apply](https://jobicy.com/jobs/167547-senior-recruiter-apj) |
| Talentful | Senior GTM Recruiter (6-month FTC) | Senior | — | EMEA / Europe Only | 2026-12-05 | [Apply](https://jobicy.com/jobs/167584-senior-gtm-recruiter-6-month-ftc) |
| Talentful | Senior Technical Recruiter (6-month FTC) | Senior | — | EMEA / Europe Only | 2026-12-05 | [Apply](https://jobicy.com/jobs/167576-senior-technical-recruiter-6-month-ftc) |
| SwissPeak Partners GmbH | Software Test Engineer | Mid-Level | — | Multi-Region Remote | 2026-12-05 | [Apply](https://www.arbeitnow.ch/jobs/companies/swisspeak-partners-gmbh/remote-software-test-engineer-bern-58095) |
| Superside | AI Solutions Engineer | Mid-Level | — | Americas / Canada | 2026-12-05 | [Apply](https://jobicy.com/jobs/167559-ai-solutions-engineer-3) |
| Salesloft | Senior Commercial Account Manager | Senior | — | Americas / Canada | 2026-12-05 | [Apply](https://jobicy.com/jobs/167564-senior-commercial-account-manager-3) |
| Salesloft | Customer Success Manager | Senior | — | Americas / Canada | 2026-12-05 | [Apply](https://jobicy.com/jobs/167557-customer-success-manager-73) |

*Showing 25 of 2403 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
