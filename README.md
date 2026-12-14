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
- **Live Remote Openings:** 2314 active remote jobs (474 with salary disclosed • 523 Worldwide / Anywhere)
- **Curated Remote Companies:** 93 companies (50 with live ATS feeds active)
- **Seniority Breakdown:** Senior (`980`), Mid-Level (`897`), Staff / Principal (`387`), Entry / Junior (`48`), Intern (`2`)
- **Top Categories:** Engineering (`705`), Sales & Marketing (`438`), AI & Data (`232`), Cloud & DevOps (`172`), Product & Design (`122`)
- **Feed Sources:** Live: Greenhouse (`1516`), Live: Ashby (`552`), Live: RemoteOK (`93`), Live: Jobicy (`47`), Live: WorkingNomads (`36`), Live: Arbeitnow (`20`), Live: Himalayas (`20`), Live: Lever (`18`), Live: Remotive (`12`)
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
| Zscaler | Senior Project Manager - Zscaler Academy | Senior | — | Multi-Region Remote | 2026-12-14 | [Apply](https://jobicy.com/jobs/169046-senior-project-manager-zscaler-academy) |
| xorlab AG | Email Security Analyst (L1 / Tier-1 Triage) | Mid-Level | — | Multi-Region Remote | 2026-12-14 | [Apply](https://www.arbeitnow.com/jobs/companies/xorlab-ag/email-security-analyst-l1-tier-1-triage-berlin-300885) |
| Workmotion | Engineering Manager, Enterprise Delivery | Senior | — | EMEA / Europe Only | 2026-12-14 | [Apply](https://www.arbeitnow.com/jobs/companies/workmotion/remote-engineering-manager-enterprise-delivery-germany-48833) |
| Wikimedia Foundation | Product Marketing Designer (Contract) | Mid-Level | — | Worldwide / Anywhere | 2026-12-14 | [Apply](https://job-boards.greenhouse.io/wikimedia/jobs/8472765) |
| virtual7 GmbH | Kubernetes Administrator/Private Cloud Engineer (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-14 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-kubernetes-administrator-private-cloud-engineer-karlsruhe-151416) |
| virtual7 GmbH | Senior GCA Infrastructure Engineer (m/w/d) | Senior | — | Multi-Region Remote | 2026-12-14 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-senior-gca-infrastructure-engineer-bonn-476142) |
| virtual7 GmbH | Cloud DevSecOps Engineer – Software Supply Chain Security (m/w/d) | Mid-Level | — | Multi-Region Remote | 2026-12-14 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-cloud-devsecops-engineer-software-supply-chain-security-bonn-498176) |
| virtual7 GmbH | Senior Service Mesh Engineer – Linkerd & Multicluster (m/w/d) | Senior | — | Multi-Region Remote | 2026-12-14 | [Apply](https://www.arbeitnow.com/jobs/companies/virtual7-gmbh/remote-senior-service-mesh-engineer-linkerd-multicluster-bonn-178299) |
| veeamsoftware | Senior Sales Engineer | Senior | — | Worldwide / Anywhere | 2026-12-14 | [Apply](https://www.arbeitnow.com/jobs/companies/veeamsoftware/remote-senior-sales-engineer-277198) |
| veeamsoftware | Senior Pre-Sales Engineer | Senior | — | Worldwide / Anywhere | 2026-12-14 | [Apply](https://www.arbeitnow.com/jobs/companies/veeamsoftware/remote-senior-pre-sales-engineer-426704) |
| Veeam Software | Cloud Alliance Manager (Remote: US East Coast) | Senior | — | Americas / Canada | 2026-12-14 | [Apply](https://jobicy.com/jobs/169066-cloud-alliance-manager-remote-us-east-coast) |
| Veeam Software | Alliances Sales Director - GSI | Staff / Principal | — | Americas / Canada | 2026-12-14 | [Apply](https://jobicy.com/jobs/169062-alliances-sales-director-gsi) |
| Underdog Sports | Treasury Manager | Senior | $128k–$160k | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/underdog-sports/jobs/treasury-manager?utm_source=api) |
| The Emmes Company, LLC | Principal Clinical Data Manager | Staff / Principal | — | Americas / Canada | 2026-12-14 | [Apply](https://himalayas.app/companies/emmes/jobs/principal-clinical-data-manager?utm_source=api) |
| Tether Operations Limited | Head of AI Expansion | Staff / Principal | — | Multi-Region Remote | 2026-12-14 | [Apply](https://www.arbeitnow.co.uk/jobs/companies/tether-operations-limited/remote-head-of-ai-expansion-london-82442) |
| Tailscale | PMM - Events & Integrated Campaigns | Mid-Level | — | Americas / Canada | 2026-12-14 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4764527005) |
| Tailscale | Security Operations Engineer | Mid-Level | — | Americas / Canada | 2026-12-14 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4764384005) |
| Tailscale | Senior Customer Account Executive | Senior | — | Worldwide / Anywhere | 2026-12-14 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4724120005) |
| Tailscale | Senior New Business Account Executive | Senior | — | Americas / Canada | 2026-12-14 | [Apply](https://job-boards.greenhouse.io/tailscale/jobs/4722225005) |
| SwissPeak Partners GmbH | Software Test Engineer | Mid-Level | — | Multi-Region Remote | 2026-12-14 | [Apply](https://www.arbeitnow.ch/jobs/companies/swisspeak-partners-gmbh/remote-software-test-engineer-bern-347797) |
| Supabase | SecOps Engineer (New Zealand/Australia/Japan) | Mid-Level | — | APAC / India Only | 2026-12-14 | [Apply](https://jobs.ashbyhq.com/supabase/92ed13d7-60f9-47e4-b952-bceae9f74230) |
| Stripe | OpenRouter Developer Product Marketing Manager | Senior | — | Multi-Region Remote | 2026-12-14 | [Apply](https://stripe.com/jobs/search?gh_jid=8445145) |
| Stripe | OpenRouter Enterprise Product Marketing Manager | Senior | — | Americas / Canada | 2026-12-14 | [Apply](https://stripe.com/jobs/search?gh_jid=8445166) |
| Stripe | Program Manager, Security Business Enablement | Senior | — | Americas / Canada | 2026-12-14 | [Apply](https://stripe.com/jobs/search?gh_jid=8400818) |
| Stripe | Technical Program Manager, Connect | Senior | — | Multi-Region Remote | 2026-12-14 | [Apply](https://stripe.com/jobs/search?gh_jid=8042055) |

*Showing 25 of 2314 live remote jobs. Browse & filter all listings in the [Interactive Web Portal](https://hemant2ai.github.io/Remote-Jobs-2026/) or [`Remote_Jobs.csv`](Remote_Jobs.csv).*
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
