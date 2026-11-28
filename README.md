# 🌍 Remote Jobs Hub 2026 — Live Remote Jobs & Companies Portal

[![CI Validation & Tests](https://github.com/hemant2ai/Remote-Jobs-2026/actions/workflows/ci.yml/badge.svg)](https://github.com/hemant2ai/Remote-Jobs-2026/actions/workflows/ci.yml)
[![Auto-Sync Remote Jobs](https://github.com/hemant2ai/Remote-Jobs-2026/actions/workflows/auto-sync.yml/badge.svg)](https://github.com/hemant2ai/Remote-Jobs-2026/actions/workflows/auto-sync.yml)

A **centralized, auto-updated remote jobs hub** combining a curated directory of **remote-friendly tech & AI companies** (Cloudflare, GitLab, Canonical, Elastic, Tailscale, PostHog, Supabase, Stripe, Databricks, Automattic, Doist, and more) with **live remote job openings** synced every 6 hours across **9 public ATS & remote job feeds**.

- **Interactive Web Portal (GitHub Pages):** [`https://hemant2ai.github.io/Remote-Jobs-2026/`](https://hemant2ai.github.io/Remote-Jobs-2026/)
- **Live Remote Jobs CSV:** [`Remote_Jobs.csv`](Remote_Jobs.csv)
- **Tracked Companies CSV:** [`companies.csv`](companies.csv)

---

## 📊 Live Snapshot

<!-- REMOTE_STATS:START -->
- **Last Synced:** 2026-11-28 (UTC)
- **Live Remote Openings:** 2317 active remote jobs (59 with salary disclosed)
- **Curated Remote Companies:** 90 companies (50 with live ATS feeds active)
- **Seniority Breakdown:** Mid-Level (`951`), Senior (`933`), Staff / Principal (`390`), Entry / Junior (`40`), Intern (`3`)
- **Top Categories:** Engineering (`669`), Sales & Marketing (`467`), AI & Data (`244`), Cloud & DevOps (`148`), Product & Design (`127`)
- **Feed Sources:** Live: Greenhouse (`1410`), Live: Ashby (`646`), Live: RemoteOK (`96`), Live: Jobicy (`50`), Live: WorkingNomads (`34`), Live: Lever (`32`), Live: Himalayas (`20`), Live: Remotive (`16`), Live: Arbeitnow (`13`)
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
| Company | Role | Level | Salary | Region | Posted | Apply |
| --- | --- | --- | --- | --- | --- | --- |
| YipitData | Group Product Manager, Investor Experience | Senior | $185k–$195k | Americas | 2026-11-28 | [Apply](https://himalayas.app/companies/yipitdata/jobs/group-product-manager-investor-experience?utm_source=api) |
| Who Gives A Crap | Director of Brand Strategy | Staff / Principal | — | APAC | 2026-11-28 | [Apply](https://jobicy.com/jobs/164609-director-of-brand-strategy) |
| Wheel | Director, Customer Support | Staff / Principal | — | Americas | 2026-11-28 | [Apply](https://jobicy.com/jobs/157632-director-customer-support) |
| Welo Global | Customs & Trade Compliance Subject Matter Expert (Mexico) | Mid-Level | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/157574-customs-trade-compliance-subject-matter-expert-mexico) |
| Wellhub | Staff Product Manager \| Referral Program and Client Management | Staff / Principal | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164624-staff-product-manager-referral-program-and-client-management) |
| Wellhub | Staff Platform Engineer \| Observability | Staff / Principal | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164619-staff-platform-engineer-observability) |
| Wellhub | Staff Platform Engineer | Staff / Principal | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164617-staff-platform-engineer-5) |
| Wellhub | Staff Corporate Network Engineer \| CorpIT | Staff / Principal | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164615-staff-corporate-network-engineer-corpit) |
| Wellhub | Senior Director of Growth, Web Strategy & Operations | Staff / Principal | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164613-senior-director-of-growth-web-strategy-operations) |
| Wellhub | Head of Growth, Web Strategy & Digital Experience | Staff / Principal | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164611-head-of-growth-web-strategy-digital-experience) |
| Veeam Software | Federal Health (VA, DHA, HHS) Account Executive (Remote: DC/MD/VA) | Staff / Principal | — | Americas | 2026-11-28 | [Apply](https://jobicy.com/jobs/157652-federal-health-va-dha-hhs-account-executive-remote-dc-md-va) |
| Veeam Software | Digital Web Research Analyst | Staff / Principal | — | Americas | 2026-11-28 | [Apply](https://jobicy.com/jobs/157638-digital-web-research-analyst) |
| Twilio | Strategic Account Executive 3 (Central EMEA) | Staff / Principal | — | EMEA / Europe | 2026-11-28 | [Apply](https://jobicy.com/jobs/164606-strategic-account-executive-3-central-emea) |
| Twilio | Staff Data Engineer | Staff / Principal | — | EMEA / Europe | 2026-11-28 | [Apply](https://jobicy.com/jobs/164604-staff-data-engineer-6) |
| Twilio | Presales Engineer | Senior | — | EMEA / Europe | 2026-11-28 | [Apply](https://jobicy.com/jobs/164600-presales-engineer-2) |
| TRM Labs | Threat Intelligence Analyst, Crypto (Transnational Crime Organizations) | Staff / Principal | — | Americas | 2026-11-28 | [Apply](https://jobicy.com/jobs/164605-threat-intelligence-analyst-crypto-transnational-crime-organizations) |
| TRM Labs | Customer Success Manager, Israel | Senior | — | Global / Multi-Region | 2026-11-28 | [Apply](https://jobicy.com/jobs/164601-customer-success-manager-israel) |
| Testlio | Principal Software Architect | Staff / Principal | — | Americas | 2026-11-28 | [Apply](https://jobicy.com/jobs/157679-principal-software-architect-2) |
| Temporal Technologies | Manager, Business Development, APJ | Senior | — | APAC | 2026-11-28 | [Apply](https://jobicy.com/jobs/164602-manager-business-development-apj) |
| Sweat Pants Agency | PPC Marketing Specialist | Mid-Level | — | Global / Multi-Region | 2026-11-28 | [Apply](https://himalayas.app/companies/sweat-pants-agency/jobs/ppc-marketing-specialist-1893240370?utm_source=api) |
| StackAdapt | Account Manager, Western Canada | Senior | — | Americas | 2026-11-28 | [Apply](https://jobicy.com/jobs/157655-account-manager-western-canada) |
| StackAdapt | Art Director | Staff / Principal | — | Americas | 2026-11-28 | [Apply](https://jobicy.com/jobs/157658-art-director-2) |
| StackAdapt | Account Manager, SoCal | Senior | — | Americas | 2026-11-28 | [Apply](https://jobicy.com/jobs/157647-account-manager-socal) |
| StackAdapt | Account Manager, Enterprise | Senior | — | Americas | 2026-11-28 | [Apply](https://jobicy.com/jobs/157637-account-manager-enterprise) |
| StackAdapt | Account Executive, Vertical | Staff / Principal | — | Americas | 2026-11-28 | [Apply](https://jobicy.com/jobs/157631-account-executive-vertical) |

*Showing 25 of 2317 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
