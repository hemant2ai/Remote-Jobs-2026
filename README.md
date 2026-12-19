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
- **Last Synced:** 2026-12-19 (UTC)
- **Live Remote Openings:** 2312 active remote jobs (462 with salary disclosed • 513 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (52 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`970`), Mid-Level (`910`), Staff / Principal (`384`), Entry / Junior (`45`), Intern (`3`)
- **Top Categories:** Engineering (`689`), Sales & Marketing (`472`), AI & Data (`229`), Cloud & DevOps (`150`), Product & Design (`128`)
- **Feed Sources:** Live: Greenhouse (`1515`), Live: Ashby (`549`), Live: RemoteOK (`94`), Live: Jobicy (`48`), Live: WorkingNomads (`39`), Live: Himalayas (`20`), Live: Lever (`18`), Live: Arbeitnow (`16`), Live: Remotive (`13`)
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
| Workiva | Account Executive - Corporate Commercial Expansions | Mid-Level | $172k–$280k | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/workiva/jobs/account-executive-corporate-commercial-expansions?utm_source=api) |
| Vestd | SMB Accountant Executive - UK | Mid-Level | £50k | EMEA / Europe Only | 2026-12-19 | [Apply](https://himalayas.app/companies/vestd/jobs/smb-accountant-executive-uk?utm_source=api) |
| Supabase | Support Associate | Entry / Junior | — | Worldwide / Anywhere | 2026-12-19 | [Apply](https://jobs.ashbyhq.com/supabase/14a394e1-2325-4a8d-9506-e109ed8d0902) |
| Revolution Learning | Part-Time Sales & Marketing Associate | Entry / Junior | $35/hr | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/revolution-learning/jobs/part-time-sales-marketing-associate?utm_source=api) |
| RARO RECRUTAMENTO EM TI LTDA. | Pessoa DevOps Sênior | Senior | — | LATAM Only | 2026-12-19 | [Apply](https://himalayas.app/companies/raro-recrutamento-em-ti-ltda/jobs/pessoa-devops-senior?utm_source=api) |
| nicos GmbH | Junior Account Manager (m/w/d) - Managed Services, Enterprise & Mittelstand | Entry / Junior | — | EMEA / Europe Only | 2026-12-19 | [Apply](https://himalayas.app/companies/nicos-gmbh/jobs/junior-account-manager-m-w-d-managed-services-enterprise-mittelstand?utm_source=api) |
| Moffitt Cancer Center | REV CYCLE SYSTEMS ANALYST II | Mid-Level | $81k–$123.4k | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/moffitt-cancer-center/jobs/rev-cycle-systems-analyst-ii?utm_source=api) |
| Ideasoft | QA Automation Engineer (Backend) | Mid-Level | — | Worldwide / Anywhere | 2026-12-19 | [Apply](https://www.arbeitnow.com/jobs/companies/ideasoft/remote-qa-automation-engineer-backend-330912) |
| HireBoost | Paid Ads Specialist | Mid-Level | $2.5k–$3k | LATAM Only | 2026-12-19 | [Apply](https://himalayas.app/companies/hireboost/jobs/paid-ads-specialist?utm_source=api) |
| HealthSnap | Bilingual - Spanish/English LPN Care Navigator | Entry / Junior | $22–$27/hr | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/healthsnap/jobs/bilingual-spanish-english-lpn-care-navigator?utm_source=api) |
| EquipNet | Wholesale Merchandise Sales Representative | Entry / Junior | $75k–$85k | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/equipnet/jobs/wholesale-merchandise-sales-representative?utm_source=api) |
| Electronic Arts | UX Intern &  Test | Intern | — | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/electronic-arts/jobs/ux-intern-test?utm_source=api) |
| EAB (Education Advisory Board) | Senior Director, Research Advisory Services Terrain Lead (Higher Ed Advancement | Staff / Principal | $95k–$140k | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/eab-education-advisory-board/jobs/senior-director-research-advisory-services-terrain-lead-higher-ed-advancement?utm_source=api) |
| Davies North America | Claim Counsel - D&O/Professional Liability | Senior | $110k–$135k | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/davies-north-america/jobs/claim-counsel-d-o-professional-liability?utm_source=api) |
| CROZ DACH GmbH | Db2 for z/OS Systems Programmer / DBA (w/m/d) in Voll- oder Teilzeit | Mid-Level | €80k–€100k | Multi-Region Remote | 2026-12-19 | [Apply](https://himalayas.app/companies/crozdach/jobs/db2-for-z-os-systems-programmer-dba-w-m-d-in-voll-oder-teilzeit?utm_source=api) |
| Clera | Founding Engineer | Senior | $156k–$182k | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/clera/jobs/founding-engineer-2343761073?utm_source=api) |
| Clera | Regional VP Sales, West | Staff / Principal | — | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/clera/jobs/regional-vp-sales-west-9412067950?utm_source=api) |
| Clera | Product Engineer, Healthcare Operations | Mid-Level | — | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/clera/jobs/product-engineer-healthcare-operations?utm_source=api) |
| Clera | Chief of Staff to the CEO | Staff / Principal | $150k–$225k | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/clera/jobs/chief-of-staff-to-the-ceo?utm_source=api) |
| Aran Industries | Founding Member of Technical Staff - Power Systems Engineer | Staff / Principal | $200k–$275k | Americas / Canada | 2026-12-19 | [Apply](https://himalayas.app/companies/aran-industries/jobs/founding-member-of-technical-staff-power-systems-engineer?utm_source=api) |
| AlphaPet Ventures GmbH | AI & Project Manager (m/w/d) | Senior | — | EMEA / Europe Only | 2026-12-19 | [Apply](https://himalayas.app/companies/alphapet-ventures-gmbh/jobs/ai-project-manager-m-w-d-8232160400?utm_source=api) |
| AIR | MultiCloud Solution Architect \| Remote | Mid-Level | — | LATAM Only | 2026-12-19 | [Apply](https://himalayas.app/companies/aircompany/jobs/multicloud-solution-architect-remote?utm_source=api) |
| Zscaler | Account Executive - Enterprise | Staff / Principal | — | EMEA / Europe Only | 2026-12-18 | [Apply](https://jobicy.com/jobs/169924-account-executive-enterprise-9) |
| Zapier | Sr. Backend Engineer | Senior | ₹6410.1k–₹9615.1k | APAC / India Only | 2026-12-18 | [Apply](https://jobs.ashbyhq.com/zapier/b942f43e-6684-47f5-8caf-36af4cbfa7e8) |
| Z1 Tech | Account Executive, Ad Sales | Mid-Level | — | US Work Auth Only | 2026-12-18 | [Apply](https://remoteOK.com/remote-jobs/remote-account-executive-ad-sales-z1-tech-1139121) |

*Showing 25 of 2312 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
