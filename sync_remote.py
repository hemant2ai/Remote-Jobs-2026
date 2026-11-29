"""Fetch live remote jobs from public company ATS feeds and remote job boards."""

from __future__ import annotations

import html
import json
import re
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DEFAULT_TIMEOUT_SEC = 10
USER_AGENT = "Remote-Jobs-2026-Bot/1.0 (+https://github.com/hemant2ai/Remote-Jobs-2026)"

REMOTE_KEYWORDS = (
    "remote",
    "home based",
    "home-based",
    "distributed",
    "anywhere",
    "work from home",
    "wfh",
)

CURRENCY_SYMBOLS = {
    "USD": "$",
    "EUR": "€",
    "GBP": "£",
    "CAD": "CA$",
    "AUD": "A$",
    "INR": "₹",
}


def _fetch_json(url: str, timeout: int = DEFAULT_TIMEOUT_SEC) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def infer_role_category(title: str, fallback: str = "Engineering") -> str:
    t = title.lower()
    if any(k in t for k in ("ai", "machine learning", "ml ", "data scientist", "data engineer", "analytics", "llm", "research")):
        return "AI & Data"
    if any(k in t for k in ("security", "appsec", "infosec", "threat", "soc ")):
        return "Security"
    if any(k in t for k in ("devops", "sre", "site reliability", "cloud", "infrastructure", "platform", "kubernetes")):
        return "Cloud & DevOps"
    if any(k in t for k in ("product manager", "product owner", "designer", "ux", "ui ", "design")):
        return "Product & Design"
    if any(k in t for k in ("engineer", "developer", "backend", "frontend", "full stack", "fullstack", "software", "qa", "architect", "mobile")):
        return "Engineering"
    if any(k in t for k in ("sales", "account executive", "marketing", "growth", "customer success", "solutions")):
        return "Sales & Marketing"
    if any(k in t for k in ("people", "recruit", "talent", "finance", "legal", "operations", "support")):
        return "Operations & People"
    return fallback


def infer_seniority(title: str, explicit: Any = None) -> str:
    """Classify role seniority from title or explicit API metadata."""
    t = title.lower()
    if re.search(r"\b(intern|internship|internships|co-op)\b", t):
        return "Intern"
    if re.search(r"\b(junior|jr\.?|entry[- ]level|associate|new grad|graduate|trainee|apprentice)\b", t):
        return "Entry / Junior"
    if re.search(r"\b(staff|principal|distinguished|fellow|director|vp|vice president|head of|chief|cto|cfo|ciso)\b", t):
        return "Staff / Principal"
    if re.search(r"\b(senior|sr\.?|lead|manager|mgr|iii|iv)\b", t):
        return "Senior"

    if isinstance(explicit, list) and explicit:
        joined = " ".join(str(x).lower() for x in explicit)
    else:
        joined = str(explicit or "").lower()

    if "intern" in joined:
        return "Intern"
    if "entry" in joined or "junior" in joined:
        return "Entry / Junior"
    if "executive" in joined or "director" in joined:
        return "Staff / Principal"
    if "senior" in joined:
        return "Senior"
    return "Mid-Level"


def _to_number(value: Any) -> float | None:
    if value is None or isinstance(value, bool):
        return None
    try:
        num = float(value)
        return num if num > 0 else None
    except (TypeError, ValueError):
        return None


def _fmt_amount(num: float, symbol: str) -> str:
    if num >= 1000:
        val = num / 1000.0
        txt = f"{int(val)}" if val.is_integer() else f"{val:.1f}".rstrip("0").rstrip(".")
        return f"{symbol}{txt}k"
    return f"{symbol}{int(num)}"


