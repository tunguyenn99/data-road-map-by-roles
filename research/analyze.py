# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas>=2", "python-calamine>=0.3"]
# ///
"""Làm sạch và tổng hợp tin tuyển dụng Data/AI.

Đọc xomjob-job-listings-2026-public.xlsx (đã che email và số điện thoại) và ghi số tổng hợp vào data/.
Chạy: uv run research/analyze.py
"""
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
RAW = HERE / "xomjob-job-listings-2026-public.xlsx"
OUT = HERE / "data"
USD = 26_000  # VND/USD
MIN_CELL = 15  # dưới mức này chỉ xem là gợi ý


def plain(s):
    """HTML -> chữ thường một dòng."""
    s = html.unescape(html.unescape(str(s)))
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def fold(s):
    """Chữ thường, bỏ dấu tiếng Việt."""
    s = unicodedata.normalize("NFD", str(s).lower()).replace("đ", "d")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------- địa điểm
VN_PLACE = re.compile(
    r"viet ?nam|ho chi minh|ha noi|hanoi|da nang|binh duong|dong nai|can tho|bac ninh|nha trang|hai phong"
    r"|vung tau|khanh hoa|long an|phuong pho hue|phuong chi minh|thu duc|hung yen|quang ninh|vinh long|tay ninh|lam dong")


# tin đăng ở Việt Nam nhưng nơi làm việc là nước ngoài
ABROAD = re.compile(r"bangkok|relocation|relocate|malaysia|based in (singapore|thailand|japan|taiwan)|(work|onsite) (in|at) (singapore|japan|taiwan)")


def city(loc):
    if "ho chi minh" in loc or "thu duc" in loc or "phuong chi minh" in loc:
        return "HCM"
    if re.search(r"ha noi|hanoi", loc):
        return "HN"
    if "da nang" in loc:
        return "DN"
    return "other"


# ---------------------------------------------------------------- nhóm nghề, theo tiêu đề; luật đầu tiên khớp sẽ thắng
ROLES = [
    ("other", r"annotat|label(l)?ing|labeler|gan nhan|nhap lieu|data entry|database admin|\bdba\b|database (developer|engineer)"
              r"|quan tri co so du lieu|market research|nghien cuu thi truong|lecturer|giang vien|governance|data quality"
              r"|quan tri du lieu|chat luong du lieu|language|trainer|sales|ai-driven business intelligence|tester|\bqa\b|\bqc\b|recruit|marketing (executive|specialist)"),
    ("AE", r"analytics engineer"),
    ("BIE", r"(\bbi\b|business intelligence|power ?bi)( & data visualization)? engineer"),
    ("DE", r"data ?(\w+ ){0,2}engineer|data enginner|ky su du lieu|\betl\b|data ?ops|data platform|data warehouse|big data"
           r"|data architect|kien truc du lieu|data pipeline|data infrastructure|data integration"),
    ("BI", r"^(?!.*data analy).*\bbi\b(?! ?& ?planning)|(?<!artificial )business intelligence(?! ?& ?planning)|power ?bi (developer|analyst|specialist)"
           r"|powerbi developer|tableau developer|data visuali"),
    ("DS", r"data scien|khoa hoc du lieu"),
    ("DA", r"data ?(\w+ ){0,1}analy|phan tich du lieu|analytics (specialist|analyst|executive|manager|lead)"
           r"|(hr|finance|financial|product|marketing|growth|risk|operations?) (data )?analyst.*(sql|power ?bi|tableau|python)"),
    ("MLE", r"machine learning|\bml\b|ml ?ops|deep learning"),
    ("AI", r"\bai\b|artificial intelligence|\bllms?\b|gen ?ai|computer vision|\bnlp\b|agentic|tri tue nhan tao|voice ?ai"),
    ("BA", r"business analy|phan tich nghiep vu|\bba\b|business system"),
]
ROLES = [(k, re.compile(p)) for k, p in ROLES]
ORDER = ["AI", "DE", "BA", "DA", "DS", "MLE", "BI", "AE", "BIE", "other"]


def role(title):
    for k, p in ROLES:
        if p.search(title):
            return k
    return "other"


# ---------------------------------------------------------------- cấp bậc
LV = ["intern", "junior", "mid", "senior", "lead"]


