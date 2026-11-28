# 🌍 Remote Jobs Hub 2026 — 52+ Companies & Live Feed Portal

[![CI Validation & Tests](https://github.com/hemant2ai/Remote-Jobs-2026/actions/workflows/ci.yml/badge.svg)](https://github.com/hemant2ai/Remote-Jobs-2026/actions/workflows/ci.yml)
[![Auto-Sync Remote Jobs](https://github.com/hemant2ai/Remote-Jobs-2026/actions/workflows/auto-sync.yml/badge.svg)](https://github.com/hemant2ai/Remote-Jobs-2026/actions/workflows/auto-sync.yml)

A **centralized, auto-updated remote jobs hub** combining a curated directory of **52 remote-friendly tech companies** (Cloudflare, GitLab, Atlassian, Docker, Shopify, Automattic, Canonical, Buffer, Doist, Contra, and more) with **live auto-synced remote job openings** fetched every 6 hours.

- **Interactive Web Portal (GitHub Pages):** [`https://hemant2ai.github.io/Remote-Jobs-2026/`](https://hemant2ai.github.io/Remote-Jobs-2026/)
- **Live Remote Jobs CSV:** [`Remote_Jobs.csv`](Remote_Jobs.csv)
- **52 Companies Directory CSV:** [`companies.csv`](companies.csv)

---

## 📊 Live Snapshot

<!-- REMOTE_STATS:START -->
- **Last Synced:** 2026-11-28 (UTC)
- **Live Remote Openings:** 922 active remote jobs
- **Curated Remote Companies:** 52 companies (18 with live ATS feeds active)
- **Top Categories:** Engineering (`255`), Sales & Marketing (`183`), AI & Data (`93`), Cloud & DevOps (`65`), Product & Design (`50`)
- **Feed Sources:** Live: Greenhouse (`770`), Live: Ashby (`123`), Live: Remotive (`16`), Live: Arbeitnow (`13`)
<!-- REMOTE_STATS:END -->

---

## 🏗 How It Works

```mermaid
flowchart LR
    A[52 Remote Companies\ncompanies.csv] --> C[updater.py]
    B[Public ATS & Remote Feeds\nGreenhouse + Ashby + Remotive + Arbeitnow] --> C
    C --> D[Remote_Jobs.csv]
    C --> E[data/remote_jobs.json]
    C --> F[README.md Live Table]
    E --> G[index.html Portal\nJobs + Companies + Tracker]
    D --> H[filter.py & stats.py CLI]
```

---

## 🔥 Latest Live Remote Openings (Auto-Updated)

<!-- REMOTE_TABLE:START -->
| Company | Role | Category | Region | Posted | Apply |
| --- | --- | --- | --- | --- | --- |
| QuBit Consulting & Solutions AG | Senior AI Engineer (Java / Spring Boot / Kafka) | AI & Data | Global / Multi-Region | 2026-11-28 | [Apply](https://www.arbeitnow.ch/jobs/companies/qubit-consulting-solutions-ag/remote-senior-ai-engineer-java-spring-boot-kafka-zug-zurich-luzern-bern-127031) |
| Kevin Kehr | Werkstudent (m/w/d) – Finance & Beratung (unternehmerisch, leistungsbasiert) | Operations & People | Global / Multi-Region | 2026-11-28 | [Apply](https://www.arbeitnow.com/jobs/companies/kevin-kehr/remote-werkstudent-finance-beratung-unternehmerisch-leistungsbasiert-hamburg-497375) |
| Hypertrics GmbH | Teamleiter Jahresabschluss / Steuerberater (m/w/d) | Engineering | Global / Multi-Region | 2026-11-28 | [Apply](https://www.arbeitnow.com/jobs/companies/hypertrics-gmbh/remote-teamleiter-jahresabschluss-steuerberater-dresden-68358) |
| Go For Climate e.V. | Ehrenamtliche/r Mitarbeiter:innen Projektmanagement Städtepartnerschaften (m/w/d) für "Live Peace" | Engineering | Global / Multi-Region | 2026-11-28 | [Apply](https://www.arbeitnow.com/jobs/companies/go-for-climate-ev/ehrenamtliche-r-mitarbeiterinnen-projektmanagement-stadtepartnerschaften-fur-live-peace-beckingen-318471) |
| Yopeso Romania SRL | Senior Commercial & AI Solutions Partner | AI & Data | Global / Multi-Region | 2026-11-27 | [Apply](https://www.arbeitnow.com/jobs/companies/yopeso-romania-srl/remote-senior-commercial-ai-solutions-partner-berlin-262836) |
| GitLab | Data Scientist, Enterprise Analytics | AI & Data | EMEA / Europe | 2026-11-27 | [Apply](https://job-boards.greenhouse.io/gitlab/jobs/8963786002) |
| GitLab | Engineering Manager, Security Platform: Authentication | Security | India / APAC | 2026-11-27 | [Apply](https://job-boards.greenhouse.io/gitlab/jobs/8929723002) |
| Excelya | Senior RWE Program Manager - Data/IA Expert | Engineering | EMEA / Europe | 2026-11-27 | [Apply](https://www.arbeitnow.fr/jobs/companies/excelya/remote-senior-rwe-program-manager-data-ia-expert-paris-435162) |
| cyberunity AG | Senior SOC Analyst | Security | Global / Multi-Region | 2026-11-27 | [Apply](https://www.arbeitnow.ch/jobs/companies/cyberunity-ag/senior-soc-analyst-secops-specialist-zurich-98324) |
| Cloudflare | Distributed Systems Engineer - Data Platform (Delivery, Database, Retrieval) | Cloud & DevOps | Global / Multi-Region | 2026-11-27 | [Apply](https://boards.greenhouse.io/cloudflare/jobs/7462801?gh_jid=7462801) |
| Cloudbeds | Accounting Specialist - Thailand | AI & Data | Global / Multi-Region | 2026-11-27 | [Apply](https://job-boards.greenhouse.io/cloudbeds/jobs/4741829005) |
| Cloudbeds | Sales Manager - DACH | Sales & Marketing | EMEA / Europe | 2026-11-27 | [Apply](https://job-boards.greenhouse.io/cloudbeds/jobs/4753873005) |
| Cloudbeds | Sales Manager - France | Sales & Marketing | EMEA / Europe | 2026-11-27 | [Apply](https://job-boards.greenhouse.io/cloudbeds/jobs/4753930005) |
| celebrate company GmbH | Senior DevOps Engineer (m/w/d) | Cloud & DevOps | Global / Multi-Region | 2026-11-27 | [Apply](https://www.arbeitnow.com/jobs/companies/celebrate-company-gmbh/remote-senior-devops-engineer-hamburg-216097) |
| Canonical | Manager, People Analytics | AI & Data | Americas | 2026-11-27 | [Apply](https://job-boards.greenhouse.io/canonical/jobs/7836561) |
| BBHT Beratungsgesellschaft mbH & Co. KG | Initiativbewerbung IT, Consulting & Softwareentwicklung (w/m/d) | Engineering | Global / Multi-Region | 2026-11-27 | [Apply](https://www.arbeitnow.com/jobs/companies/bbht-beratungsgesellschaft-mbh-co-kg/remote-initiativbewerbung-it-consulting-softwareentwicklung-munster-332055) |
| BBHT Beratungsgesellschaft mbH & Co. KG | Senior Meldewesenspezialist:in / IT Business Analyst (w/m/d) | Engineering | Global / Multi-Region | 2026-11-27 | [Apply](https://www.arbeitnow.com/jobs/companies/bbht-beratungsgesellschaft-mbh-co-kg/remote-senior-meldewesenspezialistin-it-business-analyst-munster-27459) |
| BBHT Beratungsgesellschaft mbH & Co. KG | Senior Java Entwickler:in / Java Developer Backend (w/m/d) | Engineering | Global / Multi-Region | 2026-11-27 | [Apply](https://www.arbeitnow.com/jobs/companies/bbht-beratungsgesellschaft-mbh-co-kg/remote-senior-java-entwicklerin-java-developer-backend-munster-324776) |
| BBHT Beratungsgesellschaft mbH & Co. KG | Senior IT Business Analyst (w/m/d) | Engineering | Global / Multi-Region | 2026-11-27 | [Apply](https://www.arbeitnow.com/jobs/companies/bbht-beratungsgesellschaft-mbh-co-kg/remote-senior-it-business-analyst-munster-71228) |
| BBHT Beratungsgesellschaft mbH & Co. KG | Senior Business Consultant / IT Business Analyst - Banking & Insurance (w/m/d) | Engineering | Global / Multi-Region | 2026-11-27 | [Apply](https://www.arbeitnow.com/jobs/companies/bbht-beratungsgesellschaft-mbh-co-kg/remote-senior-business-consultant-it-business-analyst-banking-insurance-munster-355936) |
| Quantum | Senior CRM Manager | Data Infrastructure | Global / Multi-Region | 2026-11-26 | [Apply](https://jobs.ashbyhq.com/quantum/c93c2bae-264e-4725-ba1c-f9c7a67c8dca) |
| Quantum | Affiliate Account Associate | Data Infrastructure | Global / Multi-Region | 2026-11-26 | [Apply](https://jobs.ashbyhq.com/quantum/e86b527f-15ee-4052-b20a-d3bfa1253507) |
| GitLab | Applied AI Engineer, Enterprise AI | AI & Data | India / APAC | 2026-11-26 | [Apply](https://job-boards.greenhouse.io/gitlab/jobs/8940982002) |
| GitLab | Enterprise Applications Engineer, Zendesk | Engineering | Americas | 2026-11-26 | [Apply](https://job-boards.greenhouse.io/gitlab/jobs/8961167002) |
| GitLab | Senior Data Scientist, Enterprise Analytics | AI & Data | Americas | 2026-11-26 | [Apply](https://job-boards.greenhouse.io/gitlab/jobs/8922013002) |

*Showing 25 of 922 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
python filter.py --keyword "Python" --limit 15

# 3. View stats
python stats.py

# 4. Open the interactive portal locally
python -m http.server 8000
```

---

## 🏢 Featured Remote-First & Remote-Friendly Companies

All **52 companies** are browsable and searchable in [`companies.csv`](companies.csv) and the **52 Companies Directory** tab on the web portal, with live opening counts automatically updated for companies with public Greenhouse/Ashby boards.

---

## 🤝 Contributing

Want to add another remote-first company or public ATS feed? See [CONTRIBUTING.md](CONTRIBUTING.md) or submit via [GitHub Issues](https://github.com/hemant2ai/Remote-Jobs-2026/issues/new/choose).

⭐ **If this helps your remote job search, please star and share it!**