def format_salary(min_val: Any = None, max_val: Any = None, currency: str = "USD", period: str = "") -> str:
    """Format numeric salary bounds into a compact badge string (e.g. ``$85k–$100k``)."""
    lo = _to_number(min_val)
    hi = _to_number(max_val)
    if lo is None and hi is None:
        return ""
    cur = (currency or "USD").strip().upper()
    symbol = CURRENCY_SYMBOLS.get(cur, f"{cur} ")
    suffix = "/hr" if "hour" in str(period or "").lower() else ""

    if lo is not None and hi is not None:
        if lo > hi:
            lo, hi = hi, lo
        if int(lo) == int(hi):
            return f"{_fmt_amount(lo, symbol)}{suffix}"
        return f"{_fmt_amount(lo, symbol)}–{_fmt_amount(hi, symbol)}{suffix}"
    bound = lo if lo is not None else hi
    assert bound is not None
    prefix = "" if lo is None else "From "
    return f"{prefix}{_fmt_amount(bound, symbol)}{suffix}"


def infer_region(location: str) -> str:
    loc = location.strip()
    lower = loc.lower()
    if not loc or lower in {"remote", "distributed", "anywhere", "global", "worldwide"}:
        return "Global / Anywhere"
    if "india" in lower or "bangalore" in lower or "bengaluru" in lower:
        return "India / APAC"
    if "apac" in lower or "asia" in lower or "singapore" in lower or "australia" in lower or "japan" in lower:
        return "APAC"
    if any(k in lower for k in ("united states", "usa", "us ", ", us", "us only", "americas", "canada", "north america")) or re.search(r",\s*(ca|ny|tx|wa|ma|il|pa|co|ga|va|nc)\b", lower):
        return "Americas"
    if any(k in lower for k in ("emea", "europe", "eu,", "uk", "united kingdom", "germany", "ireland", "france", "spain", "netherlands", "poland")):
        return "EMEA / Europe"
    if "latam" in lower or "brazil" in lower or "mexico" in lower or "argentina" in lower:
        return "LATAM"
    return "Global / Multi-Region"


def is_remote_match(location: str, title: str = "", workplace_type: str = "", is_remote: bool = False, remote_first: bool = False) -> bool:
    wp = workplace_type.strip().lower()
    combined = f"{location} {title}".lower()
    if wp == "remote":
        return True
    if wp in {"hybrid", "onsite", "on-site"}:
        return "remote" in combined
    if is_remote:
        return True
    if any(tok in combined for tok in REMOTE_KEYWORDS):
        return True
    if remote_first and "office based" not in combined and "in-office" not in combined:
        return True
    return False


def _parse_date(value: str | int | float | None) -> str:
    if isinstance(value, (int, float)):
        ts = float(value)
        if ts > 1e11:
            ts /= 1000.0
        return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d")
    if isinstance(value, str) and value.strip():
        m = re.match(r"(\d{4}-\d{2}-\d{2})", value.strip())
        if m:
            return m.group(1)
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def _clean_text(value: Any) -> str:
    return html.unescape(str(value or "")).strip()


def _strip_html(raw: str) -> str:
    if not raw:
        return ""
    return html.unescape(re.sub(r"<[^>]+>", " ", raw))


_SALARY_RANGE_RE = re.compile(
    r"(?P<sym>[$€£])\s*(?P<lo>\d{2,3}(?:,\d{3})+|\d{2,3}\s*[kK])\s*(?:-|–|—|to)\s*(?P<sym2>[$€£])?\s*(?P<hi>\d{2,3}(?:,\d{3})+|\d{2,3}\s*[kK])",
)


def _parse_sal_num(tok: str) -> float | None:
    s = tok.replace(",", "").strip().lower()
    mult = 1000.0 if s.endswith("k") else 1.0
    s = s.rstrip("k").strip()
    try:
        val = float(s) * mult
        return val if 30_000 <= val <= 900_000 else None
    except ValueError:
        return None


def extract_salary_from_text(text: str) -> str:
    """Extract realistic annual salary range from job description pay-transparency blocks."""
    plain = _strip_html(text)
    if not plain:
        return ""
    sym_to_cur = {"$": "USD", "€": "EUR", "£": "GBP"}
    for m in _SALARY_RANGE_RE.finditer(plain):
        lo = _parse_sal_num(m.group("lo"))
        hi = _parse_sal_num(m.group("hi"))
        if lo is None or hi is None:
            continue
        ctx = plain[max(0, m.start() - 35): min(len(plain), m.end() + 35)].lower()
        if any(bad in ctx for bad in ("stipend", "home office", "budget", "learning", "wellness", "funding", "valuation", "revenue")):
            continue
        cur = sym_to_cur.get(m.group("sym"), "USD")
        return format_salary(lo, hi, cur)
    return ""


