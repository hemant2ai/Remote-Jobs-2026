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
- **Last Synced:** 2026-12-04 (UTC)
- **Live Remote Openings:** 2415 active remote jobs (498 with salary disclosed • 528 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (54 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`1038`), Mid-Level (`916`), Staff / Principal (`413`), Entry / Junior (`44`), Intern (`4`)
- **Top Categories:** Engineering (`709`), Sales & Marketing (`467`), AI & Data (`258`), Cloud & DevOps (`172`), Operations & People (`133`)
- **Feed Sources:** Live: Greenhouse (`1553`), Live: Ashby (`587`), Live: RemoteOK (`92`), Live: Jobicy (`50`), Live: Lever (`43`), Live: WorkingNomads (`35`), Live: Arbeitnow (`20`), Live: Himalayas (`20`), Live: Remotive (`15`)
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
| Vio | Quality Platform Lead | Senior | — | Worldwide / Anywhere | 2026-12-04 | [Apply](https://www.arbeitnow.nl/jobs/companies/vio/remote-quality-platform-lead-439167) |
| Vio | Workforce Planning Expert | Mid-Level | — | Worldwide / Anywhere | 2026-12-04 | [Apply](https://www.arbeitnow.nl/jobs/companies/vio/remote-workforce-planning-expert-288669) |
| Vanta | Product Marketing Manager, Technical | Senior | $201k–$237k | Multi-Region Remote | 2026-12-04 | [Apply](https://jobs.ashbyhq.com/vanta/034d22e8-523e-4bc8-b6b4-13df39e2ea54) |
| Upstart | Senior Financial Analyst, FP&A | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://careers.upstart.com/jobs?gh_jid=8255481) |
| Upgrade | Director, Credit Risk, HELOC | Staff / Principal | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/167450-director-credit-risk-heloc) |
| Ultralytics | R&D Engineer | Mid-Level | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/167460-r-d-engineer) |
| Turing | AI Quality Analyst - Portuguese (Portugal) | Mid-Level | $15/hr | Multi-Region Remote | 2026-12-04 | [Apply](https://himalayas.app/companies/turing/jobs/ai-quality-analyst-portuguese-portugal?utm_source=api) |
| Turing | Go (Golang) Developer – AI Training & Code Evaluation | Mid-Level | — | Americas / Canada | 2026-12-04 | [Apply](https://himalayas.app/companies/turing/jobs/go-golang-developer-ai-training-code-evaluation?utm_source=api) |
| Thrill Labs | Engineering Manager | Senior | — | EMEA / Europe Only | 2026-12-04 | [Apply](https://jobicy.com/jobs/167471-engineering-manager-20) |
| Thrill Labs | Senior Back End Engineer | Senior | — | EMEA / Europe Only | 2026-12-04 | [Apply](https://jobicy.com/jobs/167467-senior-back-end-engineer-3) |
| Thrill Labs | Senior Back End Engineer - Sportsbook | Senior | — | EMEA / Europe Only | 2026-12-04 | [Apply](https://jobicy.com/jobs/167463-senior-back-end-engineer-sportsbook) |
| Thrill Labs | Senior Front End Engineer | Senior | — | EMEA / Europe Only | 2026-12-04 | [Apply](https://jobicy.com/jobs/167457-senior-front-end-engineer) |
| Tether Operations Limited | Technical Product Manager, P2P Core (100% Remote) | Senior | — | APAC / India Only | 2026-12-04 | [Apply](https://himalayas.app/companies/tether-operations-limited/jobs/technical-product-manager-p2p-core-100-remote-6163484142?utm_source=api) |
| teccle group GmbH | Senior People Operations Manager (all genders) – befristet auf 2 Jahre | Senior | — | Multi-Region Remote | 2026-12-04 | [Apply](https://www.arbeitnow.com/jobs/companies/teccle-group-gmbh/remote-senior-people-operations-manager-all-genders-befristet-auf-2-jahre-berlin-418702) |
| Teamshares | VP of Operations | Staff / Principal | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/167447-vp-of-operations-2) |
| Teamshares | Financial Controller - Industrial Services Industry | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://jobicy.com/jobs/167441-financial-controller-industrial-services-industry) |
| Tailscale | Director of People Operations, Systems & Governance | Staff / Principal | — | Americas / Canada | 2026-12-04 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4760473005) |
| Tailscale | Global Benefits Specialist | Mid-Level | — | Americas / Canada | 2026-12-04 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4761034005) |
| Tailscale | People Services Partner, Operations & Compliance | Mid-Level | — | Americas / Canada | 2026-12-04 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4761031005) |
| Tailscale | People Services Partner, Operations & Enablement | Mid-Level | — | Americas / Canada | 2026-12-04 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4758793005) |
| Tailscale | Senior Compensation Analyst | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4761033005) |
| Syneos Health India Private Limited | Sponsor Dedicated Senior Medical Writer- Canada Remote Based | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://himalayas.app/companies/syneos-health-india-private-limited/jobs/sponsor-dedicated-senior-medical-writer-canada-remote-based?utm_source=api) |
| Supabase | Software Engineer, Observability - Logging (Japan, Singapore) | Mid-Level | — | APAC / India Only | 2026-12-04 | [Apply](https://jobs.ashbyhq.com/supabase/58bdebab-b544-41df-8c25-de6c7ba60723) |
| Stripe | People Process Optimization Specialist | Mid-Level | — | Multi-Region Remote | 2026-12-04 | [Apply](https://stripe.com/jobs/search?gh_jid=8386608) |
| Stripe | Product Lead, Authorization Boost | Senior | — | Americas / Canada | 2026-12-04 | [Apply](https://stripe.com/jobs/search?gh_jid=8447249) |

*Showing 25 of 2415 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