def title_level(t):
    """Tiêu đề ghi nhiều cấp (Junior/Middle) thì lấy cấp thấp nhất, vì đó là người còn được nhận."""
    if re.search(r"\bintern(ship)?\b|thuc tap", t):
        return "intern"
    if re.search(r"\bfreshers?\b|\bjunior\b|\bjr\b|\bgraduate\b|entry[- ]level|moi tot nghiep", t):
        return "junior"
    if re.search(r"\bmid(dle)?\b|\bmedior\b|intermediate", t):
        return "mid"
    lead = re.search(r"\b(team)?lead(er)?\b|\bmanager\b|\bhead\b|\bdirector\b|\bprincipal\b|\bchief\b|truong (phong|nhom|bo phan)"
                     r"|giam doc|\bsupervisor\b", t)
    senior = re.search(r"\bsenior\b|\bsr\b|\bstaff\b|\bexpert\b|chuyen gia|cao cap", t)
    if lead and not re.search(r"senior ?/ ?", t):
        return "lead"
    return "senior" if senior else None


YEARS = re.compile(
    r"(\d{1,2})(?:[.,]\d)?\s*(?:\+|(?:-|–|—|~|to|den)\s*\d{1,2}\+?)?\s*(?:\(\w+\)\s*)?(?:\+\s*)?(?:years?|yrs?|nam)\b")
COMPANY_AGE = re.compile(r"(hon|over|more than|nearly|gan)\s*$")


def years(text):
    """Số năm tối thiểu: mốc đầu tiên đứng gần 'experience' / 'kinh nghiệm'."""
    for m in YEARS.finditer(text):
        n = int(m.group(1))
        near = text[max(0, m.start() - 45):m.end() + 70]
        before, after = text[max(0, m.start() - 45):m.start()], text[m.end():m.end() + 30]
        asked = re.search(r"experience|kinh nghiem|\bexp\b", near) or (
            re.search(r"require|qualif|must|yeu cau|looking for|look for|minimum|at least|toi thieu|seniority", before)
            and not re.search(r"^ (in operation|old|contract|tuoi)", after))
        if n > 15 or not asked:
            continue
        if n >= 10 and COMPANY_AGE.search(text[max(0, m.start() - 12):m.start()]):
            continue
        return n
    return None


def level_from_years(n):
    return None if n is None or pd.isna(n) else "junior" if n < 2 else "mid" if n < 4 else "senior"


# ---------------------------------------------------------------- lương, triệu VND/tháng
NUM = r"(\d{1,3}(?:[.,]\d{3}){1,2}|\d{1,5}(?:[.,]\d)?)"
SEP = r"\s*(?:-|–|—|~|to|den|toi)\s*"
VND = r"\s*(?:trieu|tr\b|m\b|mil\b|million|vnd|vnđ|mio|d\b)"
UP = r"(?:up ?to|upto|toi da|len den|len toi|toi|max|under|duoi)\s*:?\s*"
CONTEXT = re.compile(r"luong|salary|thu nhap|income|up ?to|upto|gross|\bnet\b|compensation|remuneration|range|offer|muc ")
BAD = re.compile(r"/ ?(hr|hour|gio|h\b|day|ngay|year|nam)|per (hour|day|year|annum)|hourly|an hour|moi nam"
                 r"|bonus|thuong|budget|insurance|bao hiem|phu cap|allowance|khach hang|users|customers|revenue|doanh thu"
                 r"|learning|training|referral|hoc phi|hoc bong|ty dong|support|ho tro|laptop|macbook|package")
RANGES = [
    (re.compile(r"(?:\$|usd)\s*" + NUM + SEP + r"(?:\$|usd)?\s*" + NUM), "usd"),
    (re.compile(NUM + r"\s*(?:\$|usd)?" + SEP + NUM + r"\s*(?:\$|usd\b)"), "usd"),
    (re.compile(NUM + r"(?:" + VND + r")?" + SEP + NUM + VND), "vnd"),
]
TOPS = [
    (re.compile(UP + r"(?:\$|usd)\s*" + NUM), "usd"),
    (re.compile(UP + NUM + r"\s*(?:\$|usd\b)"), "usd"),
    (re.compile(UP + NUM + VND), "vnd"),
]


