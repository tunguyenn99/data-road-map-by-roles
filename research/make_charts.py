#!/usr/bin/env python3
"""Vẽ biểu đồ SVG (vi + en) từ data/*.csv. Chỉ dùng thư viện chuẩn, không cần file gốc.

Chạy: python3 research/make_charts.py
"""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "scripts"))
import generate_illustrations as g  # noqa: E402
from generate_illustrations import AE, BI, BIE, DA, INK, MUTED, PAPER, heading, path, rect, t, text  # noqa: E402

g.ROOT = HERE / "images"
GRID, SOFT = "#e8ecf2", "#a9c9ef"
SEQ = ["#cfe2f8", "#9cc4f0", "#5f9fe6", "#257de0", "#124a8c"]
S = json.loads((HERE / "data/summary.json").read_text(encoding="utf-8"))


def table(name):
    with open(HERE / f"data/{name}.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def num(n):
    s = f"{round(n):,}"
    return s.replace(",", ".") if g.LANG == "vi" else s


def label(r):
    return {"AI": "AI Engineer", "DE": "Data Engineer", "BA": "Business Analyst", "DA": "Data Analyst", "DS": "Data Scientist",
            "MLE": "ML / MLOps", "BI": "BI Analyst/Developer", "AE": "Analytics Engineer", "BIE": "BI Engineer", "other": t("Khác", "Other")}[r]


def source(y, extra=""):
    return text(1152, y, t("Nguồn: tin tuyển dụng tác giả thu thập, 29/3/2026–1/1/2027", "Source: job ads collected by the author, Mar 29, 2026–Jan 1, 2027") + extra,
                17, MUTED, anchor="end")


def hbars(name, title, sub, rows, alt, fmt=num, x0=300, step=44, top=None, note=""):
    """rows: (nhãn, giá trị, màu, chữ thêm)."""
    top, x1, y0 = top or max(r[1] for r in rows), 1000, 136
    b = heading(title, sub)
    for i, (lab, v, c, more) in enumerate(rows):
        y = y0 + i * step
        w = round((x1 - x0) * v / top, 1)
        b += text(x0 - 16, y + 21, lab, 20, weight=600, anchor="end") + rect(x0, y + 1, max(w, 2), 27, c, 4)
        b += text(x0 + w + 12, y + 21, fmt(v), 20, weight=700)
        if more:
            b += text(x0 + w + 12 + 12 * len(fmt(v)) + 6, y + 21, more, 18, MUTED)
    h = y0 + step * len(rows) + 52
    g.svg(name, h, alt, b + source(h - 22, note))


def stacked(name, title, sub, rows, keys, colors, names, alt, x0=300, step=46):
    """100% stacked. rows: (nhãn, [giá trị], n)."""
    x1, y0 = 1060, 176
    b = heading(title, sub)
    x = x0
    for n, c in zip(names, colors):
        b += rect(x, 122, 20, 20, c, 4) + text(x + 28, 139, n, 19)
        x += 52 + 11 * len(n)
    for i, (lab, vals, n) in enumerate(rows):
        y, x, tot = y0 + i * step, x0, sum(vals)
        b += text(x0 - 16, y + 23, lab, 20, weight=600, anchor="end")
        for v, c in zip(vals, colors):
            w = (x1 - x0) * v / tot
            if w > 2:
                b += rect(round(x, 1), y, round(w - 2, 1), 32, c, 3)
            if v / tot >= .045:
                b += text(round(x + w / 2 - 1, 1), y + 23, f"{v / tot * 100:.0f}%", 18, "#fff" if c in (SEQ[3], SEQ[4], DA) else INK, 600, "middle")
            x += w
        b += text(x1 + 12, y + 23, num(n), 18, MUTED)
    b += text(x1 + 12, 139, t("số tin", "ads"), 18, MUTED)
    h = y0 + step * len(rows) + 46
    g.svg(name, h, alt, b + source(h - 22))


def columns(name, title, sub, rows, alt, note, hi=(), h=470):
    """rows: (nhãn, giá trị)."""
    x0, x1, y0, y1 = 70, 1140, 150, h - 104
    top, step = max(v for _, v in rows), (x1 - x0) / len(rows)
    b = heading(title, sub) + path(f"M{x0} {y1}H{x1}", stroke="#b8c0cd", w=2)
    for i, (lab, v) in enumerate(rows):
        bh, cx = (y1 - y0) * v / top, x0 + step * (i + .5)
        b += rect(round(cx - 29, 1), round(y1 - bh, 1), 58, round(bh, 1), DA if lab in hi or not hi else SOFT, 4)
        b += text(round(cx, 1), round(y1 - bh - 10, 1), num(v), 19, weight=700, anchor="middle") + text(round(cx, 1), y1 + 28, lab, 19, anchor="middle")
    g.svg(name, h, alt, b + text(x0, y1 + 58, note, 18, MUTED) + source(h - 16))


# ---------------------------------------------------------------- biểu đồ
def funnel():
    st = dict(S["steps"])
    rows = [(t("Dòng trong file gốc", "Rows in the raw file"), st["raw"], SOFT, ""),
            (t("Bỏ tin đã ẩn", "Hidden ads removed"), st["not_hidden"], SOFT, f"−{num(st['raw'] - st['not_hidden'])}"),
            (t("Chỉ giữ Việt Nam", "Vietnam only"), st["vietnam"], SOFT, f"−{num(st['not_hidden'] - st['vietnam'])}"),
            (t("Bỏ tin đi làm nước ngoài", "Jobs abroad removed"), st["work_in_vietnam"], SOFT, f"−{num(st['vietnam'] - st['work_in_vietnam'])}"),
            (t("Gộp tin trùng", "Duplicates merged"), st["dedup"], SOFT, f"−{num(st['work_in_vietnam'] - st['dedup'])}"),
            (t("Thuộc 9 nhóm nghề", "In the 9 job groups"), S["data_jobs"], DA, f"−{num(S['all_jobs'] - S['data_jobs'])}")]
    hbars("01-funnel", t("Từ file gốc tới dữ liệu phân tích", "From raw file to analysis data"), t("Số tin còn lại sau mỗi bước làm sạch", "Ads left after each cleaning step"),
          rows, t("Các bước làm sạch dữ liệu: ", "Cleaning steps: ") + ", ".join(f"{r[0]} {num(r[1])}" for r in rows), x0=330)


def roles():
    rows = [(label(r["role"]), int(r["jobs"]), SOFT if r["role"] == "other" else DA, f"{float(r['share_pct']):.1f}%".replace(".", t(",", "."))) for r in table("roles")]
    rows = sorted(rows[:-1], key=lambda r: -r[1]) + rows[-1:]
    hbars("02-roles", t("AI Engineer và Data Engineer dẫn đầu nhu cầu", "AI and Data Engineers lead demand"), t("Số tin tuyển theo nhóm nghề và tỷ trọng", "Job ads by group, with share of total"),
          rows, t("Số tin theo nhóm nghề: ", "Ads by job group: ") + ", ".join(f"{r[0]} {num(r[1])}" for r in rows))


def cities():
    rows = []
    for r in table("cities"):
        if r["role"] != "other":
            v = [int(r["HCM"]), int(r["HN"]), int(r["DN"]) + int(r["other"])]
            rows.append((label(r["role"]), v, sum(v)))
    stacked("03-cities", t("BA nghiêng về Hà Nội, BI và AE nghiêng về TP.HCM", "BA leans Hanoi; BI and AE lean HCMC"), t("Tỷ trọng tin theo thành phố trong từng nhóm", "Share of ads by city within each group"),
            rows, None, [DA, "#f9b48a", "#dfe4ec"], [t("TP.HCM", "HCMC"), t("Hà Nội", "Hanoi"), t("Nơi khác / chỉ ghi Việt Nam", "Elsewhere / Vietnam only")],
            t("Tỷ trọng TP.HCM và Hà Nội theo nhóm nghề", "HCMC and Hanoi share by job group"))


HEAT = ["SQL", "Python", "Excel", "Power BI", "Tableau", "Looker", "Statistics", "Data modeling", "Data warehouse", "dbt", "Airflow", "Spark",
        "AWS", "Azure", "Git", "Docker/K8s", "PyTorch/TensorFlow", "GenAI/LLM", "AI agent", "Stakeholder", "English"]


def skills():
    data = {r["skill"]: r for r in table("skills")}
    cols = ["DA", "BI", "BIE", "AE", "DE", "DS", "MLE", "AI", "BA"]
    x0, y0, cw, ch = 262, 156, 98, 33
    b = heading(t("SQL và Python là nền chung, phần còn lại tách nghề", "SQL and Python are shared; the rest sets roles apart"),
                t("% tin trong mỗi nhóm có nhắc tới kỹ năng, màu càng đậm càng phổ biến", "% of ads in each group mentioning the skill; darker means more common"))
    for j, c in enumerate(cols):
        b += text(x0 + cw * (j + .5), y0 - 14, {"BIE": "BI Eng", "MLE": "ML", "AI": "AI Eng"}.get(c, c), 19, weight=700, anchor="middle")
    for i, k in enumerate(HEAT):
        y = y0 + i * ch
        name = {"English": t("Tiếng Anh", "English"), "Statistics": t("Thống kê", "Statistics")}.get(k, k)
        b += text(x0 - 14, y + 22, name, 18, weight=600, anchor="end")
        for j, c in enumerate(cols):
            v = float(data[k][c])
            f = "#f4f6f9" if v < 5 else SEQ[min(4, int(v // 20))]
            b += rect(x0 + cw * j + 1, y + 1, cw - 2, ch - 2, f, 3)
            b += text(x0 + cw * (j + .5), y + 22, f"{v:.0f}", 17, "#fff" if v >= 60 else INK if v >= 5 else MUTED, 600 if v >= 40 else 400, "middle")
    h = y0 + ch * len(HEAT) + 48
    g.svg("04-skills", h, t("Bảng nhiệt kỹ năng theo nhóm nghề, số liệu trong data/skills.csv", "Skill heatmap by job group; numbers in data/skills.csv"), b + source(h - 18))


def roadmap_skills():
    data = table("skills")
    n = {r["role"]: int(r["jobs"]) for r in table("roles")}
    b = heading(t("Bốn nghề trong bộ roadmap: JD đòi gì nhiều nhất?", "The four roadmap roles: what do ads ask for most?"), t("8 kỹ năng hay gặp nhất trong từng nhóm, % số tin", "Top 8 skills in each group, % of ads"))
    names = {"English": t("Tiếng Anh", "English"), "Statistics": t("Thống kê", "Statistics")}
    for k, (r, c) in enumerate([("DA", DA), ("BI", BI), ("BIE", BIE), ("AE", AE)]):
        ox, oy = 48 + 568 * (k % 2), 134 + 372 * (k // 2)
        b += text(ox, oy + 22, label(r), 24, weight=700) + text(ox + 536, oy + 22, f"{num(n[r])} " + t("tin", "ads") + (t(" · mẫu nhỏ", " · small sample") if n[r] < 100 else ""), 18, MUTED, anchor="end")
        top = sorted((x for x in data), key=lambda x: -float(x[r]))[:8]
        for i, x in enumerate(top):
            y, v = oy + 42 + i * 38, float(x[r])
            b += text(ox + 178, y + 20, names.get(x["skill"], x["skill"]), 18, anchor="end") + rect(ox + 190, y + 2, round(290 * v / 100, 1), 24, c, 4)
            b += text(round(ox + 200 + 290 * v / 100, 1), y + 20, f"{v:.0f}%", 18, weight=700)
    g.svg("05-roadmap-skills", 908, t("Top kỹ năng trong tin tuyển DA, BI, BI Engineer và Analytics Engineer", "Top skills in DA, BI, BI Engineer and Analytics Engineer ads"), b + source(890))


LV = ["intern", "junior", "mid", "senior", "lead"]


def levels():
    rows = []
    for r in table("levels"):
        v = [int(r[k]) for k in LV]
        rows.append((label(r["role"]), v, sum(v)))
    tot = [sum(r[1][i] for r in rows) for i in range(5)]
    rows = [(t("Tất cả", "All groups"), tot, sum(tot))] + rows
    stacked("06-levels", t("Gần 8 trên 10 tin tìm người Mid hoặc Senior", "Nearly 8 in 10 ads want Mid or Senior"), t("Tỷ trọng cấp bậc, chỉ tính tin xác định được cấp", "Level mix, only ads whose level could be determined"),
            rows, LV, SEQ, ["Intern", "Fresher/Junior", "Mid", "Senior", "Lead/Manager"], t("Tỷ trọng cấp bậc theo nhóm nghề", "Level mix by job group"))


def experience():
    rows = table("experience")
    ks = [k for k in rows[0] if k != "role"]
    v = [(k, sum(int(r[k]) for r in rows)) for k in ks]
    columns("07-experience", t("Mốc 3 năm kinh nghiệm được hỏi nhiều nhất", "Three years is the most requested minimum"), t("Số tin theo số năm kinh nghiệm tối thiểu", "Ads by minimum years of experience"), v,
            t("Số tin theo năm kinh nghiệm tối thiểu: ", "Ads by minimum years: ") + ", ".join(f"{k}: {n}" for k, n in v),
            t(f"Năm kinh nghiệm tối thiểu · {num(S['years_known'])} tin có ghi số năm", f"Minimum years · {num(S['years_known'])} ads state a number"), hi=("3",))


def fresher_trap():
    r = next(x for x in table("source_label_vs_years") if x["raw_level"] == "Fresher")
    v = [(k, int(r[k])) for k in ["0", "1", "2", "3-4", "5+"]]
    tot = sum(n for _, n in v)
    bad = sum(n for k, n in v if k in ("2", "3-4", "5+")) / tot * 100
    lab = {"0": t("0 năm", "0 years"), "1": t("1 năm", "1 year"), "2": t("2 năm", "2 years"), "3-4": t("3–4 năm", "3–4 years"), "5+": t("5+ năm", "5+ years")}
    columns("08-fresher-label", t(f"{bad:.0f}% tin gắn nhãn “Fresher” lại đòi từ 2 năm kinh nghiệm", f"{bad:.0f}% of ads tagged “Fresher” ask for 2+ years"), t("Số năm tối thiểu trong mô tả, chỉ xét tin có nhãn Fresher", "Minimum years in the description, Fresher-tagged ads only"),
            [(lab[k], n) for k, n in v], t("Nhãn Fresher so với số năm yêu cầu: ", "Fresher tag vs required years: ") + ", ".join(f"{lab[k]} {n}" for k, n in v),
            t(f"{num(tot)} tin có cả nhãn Fresher và số năm", f"{num(tot)} ads with both a Fresher tag and stated years"), hi=(lab["2"], lab["3-4"], lab["5+"]))


def genai():
    data = {r["skill"]: r for r in table("skills")}["GenAI/LLM"]
    rows = sorted(((label(k), float(v), DA, "") for k, v in data.items() if k != "skill"), key=lambda r: -r[1])
    hbars("09-genai", t("GenAI đã lan ra ngoài nhóm AI", "GenAI has spread beyond AI roles"), t("% tin có nhắc GenAI, LLM hoặc công cụ như ChatGPT, Copilot, Claude", "% of ads mentioning GenAI, LLMs or tools such as ChatGPT, Copilot, Claude"),
          rows, t("Tỷ lệ tin nhắc GenAI: ", "Share of ads mentioning GenAI: ") + ", ".join(f"{r[0]} {r[1]:.0f}%" for r in rows), fmt=lambda v: f"{v:.0f}%", top=100)


FAM = [("DA+BI", "DA + BI", DA), ("DE+AE+BIE", "DE + AE + BI Eng", BIE), ("AI+MLE", "AI + ML", BI), ("BA", "BA", AE)]
LVN = {"junior": "Junior", "mid": "Mid", "senior": "Senior"}


def salary():
    data = {(r["family"], r["level"]): r for r in table("salary_by_family_level")}
    x0, x1, y = 300, 1040, 172
    sx = lambda v: round(x0 + (x1 - x0) * v / 90, 1)
    b, top = "", y - 14
    for lv in LVN:
        b += text(48, y + 20, LVN[lv], 23, weight=700)
        for f, lab, c in FAM:
            r = data.get((f, lv))
            if r and int(r["offers"]) >= S["min_cell"]:
                lo, md, hi = (float(r[k]) for k in ("ceil_p25", "ceil_median", "ceil_p75"))
                b += text(x0 - 16, y + 20, lab, 19, anchor="end") + rect(sx(lo), y + 2, round(sx(hi) - sx(lo), 1), 24, c, 4, 'opacity=".45"')
                b += rect(sx(md) - 4, y - 2, 8, 32, INK, 3) + text(sx(hi) + 12, y + 20, f"{md:.0f}", 20, weight=700) + text(sx(hi) + 46, y + 20, f"n={r['offers']}", 17, MUTED)
                y += 40
        y += 20
    grid = "".join(path(f"M{sx(v)} {top}V{y - 14}", stroke=GRID, w=1.5) + text(sx(v), y + 12, str(v), 18, MUTED, anchor="middle") for v in range(0, 91, 15))
    lg = rect(300, 118, 60, 20, "#c3cad6", 4) + text(370, 135, t("50% mức nằm giữa", "middle 50% of offers"), 18) + rect(590, 114, 8, 28, INK, 3) + text(608, 135, t("trung vị", "median"), 18)
    b = heading(t("Nhóm AI và DE có lương trần công bố cao nhất ở mọi cấp", "AI and DE roles advertise the highest ceilings at every level"), t("Mức cao nhất ghi trong tin, triệu VND/tháng. Đây là mức trần, không phải lương thực nhận", "Highest figure in the ad, million VND/month. A ceiling, not actual pay")) + lg + grid + b
    g.svg("10-salary", y + 62, t("Lương trần công bố theo cấp và nhóm nghề, số liệu trong data/salary_by_family_level.csv", "Advertised salary ceilings by level and group; numbers in data/salary_by_family_level.csv"), b + source(y + 42))


def salary_vs_roadmap():
    data = {(r["family"], r["level"]): r for r in table("salary_by_family_level")}
    rows, lvls = [], [("mid", 3, "Mid"), ("senior", 4, "Senior")]
    for key, fam, lab, c in [("da", "DA+BI", "DA", DA), ("bi", "DA+BI", "BI", BI), ("bi-engineer", "DE+AE+BIE", "BI Engineer", BIE), ("ae", "DE+AE+BIE", "AE", AE)]:
        for lv, i, n in lvls:
            r = data[(fam, lv)]
            rows.append((f"{lab} · {n}", g.SALARY[key][1][i], (float(r["both_floor_median"]), float(r["ceil_p75"])), c))
    x0, x1, y0, step = 270, 1060, 178, 62
    sx = lambda v: round(x0 + (x1 - x0) * v / 90, 1)
    bottom = y0 + step * len(rows)
    b = heading(t("Khoảng lương trong roadmap so với tin tuyển dụng", "Roadmap salary ranges vs job ads"), t("Triệu VND/tháng", "Million VND/month"))
    b += rect(270, 118, 40, 18, DA, 4) + text(320, 134, t("Roadmap (màu theo nghề)", "Roadmap (coloured by role)"), 18) + rect(600, 121, 40, 12, "#8a94a6", 4) + text(650, 134, t("Tin tuyển: sàn trung vị tới trần P75", "Ads: median floor to P75 ceiling"), 18)
    for v in range(0, 91, 15):
        b += path(f"M{sx(v)} {y0-14}V{bottom-8}", stroke=GRID, w=1.5) + text(sx(v), bottom + 16, str(v), 18, MUTED, anchor="middle")
    for i, (lab, (a, z), (lo, hi), c) in enumerate(rows):
        y = y0 + i * step
        b += text(x0 - 18, y + 27, lab, 20, weight=600, anchor="end") + rect(sx(a), y, round(sx(z) - sx(a), 1), 22, c, 4) + rect(sx(lo), y + 26, round(sx(hi) - sx(lo), 1), 12, "#8a94a6", 4)
        b += text(max(sx(z), sx(hi)) + 12, y + 18, f"{a}–{z}", 19, weight=700) + text(max(sx(z), sx(hi)) + 12, y + 39, f"{lo + .01:.0f}–{hi:.0f}", 17, MUTED)
    g.svg("11-salary-vs-roadmap", bottom + 64, t("So sánh khoảng lương trong roadmap với tin tuyển dụng: ", "Roadmap ranges vs job ads: ") + ", ".join(f"{r[0]} {r[1][0]}-{r[1][1]} / {r[2][0] + .01:.0f}-{r[2][1]:.0f}" for r in rows), b + source(bottom + 46))


def companies():
    rows = [(r["company"], int(r["jobs"]), DA, "") for r in table("top_companies")[:12]]
    hbars("12-companies", t("Công ty công nghệ dẫn đầu, ngân hàng theo sau", "Tech companies lead, banks follow"), t("Số tin không trùng trong 9 nhóm nghề", "Unique ads across the 9 job groups"),
          rows, t("Công ty có nhiều tin nhất: ", "Companies with most ads: ") + ", ".join(f"{r[0]} {r[1]}" for r in rows), step=40)


def crawl():
    rows = [(r["month"][5:] + "/" + r["month"][2:4], int(r["jobs"])) for r in table("crawl_months")]
    columns("13-crawl-months", t("Số tin thu thập theo tháng, không phải nhu cầu theo tháng", "Ads collected per month, not demand per month"), t("Lên xuống theo lịch thu thập, nên bài này không kết luận xu hướng", "It follows the crawl schedule, so this report draws no trend from it"), rows,
            t("Số tin thu thập theo tháng: ", "Ads collected by month: ") + ", ".join(f"{k} {n}" for k, n in rows), t("Tháng thu thập · tháng 3/2026 và 1/2027 chỉ có vài ngày", "Month collected · Mar 2026 and Jan 2027 cover only a few days"))


if __name__ == "__main__":
    for g.LANG in ("vi", "en"):
        for draw in (funnel, roles, cities, skills, roadmap_skills, levels, experience, fresher_trap, genai, salary, salary_vs_roadmap, companies, crawl):
            draw()
    print("Wrote", len(list((HERE / "images").rglob("*.svg"))), "SVG")
