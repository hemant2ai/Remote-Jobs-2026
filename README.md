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
- **Last Synced:** 2026-12-08 (UTC)
- **Live Remote Openings:** 2387 active remote jobs (508 with salary disclosed • 521 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (52 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`995`), Mid-Level (`921`), Staff / Principal (`420`), Entry / Junior (`50`), Intern (`1`)
- **Top Categories:** Engineering (`693`), Sales & Marketing (`455`), AI & Data (`245`), Cloud & DevOps (`179`), Product & Design (`134`)
- **Feed Sources:** Live: Greenhouse (`1543`), Live: Ashby (`576`), Live: RemoteOK (`86`), Live: Jobicy (`50`), Live: Lever (`39`), Live: WorkingNomads (`34`), Live: Arbeitnow (`24`), Live: Himalayas (`20`), Live: Remotive (`15`)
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
| Veeva Systems | Account Partner - Commercial | Senior | $80k–$300k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/account-partner-commercial-5073875312?utm_source=api) |
| Veeva Systems | Business Consultant - Patient Analytics | Mid-Level | $70k–$140k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/business-consultant-patient-analytics?utm_source=api) |
| Veeva Systems | Account Partner - Data Cloud | Mid-Level | $80k–$300k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/account-partner-data-cloud?utm_source=api) |
| Veeva Systems | Business Consultant - R&D | Mid-Level | €49k–€80k | EMEA / Europe Only | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/business-consultant-r-d-609163973?utm_source=api) |
| Veeva Systems | Account Partner - Marketing Analytics | Senior | $80k–$300k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/account-partner-marketing-analytics?utm_source=api) |
| Veeva Systems | Business Consultant - Global Analytics | Senior | $70k–$140k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/business-consultant-global-analytics?utm_source=api) |
| Veeva Systems | Business Consultant - Global Medical Business Consulting | Senior | €49k–€80k | EMEA / Europe Only | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/business-consultant-global-medical-business-consulting-3994028138?utm_source=api) |
| Veeva Systems | Associate Field Marketing Manager / Manager | Entry / Junior | €40k–€90k | EMEA / Europe Only | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/associate-field-marketing-manager-manager-2982082793?utm_source=api) |
| Veeva Systems | Commercial Services CRM Manager | Senior | $100k–$200k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/commercial-services-crm-manager?utm_source=api) |
| Veeva Systems | Business Consultant - Medical Content | Mid-Level | CA$115k–CA$165k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/business-consultant-medical-content-9291162521?utm_source=api) |
| Veeva Systems | Account Partner | Senior | €110k–€220k | Multi-Region Remote | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/account-partner-977052174?utm_source=api) |
| Veeva Systems | Business Systems Analyst - IT Finance | Mid-Level | $70k–$110k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/business-systems-analyst-it-finance?utm_source=api) |
| Veeva Systems | Account Partner Quality - Biotech | Mid-Level | $80k–$300k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/account-partner-quality-biotech?utm_source=api) |
| Veeva Systems | Account Partner - CRO | Mid-Level | €100k–€170k | EMEA / Europe Only | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/account-partner-cro-7887728450?utm_source=api) |
| Veeva Systems | Associate Manager - Field Marketing | Entry / Junior | $65k–$115k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/associate-manager-field-marketing?utm_source=api) |
| Veeva Systems | Associate Quality Engineer | Entry / Junior | CA$55k–CA$95k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/associate-quality-engineer?utm_source=api) |
| Veeva Systems | Account Partner - R&D | Senior | $80k–$300k | Americas / Canada | 2026-12-08 | [Apply](https://himalayas.app/companies/veeva-systems/jobs/account-partner-r-d?utm_source=api) |
| Upstart | Software Engineer, Delivery | Mid-Level | — | Americas / Canada | 2026-12-08 | [Apply](https://careers.upstart.com/jobs?gh_jid=8159614) |
| Upstart | Software Engineer, Developer Platform | Mid-Level | — | Americas / Canada | 2026-12-08 | [Apply](https://careers.upstart.com/jobs?gh_jid=8026826) |
| Trusted Shops SE (DE) | Senior Product Manager Growth (f/m/d) | Senior | — | Multi-Region Remote | 2026-12-08 | [Apply](https://www.arbeitnow.com/jobs/companies/trusted-shops-se-de/remote-senior-product-manager-growth-cologne-366098) |
| Tailscale | GTM Engineer | Mid-Level | — | EMEA / Europe Only | 2026-12-08 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4761528005) |
| Sumo Logic | Staff Site Reliability Engineer, FinOps | Staff / Principal | — | Multi-Region Remote | 2026-12-08 | [Apply](https://jobicy.com/jobs/168045-staff-site-reliability-engineer-finops) |
| Stripe | Deal Pricing Lead | Senior | — | Multi-Region Remote | 2026-12-08 | [Apply](https://stripe.com/jobs/search?gh_jid=8397983) |
| Stripe | Partner Development Manager, Link - Payments Partnerships | Senior | — | Americas / Canada | 2026-12-08 | [Apply](https://stripe.com/jobs/search?gh_jid=8090126) |
| Stanley Consultants | Client Service Manager | Senior | — | Americas / Canada | 2026-12-08 | [Apply](https://jobicy.com/jobs/168089-client-service-manager) |

*Showing 25 of 2387 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