def money(raw, cur):
    s = raw
    v = float(re.sub(r"[.,]", "", s)) if re.fullmatch(r"\d{1,3}([.,]\d{3}){1,2}", s) else float(s.replace(",", "."))
    if cur == "usd":
        v = v * USD / 1e6
    elif v >= 1e5:
        v /= 1e6
    return v


def find_salary(text, need_context):
    for pats, two in ((RANGES, True), (TOPS, False)):
        for p, cur in pats:
            for m in p.finditer(text):
                around = text[max(0, m.start() - 60):m.end() + 25]
                if need_context and (not CONTEXT.search(around) or BAD.search(around)):
                    continue
                if not need_context and re.search(r"/ ?(hr|hour|year)", around):
                    continue
                lo, hi = (money(m.group(1), cur), money(m.group(2), cur)) if two else (None, money(m.group(1), cur))
                if hi < 3 or hi > 200 or (two and (lo < 1 or lo > hi or hi / lo > 6)):
                    continue
                return lo, hi
    return None


def salary(row):
    for src, text, ctx in (("column", row.sal, False), ("title", row.t, False), ("description", row.d, True)):
        if src == "column" and text.startswith("thoa thuan"):
            continue
        r = find_salary(text, ctx)
        if r:
            return (*r, src)
    return None, None, None


# ---------------------------------------------------------------- kỹ năng
SKILLS = {
    "SQL": r"\bsql\b|t-sql|pl/sql|postgresql|mysql", "Python": r"\bpython\b", "Excel": r"\bexcel\b|google sheets?",
    "Power BI": r"power ?bi\b", "Tableau": r"\btableau\b", "Looker": r"\blooker\b|data studio", "Metabase/Superset": r"metabase|superset",
    "R": r"(?<![\w&])r(?= ?(,|/|or\b|and\b|hoac|programming|\)))(?<!h\.r)", "dbt": r"\bdbt\b", "Airflow": r"airflow",
    "Spark": r"\bspark\b|pyspark", "Kafka": r"kafka", "Databricks": r"databricks", "Snowflake": r"snowflake", "BigQuery": r"big ?query",
    "Redshift": r"redshift", "AWS": r"\baws\b|amazon web", "Azure": r"\bazure\b|microsoft fabric", "GCP": r"\bgcp\b|google cloud",
    "Git": r"\bgit\b|github|gitlab", "Docker/K8s": r"docker|kubernetes|\bk8s\b", "CI/CD": r"ci ?/ ?cd",
    "ETL/ELT": r"\betl\b|\belt\b", "Data modeling": r"data model|dimensional|star schema|mo hinh (hoa )?du lieu",
    "Data warehouse": r"data ?warehous|\bdwh\b|kho du lieu|lakehouse|data lake", "A/B testing": r"a/b test|ab test|experimentation",
    "Statistics": r"statistic|thong ke", "PyTorch/TensorFlow": r"pytorch|tensorflow",
    "GenAI/LLM": r"\bllms?\b|gen(erative)? ?ai\b|large language model|chatgpt|openai|\bclaude\b|\bgemini\b|copilot|langchain",
    "RAG": r"\brag\b|retrieval[- ]augmented", "AI agent": r"agentic|ai agents?\b|multi-agent",
    "English": r"english|tieng anh|ielts|toeic", "Stakeholder": r"stakeholder|cac ben lien quan",
}
SKILLS = {k: re.compile(p) for k, p in SKILLS.items()}

# từng công cụ có guide trong techstack/. Thư viện dlt không đếm được: "DLT" trong JD hầu hết là Delta Live Tables
TOOLS = {
    "SQL": SKILLS["SQL"].pattern, "Python": SKILLS["Python"].pattern, "Git": SKILLS["Git"].pattern, "Airbyte": r"airbyte",
    "Fivetran": r"fivetran", "Web scraping": r"scrap(e|ing)|crawl|selenium|beautiful ?soup", "GA4": r"google analytics|\bga4?\b",
    "dbt": r"\bdbt\b", "Airflow": r"airflow", "Dagster": r"dagster", "Kestra": r"kestra", "Mage": r"\bmage\b",
    "BigQuery": r"big ?query", "Redshift": r"redshift", "Snowflake": r"snowflake", "MongoDB": r"mongo", "Power BI": r"power ?bi\b",
    "Tableau": r"\btableau\b", "Metabase": r"metabase", "Superset": r"superset", "Data Studio": r"(looker|data) studio",
    "OpenMetadata": r"open ?metadata", "Data quality": r"data quality|chat luong du lieu",
    "Great Expectations/Soda": r"great expectations|\bsoda\b", "Docker": r"docker", "Terraform": r"terraform",
}
TOOLS = {k: re.compile(p) for k, p in TOOLS.items()}


