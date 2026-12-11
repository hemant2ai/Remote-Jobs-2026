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
- **Last Synced:** 2026-12-11 (UTC)
- **Live Remote Openings:** 2337 active remote jobs (489 with salary disclosed • 519 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (53 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`989`), Mid-Level (`895`), Staff / Principal (`407`), Entry / Junior (`44`), Intern (`2`)
- **Top Categories:** Engineering (`704`), Sales & Marketing (`452`), AI & Data (`237`), Cloud & DevOps (`176`), Product & Design (`124`)
- **Feed Sources:** Live: Greenhouse (`1525`), Live: Ashby (`568`), Live: RemoteOK (`93`), Live: Jobicy (`49`), Live: WorkingNomads (`37`), Live: Himalayas (`20`), Live: Lever (`19`), Live: Remotive (`14`), Live: Arbeitnow (`12`)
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
| YOUNG & Associates | AI Solutions Engineer | Mid-Level | — | Americas / Canada | 2026-12-11 | [Apply](https://himalayas.app/companies/young-associates/jobs/ai-solutions-engineer-9039655596?utm_source=api) |
| WeVote | Chief of Staff - Political Data 1 | Staff / Principal | — | Americas / Canada | 2026-12-11 | [Apply](https://himalayas.app/companies/wevote/jobs/chief-of-staff-political-data-1?utm_source=api) |
| WellSpan Health | Registered Nurse-Virtual Care | Mid-Level | — | Americas / Canada | 2026-12-11 | [Apply](https://himalayas.app/companies/wellspan-health/jobs/registered-nurse-virtual-care?utm_source=api) |
| virtual7 GmbH | Strategic Account Manager Public Sector (m/w/d) | Senior | — | Multi-Region Remote | 2026-12-11 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-strategic-account-manager-public-sector-karlsruhe-174480) |
| Veolia | Global Process Safety Engineer | Mid-Level | — | EMEA / Europe Only | 2026-12-11 | [Apply](https://himalayas.app/companies/veolia/jobs/global-process-safety-engineer-2717705929?utm_source=api) |
| Turner & Townsend | Major Programme Setup Lead – Defence & Security | Senior | — | EMEA / Europe Only | 2026-12-11 | [Apply](https://himalayas.app/companies/turner-townsend/jobs/major-programme-setup-lead-defence-security?utm_source=api) |
| Stanley Black & Decker | Senior Business Analyst - Product Master Data Processes | Senior | — | Americas / Canada | 2026-12-11 | [Apply](https://himalayas.app/companies/stanley-black-decker/jobs/senior-business-analyst-product-master-data-processes-8996761183?utm_source=api) |
| SALTYBRANDS | Senior Projektmanager/ Performance Marketing Manager  (m/w/d) mit Kundenkontakt - Remote | Senior | — | Multi-Region Remote | 2026-12-11 | [Apply](https://www.arbeitnow.com/jobs/companies/saltybrands/senior-projektmanager-performance-marketing-manager-mit-kundenkontakt-remote-hamburg-416872) |
| Roman Mayer GmbH Frankfurt | Wirtschaftsinformatiker/-in – Remote (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-11 | [Apply](https://www.arbeitnow.com/jobs/companies/roman-mayer-gmbh-frankfurt/wirtschaftsinformatiker-in-remote-frankfurt-am-main-181553) |
| Roman Mayer GmbH Frankfurt | Grafikdesigner/-in – Remote (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-11 | [Apply](https://www.arbeitnow.com/jobs/companies/roman-mayer-gmbh-frankfurt/grafikdesigner-in-remote-frankfurt-am-main-12198) |
| Roman Mayer GmbH Frankfurt | Werkstudent/in Wirtschaftsinformatik – Remote (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-11 | [Apply](https://www.arbeitnow.com/jobs/companies/roman-mayer-gmbh-frankfurt/werkstudent-in-wirtschaftsinformatik-remote-frankfurt-am-main-288632) |
| RemotePeople | Full Stack Engineer (China) | Mid-Level | — | APAC / India Only | 2026-12-11 | [Apply](https://himalayas.app/companies/remote-people/jobs/full-stack-engineer-china?utm_source=api) |
| Prosci | Senior Specialist, Cloud Engineer - Latin America | Senior | — | LATAM Only | 2026-12-11 | [Apply](https://himalayas.app/companies/prosci/jobs/senior-specialist-cloud-engineer-latin-america?utm_source=api) |
| PandaDoc | Solution Partners Manager | Senior | $150k–$160k | Americas / Canada | 2026-12-11 | [Apply](https://himalayas.app/companies/pandadoc/jobs/solution-partners-manager?utm_source=api) |
| Mindrift | Record POV Videos with Your Phone | Entry / Junior | $5/hr | Multi-Region Remote | 2026-12-11 | [Apply](https://himalayas.app/companies/mindrift/jobs/record-pov-videos-with-your-phone-7928548888?utm_source=api) |
| Mashreq | Senior Manager - Policy and Governance | Senior | — | APAC / India Only | 2026-12-11 | [Apply](https://himalayas.app/companies/mashreq/jobs/senior-manager-policy-and-governance?utm_source=api) |
| Indra | Desarrollador APX/ASO - cem bbva | Mid-Level | — | Multi-Region Remote | 2026-12-11 | [Apply](https://himalayas.app/companies/indra/jobs/desarrollador-apx-aso-cem-bbva?utm_source=api) |
| Garner Health | Enterprise Sales VP, Labor and Trust | Staff / Principal | $425k–$475k | Americas / Canada | 2026-12-11 | [Apply](https://himalayas.app/companies/garner-health/jobs/enterprise-sales-vp-labor-and-trust?utm_source=api) |
| Full Scale | Fractional CTO | Staff / Principal | — | Multi-Region Remote | 2026-12-11 | [Apply](https://himalayas.app/companies/fullscale/jobs/fractional-cto?utm_source=api) |
| Fortive | Sales Manager | Senior | — | Multi-Region Remote | 2026-12-11 | [Apply](https://himalayas.app/companies/fortive/jobs/sales-manager?utm_source=api) |
| Envalior | Account Manager | Senior | — | Americas / Canada | 2026-12-11 | [Apply](https://himalayas.app/companies/envalior/jobs/account-manager?utm_source=api) |
| DigitalOcean | VP, Product Marketing | Staff / Principal | $266.4k–$333k | Worldwide / Anywhere | 2026-12-11 | [Apply](https://www.digitalocean.com/careers/position/apply/?gh_jid=8083896) |
| Deckers Brands | Organizational Change Management Manager | Senior | $108.7k–$146.7k | Americas / Canada | 2026-12-11 | [Apply](https://himalayas.app/companies/deckers-brands/jobs/organizational-change-management-manager?utm_source=api) |
| DataAnnotation | Game Developer | Mid-Level | $100/hr | APAC / India Only | 2026-12-11 | [Apply](https://himalayas.app/companies/dataannotation/jobs/game-developer?utm_source=api) |
| Alliance Animal Health | Central Support Recruitment Manager | Senior | — | Americas / Canada | 2026-12-11 | [Apply](https://himalayas.app/companies/alliance-animal-health/jobs/central-support-recruitment-manager?utm_source=api) |

*Showing 25 of 2337 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
