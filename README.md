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
- **Last Synced:** 2026-12-14 (UTC)
- **Live Remote Openings:** 2316 active remote jobs (490 with salary disclosed • 524 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (52 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`978`), Mid-Level (`888`), Staff / Principal (`404`), Entry / Junior (`44`), Intern (`2`)
- **Top Categories:** Engineering (`703`), Sales & Marketing (`454`), AI & Data (`230`), Cloud & DevOps (`167`), Product & Design (`124`)
- **Feed Sources:** Live: Greenhouse (`1525`), Live: Ashby (`563`), Live: RemoteOK (`94`), Live: WorkingNomads (`35`), Live: Jobicy (`33`), Live: Himalayas (`20`), Live: Lever (`19`), Live: Arbeitnow (`15`), Live: Remotive (`12`)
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
| ZOLL Medical | Territory Manager Public Safety - LATAM & Caribbean | Senior | — | LATAM Only | 2026-12-14 | [Apply](https://himalayas.app/companies/zoll-medical/jobs/territory-manager-public-safety-latam-caribbean?utm_source=api) |
| SwissPeak Partners GmbH | Software Test Engineer | Mid-Level | — | Multi-Region Remote | 2026-12-14 | [Apply](https://www.arbeitnow.ch/jobs/companies/swisspeak-partners-gmbh/remote-software-test-engineer-bern-347797) |
| SproClub | Responsable marketing | Mid-Level | — | Multi-Region Remote | 2026-12-14 | [Apply](https://www.arbeitnow.fr/jobs/companies/sproclub/responsable-marketing-paris-128008) |
| Rocketscout | Head of Customer Operations | Staff / Principal | — | Multi-Region Remote | 2026-12-14 | [Apply](https://himalayas.app/companies/rocketscout/jobs/head-of-customer-operations?utm_source=api) |
| PHASTAR | Principal Programmer | Staff / Principal | — | APAC / India Only | 2026-12-14 | [Apply](https://himalayas.app/companies/phastar/jobs/principal-programmer-6765910958?utm_source=api) |
| Panda Drum | Sourcing & Supplier Manager | Senior | CNY 25k–CNY 35k | Multi-Region Remote | 2026-12-14 | [Apply](https://himalayas.app/companies/panda-drum/jobs/sourcing-supplier-manager?utm_source=api) |
| LocalStack | Senior Growth Marketing Manager (DemGen) | Senior | CA$139.5k–CA$170.5k | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/localstack/jobs/senior-growth-marketing-manager-demgen?utm_source=api) |
| Health Care Service Corporation | Network Management Consultant - Work From Home | Entry / Junior | $63.3k–$114.3k | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/health-care-service-corporation/jobs/network-management-consultant-work-from-home-7700803401?utm_source=api) |
| HCO Behavioral Health | Remote Healthcare Customer Support Agent | Mid-Level | $16–$33/hr | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/hco-behavioral-health/jobs/remote-healthcare-customer-support-agent?utm_source=api) |
| GE Vernova | Lead Proposals Specialist | Senior | — | LATAM Only | 2026-12-14 | [Apply](https://himalayas.app/companies/ge-vernova/jobs/lead-proposals-specialist?utm_source=api) |
| Forward Blue | Senior Advertising Strategist | Senior | $65k–$75k | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/forward-blue/jobs/senior-advertising-strategist?utm_source=api) |
| Evotym | Business Account Manager | Senior | — | Multi-Region Remote | 2026-12-14 | [Apply](https://himalayas.app/companies/evotym/jobs/business-account-manager-9487457621?utm_source=api) |
| Ecofor Consulting Ltd. BC | Senior Wildlife Biologist | Senior | CA$98.6k–CA$121.3k | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/ecofor-consulting-ltd-bc/jobs/senior-wildlife-biologist?utm_source=api) |
| Dexcom | Sr Software Design Quality Engineer | Senior | $108.7k–$140.7k | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/dexcom/jobs/sr-software-design-quality-engineer?utm_source=api) |
| Deckers Brands | Account Executive - HOKA (Sales) | Mid-Level | — | EMEA / Europe Only | 2026-12-14 | [Apply](https://himalayas.app/companies/deckers-brands/jobs/account-executive-hoka-sales?utm_source=api) |
| Capital One National Association | Staff AI Engineer (Remote Eligible) | Staff / Principal | $244.7k–$335.1k | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/capital-one-national-association/jobs/staff-ai-engineer-remote-eligible?utm_source=api) |
| Atlassian | Regional Sales Development Leader - West & Central | Mid-Level | $152.1k–$239.7k | LATAM Only | 2026-12-14 | [Apply](https://himalayas.app/companies/atlassian/jobs/regional-sales-development-leader-west-central?utm_source=api) |
| Ansrsource | Freelance Subject Matter Expert - Finance & Accounts | Mid-Level | — | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/ansrsource/jobs/freelance-subject-matter-expert-finance-accounts?utm_source=api) |
| AIS (Applied Information Sciences) | AI Engineer | Mid-Level | $100k–$150k | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/ais-applied-information-sciences/jobs/ai-engineer?utm_source=api) |
| Agile Lab | Junior Events & Communication Specialist (Categorie Protette L. 68/99) - Remote | Entry / Junior | €25k–€30k | Multi-Region Remote | 2026-12-14 | [Apply](https://himalayas.app/companies/agile-lab/jobs/junior-events-communication-specialist-categorie-protette-l-68-99-remote?utm_source=api) |
| Accenture | Databricks Ecosystem Business Development Senior Manager | Senior | $149k–$416.4k | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/accenture/jobs/databricks-ecosystem-business-development-senior-manager?utm_source=api) |
| Abeona Therapeutics Inc. | Rare Disease Specialist (Midwest US: Chicago, Indianapolis, Detroit, Kansas City | Senior | $175k–$200k | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/abeona-therapeutics-inc/jobs/rare-disease-specialist-midwest-us-chicago-indianapolis-detroit-kansas-city?utm_source=api) |
| Wasabi Technologies | Channel Development Representative, West | Staff / Principal | — | Americas / Canada | 2026-12-13 | [Apply](https://jobicy.com/jobs/168791-channel-development-representative-west) |
| Vynca | Clinical Manager (LCSW/LMFT) | Senior | — | Americas / Canada | 2026-12-13 | [Apply](https://jobicy.com/jobs/168808-clinical-manager-lcsw-lmft) |
| Vynca | Clinical Manager (RN) | Senior | — | Americas / Canada | 2026-12-13 | [Apply](https://jobicy.com/jobs/168799-clinical-manager-rn) |

*Showing 25 of 2316 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