# ---------------------------------------------------------------- chạy
def load():
    d = pd.read_excel(RAW, sheet_name=0, engine="calamine")
    d = d.rename(columns={"Tiêu đề": "title", "Công ty (đã gộp)": "company", "Địa điểm": "loc", "Lương": "sal", "Nguồn": "source",
                          "Kinh nghiệm": "exp", "Cấp bậc": "raw_level", "Trạng thái": "status", "Mô tả": "desc",
                          "Ngày crawl được (VN)": "crawled"})
    steps = [("raw", len(d))]
    d = d[d.status != "hidden"]
    steps.append(("not_hidden", len(d)))
    d["l"] = d["loc"].fillna("").map(fold)
    d = d[d.l.str.contains(VN_PLACE)].copy()
    steps.append(("vietnam", len(d)))
    d["t"] = d.title.map(plain).map(fold)
    d = d[[not ABROAD.search(x) for x in d.t]].copy()
    steps.append(("work_in_vietnam", len(d)))
    d["d"] = d.desc.fillna("").map(plain).map(fold)
    d["sal"] = d.sal.map(fold)
    d["city"] = d.l.map(city)
    d["co"] = d.company.fillna("?").map(fold)
    d["crawled"] = pd.to_datetime(d.crawled)
    d = d.sort_values("crawled").drop_duplicates(["t", "co", "l"], keep="last").copy()
    steps.append(("dedup", len(d)))
    return d, steps


def enrich(d):
    d["role"] = d.t.map(role)
    d["years"] = [y if y is not None else years(fold(e) + " kinh nghiem") if isinstance(e, str) else None
                  for y, e in zip(d.d.map(years), d.exp)]
    d["years"] = pd.to_numeric(d.years)
    d["level"] = [title_level(t) or level_from_years(y) for t, y in zip(d.t, d.years)]
    s = [salary(r) for r in d.itertuples()]
    d["lo"], d["hi"], d["sal_src"] = zip(*s)
    d["lo"], d["hi"] = pd.to_numeric(d.lo), pd.to_numeric(d.hi)
    low = (d.hi < 5) & (d.level != "intern")  # dưới 5 triệu cho người đi làm là số trích nhầm
    d.loc[low, ["lo", "hi", "sal_src"]] = None
    full = d.t + " " + d.d
    for k, p in SKILLS.items():
        d["s_" + k] = [bool(p.search(x)) for x in full]
    return d


def q(s, x):
    return round(float(s.quantile(x)), 1)


def salary_rows(p, key):
    """p: mỗi công ty + nhóm + cấp + mức lương chỉ tính một lần."""
    out = []
    for k, g in p.groupby(key, observed=True):
        k = k if isinstance(k, tuple) else (k,)
        both = g[g.lo.notna()]
        out.append([*k, len(g), g.co.nunique(), q(g.hi, .25), q(g.hi, .5), q(g.hi, .75), len(both),
                    q(both.lo, .5) if len(both) else None, q(both.hi, .5) if len(both) else None])
    return pd.DataFrame(out, columns=[*key, "offers", "companies", "ceil_p25", "ceil_median", "ceil_p75", "both_ends",
                                      "both_floor_median", "both_ceil_median"])


