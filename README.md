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
- **Last Synced:** 2026-12-06 (UTC)
- **Live Remote Openings:** 2412 active remote jobs (497 with salary disclosed • 530 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (54 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1024`), Mid-Level (`916`), Staff / Principal (`426`), Entry / Junior (`43`), Intern (`3`)
- **Top Categories:** Engineering (`714`), Sales & Marketing (`469`), AI & Data (`251`), Cloud & DevOps (`176`), Product & Design (`133`)
- **Feed Sources:** Live: Greenhouse (`1551`), Live: Ashby (`589`), Live: RemoteOK (`89`), Live: Jobicy (`49`), Live: Lever (`43`), Live: WorkingNomads (`34`), Live: Arbeitnow (`23`), Live: Himalayas (`20`), Live: Remotive (`14`)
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
| Zeo Consulting | Forward Deployed Engineer (Remote - Contractor in LATAM) | Senior | — | LATAM Only | 2026-12-06 | [Apply](https://himalayas.app/companies/zeo-consulting/jobs/forward-deployed-engineer-remote-contractor-in-latam?utm_source=api) |
| WE:MARQ | Content-Stratege (m/w/d) – remote | Mid-Level | €3.2k–€4.5k | EMEA / Europe Only | 2026-12-06 | [Apply](https://himalayas.app/companies/we-marq/jobs/content-stratege-m-w-d-remote?utm_source=api) |
| TransPerfect | Collecte de données vocales – France et outre-mer | Mid-Level | — | EMEA / Europe Only | 2026-12-06 | [Apply](https://himalayas.app/companies/transperfect/jobs/collecte-de-donnees-vocales-france-et-outre-mer-42494404?utm_source=api) |
| Scale Sales Teams | Denver Client Relationship Consultant — Remote Discovery Sales | Mid-Level | $2.3k–$3.3k | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/scale-sales-teams/jobs/denver-client-relationship-consultant-remote-discovery-sales?utm_source=api) |
| Rohrer Aesthetics | Regional Sale Director- West | Staff / Principal | $170k–$190k | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/rohrer-aesthetics/jobs/regional-sale-director-west?utm_source=api) |
| Radix | Profissional Business Analyst Sr. | Senior | — | LATAM Only | 2026-12-06 | [Apply](https://himalayas.app/companies/radix/jobs/profissional-business-analyst-sr?utm_source=api) |
| Precision Medicine Group | Learning & Development Manager (Clinical Solutions) | Senior | — | LATAM Only | 2026-12-06 | [Apply](https://himalayas.app/companies/precision-medicine-group/jobs/learning-development-manager-clinical-solutions?utm_source=api) |
| Portacool, LLC | Business Development Representative | Mid-Level | — | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/portacool-llc/jobs/business-development-representative?utm_source=api) |
| Play9 Content Group | Pessoa Analista de Conteúdo \| Prazo Determinado | Mid-Level | — | LATAM Only | 2026-12-06 | [Apply](https://himalayas.app/companies/play9-content-group/jobs/pessoa-analista-de-conteudo-prazo-determinado?utm_source=api) |
| Motorola Solutions | Engineer II Systems Design & Implementation | Mid-Level | — | Multi-Region Remote | 2026-12-06 | [Apply](https://himalayas.app/companies/motorola-solutions/jobs/engineer-ii-systems-design-implementation?utm_source=api) |
| MarketFully | Freelance Translation Editor (Thai) | Mid-Level | — | Multi-Region Remote | 2026-12-06 | [Apply](https://himalayas.app/companies/marketfully/jobs/freelance-translation-editor-thai?utm_source=api) |
| Lockheed Martin Corporation | Systems Engineer Stf - E4 | Senior | $94.4k–$243.5k | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/lockheed-martin-corporation/jobs/systems-engineer-stf-e4?utm_source=api) |
| Handshake | Technical Support Expert | Mid-Level | — | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/handshake/jobs/technical-support-expert?utm_source=api) |
| Guidehouse | Salesforce Quality Assurance, Tester | Entry / Junior | $74k–$124k | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/guidehouse/jobs/salesforce-quality-assurance-tester?utm_source=api) |
| General Dynamics Information Technology | Software Developer – Enterprise Microservices and API Systems | Mid-Level | $72.9k–$98.6k | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/general-dynamics-information-technology/jobs/software-developer-enterprise-microservices-and-api-systems?utm_source=api) |
| FL3XX | Sales Executive - North America | Mid-Level | — | Americas / Canada | 2026-12-06 | [Apply](https://himalayas.app/companies/fl3xx/jobs/sales-executive-north-america?utm_source=api) |
| Enpal | Baubarkeitsanalyst:in (w/m/d) - 100% Home Office | Mid-Level | — | Worldwide / Anywhere | 2026-12-06 | [Apply](https://www.arbeitnow.com/jobs/companies/enpal/remote-baubarkeitsanalystin-100-home-office-382001) |
| Enpal | Montagevorbereitungsterminler:in für Wärmepumpen (w/m/d) | Mid-Level | — | Worldwide / Anywhere | 2026-12-06 | [Apply](https://www.arbeitnow.com/jobs/companies/enpal/remote-montagevorbereitungsterminlerin-fur-warmepumpen-418453) |
| Emplyfy | UK Nominee Director (Remote, Compliance Support Role) | Staff / Principal | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/emplyfy/uk-nominee-director-remote-compliance-support-role-chalkhouse-green-390882) |
| Emplyfy | UK Nominee Director (Part-Time, Remote) | Staff / Principal | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/emplyfy/uk-nominee-director-part-time-remote-chalkhouse-green-220173) |
| Emplyfy | UK Nominee Director | Staff / Principal | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/emplyfy/remote-uk-nominee-director-chalkhouse-green-247318) |
| Emplyfy | Part-Time UK Nominee Director Needed | Staff / Principal | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/emplyfy/remote-part-time-uk-nominee-director-needed-chalkhouse-green-85397) |
| Emplyfy | Flexible Remote Opportunity: UK Nominee Director | Staff / Principal | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/emplyfy/flexible-remote-opportunity-uk-nominee-director-chalkhouse-green-63442) |
| Emplyfy | Remote UK Nominee Director \| Easy Part-Time Opportunity | Staff / Principal | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/emplyfy/remote-uk-nominee-director-easy-part-time-opportunity-chalkhouse-green-236974) |
| Emplyfy | UK Resident Required for Nominee Director Position | Staff / Principal | — | Multi-Region Remote | 2026-12-06 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/emplyfy/remote-uk-resident-required-for-nominee-director-position-chalkhouse-green-211305) |

*Showing 25 of 2412 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
