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
- **Last Synced:** 2026-11-29 (UTC)
- **Live Remote Openings:** 2311 active remote jobs (55 with salary disclosed)
- **Curated Remote Companies:** 90 companies (50 with live ATS feeds active)
- **Seniority Breakdown:** Mid-Level (`952`), Senior (`937`), Staff / Principal (`379`), Entry / Junior (`40`), Intern (`3`)
- **Top Categories:** Engineering (`674`), Sales & Marketing (`452`), AI & Data (`248`), Cloud & DevOps (`145`), Product & Design (`131`)
- **Feed Sources:** Live: Greenhouse (`1412`), Live: Ashby (`647`), Live: RemoteOK (`93`), Live: Jobicy (`43`), Live: WorkingNomads (`33`), Live: Lever (`32`), Live: Himalayas (`19`), Live: Arbeitnow (`17`), Live: Remotive (`15`)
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
| WebEngage | Software Engineer- Frontend | Mid-Level | — | India / APAC | 2026-11-29 | [Apply](https://himalayas.app/companies/webengage/jobs/software-engineer-frontend?utm_source=api) |
| Sourcefit | Sourcing Specialist | Mid-Level | — | Global / Multi-Region | 2026-11-29 | [Apply](https://himalayas.app/companies/sourcefit/jobs/sourcing-specialist?utm_source=api) |
| micro1 | Endocrinologist | Senior | $100–$150/hr | Global / Anywhere | 2026-11-29 | [Apply](https://himalayas.app/companies/micro1/jobs/endocrinologist?utm_source=api) |
| micro1 | Physician Expert Panel | Senior | $100–$150/hr | Global / Anywhere | 2026-11-29 | [Apply](https://himalayas.app/companies/micro1/jobs/physician-expert-panel?utm_source=api) |
| Lawelawe Defense Inc | Software Engineer - Intermediate | Senior | — | Americas | 2026-11-29 | [Apply](https://himalayas.app/companies/lawelawedefense/jobs/software-engineer-intermediate?utm_source=api) |
| Insycle | Customer Success Engineer | Mid-Level | $80k–$100k | Americas | 2026-11-29 | [Apply](https://himalayas.app/companies/insycle/jobs/customer-success-engineer-2895585523?utm_source=api) |
| InfraCloud | SRE - Security Engineer | Mid-Level | ₹2000k–₹3500k | India / APAC | 2026-11-29 | [Apply](https://himalayas.app/companies/infracloud/jobs/sre-security-engineer?utm_source=api) |
| FatturaElettronica APP | Performance Marketing Specialist (PPC, SEO e AEO) | Mid-Level | — | Global / Multi-Region | 2026-11-29 | [Apply](https://himalayas.app/companies/fatturaelettronica-app/jobs/performance-marketing-specialist-ppc-seo-e-aeo?utm_source=api) |
| Clera | Founding Forward Deployed Engineer | Senior | $130k–$215k | Americas | 2026-11-29 | [Apply](https://himalayas.app/companies/clera/jobs/founding-forward-deployed-engineer-4699993748?utm_source=api) |
| Bjak | Full Stack Software Engineer - AI Finance Agent | Mid-Level | — | Americas | 2026-11-29 | [Apply](https://himalayas.app/companies/bjak/jobs/full-stack-software-engineer-ai-finance-agent-7500205945?utm_source=api) |
| Astrana Health | Manager - Data Engineering | Senior | $140k–$160k | Americas | 2026-11-29 | [Apply](https://himalayas.app/companies/astrana-health/jobs/manager-data-engineering-2746589544?utm_source=api) |
| Astrana Health | Manager - Advanced Analytics | Senior | $160k–$170k | Americas | 2026-11-29 | [Apply](https://himalayas.app/companies/astrana-health/jobs/manager-advanced-analytics-6694722543?utm_source=api) |
| AetherCore | Dutch Back Office Agent - Relocation Abroad | Mid-Level | — | Global / Multi-Region | 2026-11-29 | [Apply](https://himalayas.app/companies/aethercore/jobs/dutch-back-office-agent-relocation-abroad-9126143232?utm_source=api) |
| AetherCore | Customer Expert (Italian-Speaking) Remote (Greece) | Mid-Level | — | Global / Multi-Region | 2026-11-29 | [Apply](https://himalayas.app/companies/aethercore/jobs/customer-expert-italian-speaking-remote-greece-7142135108?utm_source=api) |
| AetherCore | Verander je leven: Werk in het buitenland – Nederlandstaligen gezocht | Entry / Junior | €1.5k–€2.2k | Global / Multi-Region | 2026-11-29 | [Apply](https://himalayas.app/companies/aethercore/jobs/verander-je-leven-werk-in-het-buitenland-nederlandstaligen-gezocht?utm_source=api) |
| AetherCore | Customer Support HIRING NOW / Work REMOTELY | Mid-Level | — | Global / Multi-Region | 2026-11-29 | [Apply](https://himalayas.app/companies/aethercore/jobs/customer-support-hiring-now-work-remotely?utm_source=api) |
| AetherCore | Service Client par Email – Freelance \| Travail 100 % à Distance | Mid-Level | — | EMEA / Europe | 2026-11-29 | [Apply](https://himalayas.app/companies/aethercore/jobs/service-client-par-email-freelance-travail-100-a-distance-1813141016?utm_source=api) |
| AetherCore | Outbound Sales for Norwegian-Speaking Freelancer | Mid-Level | — | Global / Multi-Region | 2026-11-29 | [Apply](https://himalayas.app/companies/aethercore/jobs/outbound-sales-for-norwegian-speaking-freelancer?utm_source=api) |
| Adhoq | Senior Media Buyer (Dating) \| Remote (Europe, ±3h CET overlap) | Senior | — | Global / Multi-Region | 2026-11-29 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/adhoq/senior-media-buyer-dating-remote-europe-3h-cet-overlap-london-294642) |
| Accenture | SAP Product Costing / Margin Analysis Manager – Products (CG&S, Life Sciences, I | Senior | $80.4k–$293.8k | Americas | 2026-11-29 | [Apply](https://himalayas.app/companies/accenture/jobs/sap-product-costing-margin-analysis-manager-products-cg-s-life-sciences-i?utm_source=api) |
| Vultr | Logistics Analyst | Mid-Level | — | Americas | 2026-11-28 | [Apply](https://remoteOK.com/remote-jobs/remote-logistics-analyst-vultr-1138240) |
| Vultr | Senior Software Engineer, Cloud Networking | Senior | — | Americas | 2026-11-28 | [Apply](https://remoteOK.com/remote-jobs/remote-senior-software-engineer-cloud-networking-vultr-1138239) |
| Veeam Software | Partner Solution Architect - Data & AI Security | Senior | — | EMEA / Europe | 2026-11-28 | [Apply](https://jobicy.com/jobs/164683-partner-solution-architect-data-ai-security) |
| Truelogic Software | Senior Full-stack Engineer (React/Node) (Backend-Focused) - Real Estate  - Brazil/Remote | Senior | — | Global / Multi-Region | 2026-11-28 | [Apply](https://remoteOK.com/remote-jobs/remote-senior-full-stack-engineer-react-node-backend-focused-real-estate-brazil-remote-truelogic-software-1138238) |
| Truelogic Software | Senior Data Engineer - Real Estate | Senior | — | Global / Multi-Region | 2026-11-28 | [Apply](https://remoteOK.com/remote-jobs/remote-senior-data-engineer-real-estate-truelogic-software-1138237) |

*Showing 25 of 2311 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
