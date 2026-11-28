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
- **Live Remote Openings:** 2310 active remote jobs (58 with salary disclosed)
- **Curated Remote Companies:** 90 companies (51 with live ATS feeds active)
- **Seniority Breakdown:** Mid-Level (`959`), Senior (`930`), Staff / Principal (`377`), Entry / Junior (`41`), Intern (`3`)
- **Top Categories:** Engineering (`674`), Sales & Marketing (`458`), AI & Data (`245`), Cloud & DevOps (`147`), Product & Design (`129`)
- **Feed Sources:** Live: Greenhouse (`1412`), Live: Ashby (`647`), Live: RemoteOK (`95`), Live: Jobicy (`42`), Live: WorkingNomads (`33`), Live: Lever (`32`), Live: Himalayas (`20`), Live: Remotive (`15`), Live: Arbeitnow (`14`)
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
| Wordbank LLC | PreProduction Coordinator (Remote, India) | Entry / Junior | $10/hr | India / APAC | 2026-11-28 | [Apply](https://himalayas.app/companies/wordbank-llc/jobs/preproduction-coordinator-remote-india?utm_source=api) |
| Veeam Software | Partner Solution Architect - Data & AI Security | Senior | — | EMEA / Europe | 2026-11-28 | [Apply](https://jobicy.com/jobs/164683-partner-solution-architect-data-ai-security) |
| Truelogic | Senior Back-End Engineer (.NET/Azure) - Creative, Media & Social (Mexico) | Senior | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164691-senior-back-end-engineer-net-azure-creative-media-social-mexico) |
| Truelogic | Sr. Mobile Engineer (iOS and Android) - Travel Industry | Senior | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164689-sr-mobile-engineer-ios-and-android-travel-industry) |
| Truelogic | Senior Data Engineer - Real Estate - Brazil | Senior | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164686-senior-data-engineer-real-estate-brazil) |
| Truelogic | Senior Back-End Engineer (.NET/Azure) - Creative, Media & Social (Brazil) | Senior | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164681-senior-back-end-engineer-net-azure-creative-media-social-brazil) |
| Truelogic | Senior Front-End Engineer (Next.js/React) - Real Estate | Senior | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164671-senior-front-end-engineer-next-js-react-real-estate-2) |
| TRM Labs | Staff Agent Engineer - US Remote | Staff / Principal | — | Americas | 2026-11-28 | [Apply](https://jobicy.com/jobs/164706-staff-agent-engineer-us-remote) |
| SupportYourApp | (fluent English & French) Social Media Video Editor | Mid-Level | — | Global / Multi-Region | 2026-11-28 | [Apply](https://himalayas.app/companies/supportyourapp/jobs/fluent-english-french-social-media-video-editor?utm_source=api) |
| Staff Domain Inc. | Civil Designer (AutoCAD & Civil 3D) AU \| WFH | Mid-Level | — | Global / Multi-Region | 2026-11-28 | [Apply](https://himalayas.app/companies/staff-domain-inc/jobs/civil-designer-autocad-civil-3d-au-wfh-591702236?utm_source=api) |
| Samsara | Senior Sales Engineer - UK | Senior | — | EMEA / Europe | 2026-11-28 | [Apply](https://jobicy.com/jobs/164695-senior-sales-engineer-uk-3) |
| Samsara | Senior Sales Engineer - Enterprise UK&I | Senior | — | EMEA / Europe | 2026-11-28 | [Apply](https://jobicy.com/jobs/164694-senior-sales-engineer-enterprise-uk-i) |
| Samsara | Mid-Market Account Executive - Mexico | Staff / Principal | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164693-mid-market-account-executive-mexico-2) |
| Samsara | Manager, Mid-Market Sales Engineering-Mexico | Senior | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164692-manager-mid-market-sales-engineering-mexico) |
| Samsara | Manager, Account Management | Senior | — | EMEA / Europe | 2026-11-28 | [Apply](https://jobicy.com/jobs/164690-manager-account-management-2) |
| Samsara | Installation Coordinator | Mid-Level | — | LATAM | 2026-11-28 | [Apply](https://jobicy.com/jobs/164688-installation-coordinator-2) |
| Samsara | Enterprise Core Sales Engineer - France | Senior | — | EMEA / Europe | 2026-11-28 | [Apply](https://jobicy.com/jobs/164685-enterprise-core-sales-engineer-france) |
| Samsara | Enterprise Core Sales Engineer - DACH | Senior | — | EMEA / Europe | 2026-11-28 | [Apply](https://jobicy.com/jobs/164679-enterprise-core-sales-engineer-dach) |
| Rubrik | Account Executive, Product Sales Specialist (SAAS) - DACH | Mid-Level | — | Global / Anywhere | 2026-11-28 | [Apply](https://www.arbeitnow.com/jobs/companies/rubrik/remote-account-executive-product-sales-specialist-saas-dach-497523) |
| Rockstardevelopers GmbH | Senior Frontend Developer React/TypeScript – Designsystem, Web Components, Barrierefreiheit (m/w/d) | Senior | — | Global / Multi-Region | 2026-11-28 | [Apply](https://www.arbeitnow.com/jobs/companies/rockstardevelopers-gmbh/senior-frontend-developer-react-typescript-designsystem-web-components-barrierefreiheit-stuttgart-139110) |
| RevenueCat | Senior Application Security Engineer | Senior | — | Americas | 2026-11-28 | [Apply](https://jobicy.com/jobs/164672-senior-application-security-engineer-5) |
| QuBit Consulting & Solutions AG | Senior AI Engineer (Java / Spring Boot / Kafka) | Senior | — | Global / Multi-Region | 2026-11-28 | [Apply](https://www.arbeitnow.ch/jobs/companies/qubit-consulting-solutions-ag/remote-senior-ai-engineer-java-spring-boot-kafka-zug-zurich-luzern-bern-127031) |
| Precision Medicine Group | Clinical Research Associate II/ Senior Clinical Research Associate | Entry / Junior | — | EMEA / Europe | 2026-11-28 | [Apply](https://jobicy.com/jobs/164669-clinical-research-associate-ii-senior-clinical-research-associate-2) |
| N2JSoft | Growth Marketer - SaaS B2B | Senior | €42k–€52k | EMEA / Europe | 2026-11-28 | [Apply](https://himalayas.app/companies/n2jsoft/jobs/growth-marketer-saas-b2b?utm_source=api) |
| Minio | Sr Regional Sales Manager, Public Sector (EU) | Senior | — | Global / Anywhere | 2026-11-28 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/minio/remote-sr-regional-sales-manager-public-sector-eu-425971) |

*Showing 25 of 2310 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