def _extract_ashby_compensation(comp: Any, desc: str) -> str:
    if isinstance(comp, dict):
        for item in comp.get("summaryComponents") or []:
            if not isinstance(item, dict):
                continue
            if str(item.get("compensationType") or "").lower() == "salary":
                sal = format_salary(
                    item.get("minValue"),
                    item.get("maxValue"),
                    str(item.get("currencyCode") or "USD"),
                    str(item.get("interval") or ""),
                )
                if sal:
                    return sal
        for key in ("scrapeableCompensationSalarySummary", "compensationTierSummary"):
            sal = extract_salary_from_text(str(comp.get(key) or ""))
            if sal:
                return sal
    return extract_salary_from_text(desc)


def infer_geo_eligibility(location: str, region: str, description: str = "", *, remote_first: bool = False) -> str:
    """Classify true global anywhere eligibility vs country-locked remote listings."""
    loc_low = (location or "").strip().lower()
    desc_low = _strip_html(description).lower()
    if any(
        k in loc_low
        for k in ("us only", "united states only", "usa only")
    ) or any(
        k in desc_low
        for k in (
            "authorized to work in the united states",
            "u.s. work authorization",
            "us work authorization",
            "located in the united states",
            "reside in the united states",
            "eligible to work in the u.s",
        )
    ):
        return "US Work Auth Only"
    if region == "Global / Anywhere" and not any(k in desc_low for k in ("must reside in", "only hiring in")):
        return "Worldwide / Anywhere"
    if region == "EMEA / Europe":
        return "EMEA / Europe Only"
    if region in ("APAC", "India / APAC"):
        return "APAC / India Only"
    if region == "LATAM":
        return "LATAM Only"
    if region == "Americas":
        return "Americas / Canada"
    if remote_first and region == "Global / Multi-Region":
        return "Worldwide / Anywhere"
    return "Multi-Region Remote"


def _build_row(
    *,
    company: str,
    title: str,
    location: str,
    posted: str,
    link: str,
    source: str,
    category_fallback: str = "Engineering",
    explicit_seniority: Any = None,
    salary: str = "",
    description: str = "",
    remote_first: bool = False,
) -> dict[str, str]:
    region = infer_region(location)
    return {
        "Company": company,
        "Role/Title": title,
        "Category": infer_role_category(title, fallback=category_fallback),
        "Seniority": infer_seniority(title, explicit=explicit_seniority),
        "Salary": salary,
        "Location": location,
        "Region": region,
        "Geo Eligibility": infer_geo_eligibility(location, region, description, remote_first=remote_first),
        "Work Type": "Remote",
        "Posted Date": posted,
        "Application Link": link,
        "Source": source,
    }