def main():
    if not RAW.exists():
        sys.exit(f"Thiếu {RAW.name}. Các số tổng hợp đã có sẵn trong data/.")
    OUT.mkdir(exist_ok=True)
    d, steps = load()
    d = enrich(d)
    data = d[d.role != "other"]
    save = lambda df, name: df.to_csv(OUT / f"{name}.csv", index=False, lineterminator="\n")

    roles = d.groupby("role").agg(jobs=("t", "size"), companies=("co", "nunique")).reindex(ORDER).reset_index()
    roles["share_pct"] = (roles.jobs / len(d) * 100).round(1)
    save(roles, "roles")

    c = pd.crosstab(d.role, d.city).reindex(ORDER)[["HCM", "HN", "DN", "other"]].reset_index()
    save(c, "cities")

    has = data[data.d.str.len() > 200]
    sk = has.groupby("role")[["s_" + k for k in SKILLS]].mean().mul(100).round(1).T
    sk.index = [i[2:] for i in sk.index]
    sk = sk[[r for r in ORDER if r != "other"]].rename_axis("skill").reset_index()
    save(sk, "skills")

    texts = has.t + " " + has.d
    rows = []
    for k, p in TOOLS.items():
        hit = texts.map(lambda x: bool(p.search(x)))
        rows.append([k, int(hit.sum()), *[round(float(hit[has.role == r].mean() * 100), 1) for r in ["DA", "BI", "BIE", "AE", "DE"]]])
    save(pd.DataFrame(rows, columns=["tool", "ads", "DA", "BI", "BIE", "AE", "DE"]), "tools")

    lv = pd.crosstab(data.role, data.level.fillna("unknown")).reindex(columns=[*LV, "unknown"], fill_value=0)
    lv = lv.reindex([r for r in ORDER if r != "other"]).reset_index()
    save(lv, "levels")

    y = pd.crosstab(data.role, data.years.clip(upper=8)).reindex([r for r in ORDER if r != "other"])
    y.columns = [str(int(i)) if i < 8 else "8+" for i in y.columns]
    save(y.reset_index(), "experience")

    trap = data[data.years.notna() & data.raw_level.notna()]
    trap = trap.assign(need=pd.cut(trap.years, [-1, 0, 1, 2, 4, 99], labels=["0", "1", "2", "3-4", "5+"]))
    save(pd.crosstab(trap.raw_level, trap.need).reindex(["Intern", "Fresher", "Junior", "Middle", "Senior"]).reset_index(), "source_label_vs_years")

    pay = data[data.hi.notna() & data.level.notna()].drop_duplicates(["co", "role", "level", "lo", "hi"]).copy()
    pay["level"] = pd.Categorical(pay.level, LV, ordered=True)
    save(salary_rows(pay, ["level"]), "salary_by_level")
    save(salary_rows(pay, ["role", "level"]), "salary_by_role_level")
    # gộp nghề gần nhau để đủ mẫu đối chiếu với các roadmap
    fam = pay.assign(family=pay.role.map({"DA": "DA+BI", "BI": "DA+BI", "DE": "DE+AE+BIE", "AE": "DE+AE+BIE", "BIE": "DE+AE+BIE",
                                          "AI": "AI+MLE", "MLE": "AI+MLE", "BA": "BA", "DS": "DS"}))
    fam = fam.drop_duplicates(["co", "family", "level", "lo", "hi"])
    save(salary_rows(fam, ["family", "level"]), "salary_by_family_level")

    co = data[data.co != "?"].groupby("co").agg(company=("company", lambda s: s.mode()[0]), jobs=("t", "size"))
    save(co.sort_values("jobs", ascending=False).head(20), "top_companies")

    m = data.groupby(data.crawled.dt.strftime("%Y-%m")).size().rename_axis("month").reset_index(name="jobs")
    save(m, "crawl_months")
    save(data.source.value_counts().rename_axis("source").reset_index(name="jobs"), "sources")

    known = data[data.level.notna()]
    summary = {
        "steps": steps, "all_jobs": len(d), "data_jobs": len(data), "companies": int(data.co.nunique()),
        "crawled_from": str(d.crawled.min().date()), "crawled_to": str(d.crawled.max().date()), "usd_vnd": USD, "min_cell": MIN_CELL,
        "with_description": len(has), "level_known": len(known), "level_from_title": int(data.t.map(title_level).notna().sum()),
        "years_known": int(data.years.notna().sum()), "years_median": float(data.years.median()),
        "level_share_pct": {k: round(float((known.level == k).mean() * 100), 1) for k in LV},
        "ads_with_salary": int(data.hi.notna().sum()), "unique_offers": len(pay), "offer_companies": int(pay.co.nunique()),
        "salary_source": {k: int(v) for k, v in data.sal_src.value_counts().items()},
        "genai_pct": round(float(has["s_GenAI/LLM"].mean() * 100), 1),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return d


if __name__ == "__main__":
    main()