def fetch_greenhouse_remote(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    remote_first = bool(board.get("remote_first", False))
    url = f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true"
    data = fetch_fn(url)
    jobs = data.get("jobs", []) if isinstance(data, dict) else []

    results: list[dict[str, str]] = []
    for job in jobs:
        title = _clean_text(job.get("title"))
        apply_url = str(job.get("absolute_url") or "").strip()
        if not title or not apply_url.startswith(("http://", "https://")):
            continue
        loc_obj = job.get("location") or {}
        location = (_clean_text(loc_obj.get("name")) if isinstance(loc_obj, dict) else "") or "Remote"
        if not is_remote_match(location, title=title, remote_first=remote_first):
            continue
        desc = str(job.get("content") or "")
        salary = extract_salary_from_text(desc)
        results.append(
            _build_row(
                company=org,
                title=title,
                location=location,
                posted=_parse_date(job.get("updated_at") or job.get("first_published")),
                link=apply_url,
                source="Live: Greenhouse",
                category_fallback=board.get("category", "Engineering"),
                salary=salary,
                description=desc,
                remote_first=remote_first,
            )
        )
    return results


def fetch_lever_remote(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    remote_first = bool(board.get("remote_first", False))
    url = f"https://api.lever.co/v0/postings/{slug}?mode=json"
    data = fetch_fn(url)
    jobs = data if isinstance(data, list) else []

    results: list[dict[str, str]] = []
    for job in jobs:
        if not isinstance(job, dict):
            continue
        title = _clean_text(job.get("text"))
        apply_url = str(job.get("hostedUrl") or job.get("applyUrl") or "").strip()
        if not title or not apply_url.startswith(("http://", "https://")):
            continue
        categories = job.get("categories") or {}
        location = (_clean_text(categories.get("location")) if isinstance(categories, dict) else "") or "Remote"
        workplace_type = str(job.get("workplaceType") or "")
        if not is_remote_match(location, title=title, workplace_type=workplace_type, remote_first=remote_first):
            continue
        desc = str(job.get("descriptionPlain") or job.get("description") or "")
        salary_range = job.get("salaryRange") or {}
        salary = ""
        if isinstance(salary_range, dict):
            salary = format_salary(
                salary_range.get("min"),
                salary_range.get("max"),
                str(salary_range.get("currency") or "USD"),
                str(salary_range.get("interval") or ""),
            )
        if not salary:
            salary = extract_salary_from_text(desc)
        results.append(
            _build_row(
                company=org,
                title=title,
                location=location,
                posted=_parse_date(job.get("createdAt")),
                link=apply_url,
                source="Live: Lever",
                category_fallback=board.get("category", "Engineering"),
                salary=salary,
                description=desc,
                remote_first=remote_first,
            )
        )
    return results


def fetch_ashby_remote(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    remote_first = bool(board.get("remote_first", False))
    url = f"https://api.ashbyhq.com/posting-api/job-board/{slug}?includeCompensation=true"
    data = fetch_fn(url)
    jobs = data.get("jobs", []) if isinstance(data, dict) else []

    results: list[dict[str, str]] = []
    for job in jobs:
        if not isinstance(job, dict) or job.get("isListed") is False:
            continue
        title = _clean_text(job.get("title"))
        apply_url = str(job.get("jobUrl") or job.get("applyUrl") or "").strip()
        if not title or not apply_url.startswith(("http://", "https://")):
            continue
        location = _clean_text(job.get("location")) or "Remote"
        workplace_type = str(job.get("workplaceType") or "")
        is_remote = bool(job.get("isRemote", False))
        if not is_remote_match(location, title=title, workplace_type=workplace_type, is_remote=is_remote, remote_first=remote_first):
            continue
        desc = str(job.get("descriptionPlain") or job.get("descriptionHtml") or "")
        salary = _extract_ashby_compensation(job.get("compensation"), desc)
        results.append(
            _build_row(
                company=org,
                title=title,
                location=location,
                posted=_parse_date(job.get("publishedAt")),
                link=apply_url,
                source="Live: Ashby",
                category_fallback=board.get("category", "Engineering"),
                salary=salary,
                description=desc,
                remote_first=remote_first,
            )
        )
    return results


def fetch_remotive_remote(config: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    if not config.get("enabled", True):
        return []
    url = str(config.get("url") or "https://remotive.com/api/remote-jobs")
    max_items = int(config.get("max_items", 100))
    data = fetch_fn(url)
    jobs = data.get("jobs", []) if isinstance(data, dict) else []

    results: list[dict[str, str]] = []
    for job in jobs[:max_items]:
        title = _clean_text(job.get("title"))
        org = _clean_text(job.get("company_name"))
        apply_url = str(job.get("url") or "").strip()
        if not title or not org or not apply_url.startswith(("http://", "https://")):
            continue
        location = _clean_text(job.get("candidate_required_location")) or "Anywhere"
        salary_raw = _clean_text(job.get("salary"))
        salary = salary_raw if len(salary_raw) <= 24 else ""
        results.append(
            _build_row(
                company=org,
                title=title,
                location=location,
                posted=_parse_date(job.get("publication_date")),
                link=apply_url,
                source="Live: Remotive",
                category_fallback=str(job.get("category") or "Engineering"),
                salary=salary,
            )
        )
    return results


def fetch_arbeitnow_remote(config: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    if not config.get("enabled", True):
        return []
    url = str(config.get("url") or "https://www.arbeitnow.com/api/job-board-api")
    max_items = int(config.get("max_items", 60))
    data = fetch_fn(url)
    jobs = data.get("data", []) if isinstance(data, dict) else []

    results: list[dict[str, str]] = []
    for job in jobs:
        if not job.get("remote"):
            continue
        title = _clean_text(job.get("title"))
        org = _clean_text(job.get("company_name"))
        apply_url = str(job.get("url") or "").strip()
        if not title or not org or not apply_url.startswith(("http://", "https://")):
            continue
        location = _clean_text(job.get("location")) or "Remote"
        results.append(
            _build_row(
                company=org,
                title=title,
                location=location,
                posted=_parse_date(job.get("created_at")),
                link=apply_url,
                source="Live: Arbeitnow",
            )
        )
        if len(results) >= max_items:
            break
    return results


def fetch_jobicy_remote(config: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    if not config.get("enabled", True):
        return []
    url = str(config.get("url") or "https://jobicy.com/api/v2/remote-jobs?count=50")
    max_items = int(config.get("max_items", 50))
    data = fetch_fn(url)
    jobs = data.get("jobs", []) if isinstance(data, dict) else []

    results: list[dict[str, str]] = []
    for job in jobs[:max_items]:
        title = _clean_text(job.get("jobTitle"))
        org = _clean_text(job.get("companyName"))
        apply_url = str(job.get("url") or "").strip()
        if not title or not org or not apply_url.startswith(("http://", "https://")):
            continue
        location = _clean_text(job.get("jobGeo")) or "Anywhere"
        ind = job.get("jobIndustry")
        fallback = _clean_text(ind[0]) if isinstance(ind, list) and ind else "Engineering"
        salary = format_salary(
            job.get("annualSalaryMin"),
            job.get("annualSalaryMax"),
            str(job.get("salaryCurrency") or "USD"),
        )
        results.append(
            _build_row(
                company=org,
                title=title,
                location=location,
                posted=_parse_date(job.get("pubDate")),
                link=apply_url,
                source="Live: Jobicy",
                category_fallback=fallback,
                explicit_seniority=job.get("jobLevel"),
                salary=salary,
            )
        )
    return results


def fetch_himalayas_remote(config: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    if not config.get("enabled", True):
        return []
    url = str(config.get("url") or "https://himalayas.app/jobs/api?limit=50")
    max_items = int(config.get("max_items", 50))
    data = fetch_fn(url)
    jobs = data.get("jobs", []) if isinstance(data, dict) else []

    results: list[dict[str, str]] = []
    for job in jobs[:max_items]:
        title = _clean_text(job.get("title"))
        org = _clean_text(job.get("companyName"))
        apply_url = str(job.get("applicationLink") or job.get("guid") or "").strip()
        if not title or not org or not apply_url.startswith(("http://", "https://")):
            continue
        locs = job.get("locationRestrictions") or []
        location = ", ".join(str(x) for x in locs[:3]) if isinstance(locs, list) and locs else "Worldwide"
        salary = format_salary(
            job.get("minSalary"),
            job.get("maxSalary"),
            str(job.get("currency") or "USD"),
            str(job.get("salaryPeriod") or ""),
        )
        results.append(
            _build_row(
                company=org,
                title=title,
                location=location,
                posted=_parse_date(job.get("pubDate")),
                link=apply_url,
                source="Live: Himalayas",
                explicit_seniority=job.get("seniority"),
                salary=salary,
            )
        )
    return results


def fetch_remoteok_remote(config: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    if not config.get("enabled", True):
        return []
    url = str(config.get("url") or "https://remoteok.com/api")
    max_items = int(config.get("max_items", 100))
    data = fetch_fn(url)
    jobs = [j for j in data if isinstance(j, dict) and j.get("position")] if isinstance(data, list) else []

    results: list[dict[str, str]] = []
    for job in jobs[:max_items]:
        title = _clean_text(job.get("position"))
        org = _clean_text(job.get("company"))
        apply_url = str(job.get("url") or job.get("apply_url") or "").strip()
        if not title or not org or not apply_url.startswith(("http://", "https://")):
            continue
        location = _clean_text(job.get("location")) or "Worldwide"
        salary = format_salary(job.get("salary_min"), job.get("salary_max"), "USD")
        results.append(
            _build_row(
                company=org,
                title=title,
                location=location,
                posted=_parse_date(job.get("date") or job.get("epoch")),
                link=apply_url,
                source="Live: RemoteOK",
                salary=salary,
            )
        )
    return results


def fetch_workingnomads_remote(config: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    if not config.get("enabled", True):
        return []
    url = str(config.get("url") or "https://www.workingnomads.com/api/exposed_jobs/")
    max_items = int(config.get("max_items", 50))
    data = fetch_fn(url)
    jobs = data if isinstance(data, list) else []

    results: list[dict[str, str]] = []
    for job in jobs[:max_items]:
        if not isinstance(job, dict):
            continue
        title = _clean_text(job.get("title"))
        org = _clean_text(job.get("company_name"))
        apply_url = str(job.get("url") or "").strip()
        if not title or not org or not apply_url.startswith(("http://", "https://")):
            continue
        location = _clean_text(job.get("location")) or "Anywhere"
        results.append(
            _build_row(
                company=org,
                title=title,
                location=location,
                posted=_parse_date(job.get("pub_date")),
                link=apply_url,
                source="Live: WorkingNomads",
                category_fallback=_clean_text(job.get("category_name")) or "Engineering",
            )
        )
    return results


def sync_all_remote_jobs(sources_path: Path, fetch_fn: Any = _fetch_json) -> tuple[list[dict[str, str]], list[str]]:
    """Fetch fresh live remote postings concurrently from all configured public sources."""
    config = json.loads(sources_path.read_text(encoding="utf-8"))
    candidates: list[dict[str, str]] = []
    warnings: list[str] = []

    tasks: list[tuple[str, Any, Any]] = []
    for key, label, fn in (
        ("greenhouse_boards", "Greenhouse", fetch_greenhouse_remote),
        ("lever_boards", "Lever", fetch_lever_remote),
        ("ashby_boards", "Ashby", fetch_ashby_remote),
    ):
        for board in config.get(key, []):
            tasks.append((f"{label} ({board.get('slug')})", fn, board))

    for key, label, fn in (
        ("remotive", "Remotive", fetch_remotive_remote),
        ("arbeitnow", "Arbeitnow", fetch_arbeitnow_remote),
        ("jobicy", "Jobicy", fetch_jobicy_remote),
        ("himalayas", "Himalayas", fetch_himalayas_remote),
        ("remoteok", "RemoteOK", fetch_remoteok_remote),
        ("workingnomads", "WorkingNomads", fetch_workingnomads_remote),
    ):
        if key in config:
            tasks.append((label, fn, config[key]))

    with ThreadPoolExecutor(max_workers=10) as pool:
        futs = {pool.submit(fn, arg, fetch_fn=fetch_fn): tag for tag, fn, arg in tasks}
        for fut in as_completed(futs):
            tag = futs[fut]
            try:
                candidates.extend(fut.result())
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError, OSError) as exc:
                warnings.append(f"{tag}: {exc}")

    seen_links: set[str] = set()
    seen_pairs: set[tuple[str, str]] = set()
    deduped: list[dict[str, str]] = []
    for row in candidates:
        link = row["Application Link"].strip().rstrip("/").lower()
        pair = (row["Company"].strip().lower(), row["Role/Title"].strip().lower())
        if (link and link in seen_links) or pair in seen_pairs:
            continue
        if link:
            seen_links.add(link)
        seen_pairs.add(pair)
        deduped.append(row)

    deduped.sort(key=lambda r: (r["Posted Date"], r["Company"].lower()), reverse=True)
    return deduped, warnings
