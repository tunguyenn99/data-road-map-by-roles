#!/usr/bin/env python3
"""Generate every illustration in assets/vi and assets/en.

Usage: python3 scripts/generate_illustrations.py   (standard library only)

Edit the text or numbers below, re-run, and commit the SVGs. Salary figures
mirror section 7 of each roadmap: update them here when those tables change.
"""
from base64 import b64encode
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "assets"
W = 1200
INK, MUTED, LINE, PAPER = "#1b2233", "#566074", "#dfe4ec", "#ffffff"
DA, BI, BIE, DG, AE = "#257de0", "#f47230", "#00b894", "#6a4ce2", "#f2a600"
DARK_TEXT_ON = {BI, BIE, AE}
SKINS = ["#f6c9a0", "#e8b088", "#c98d62", "#f3bf94", "#dca277"]
FONT = "'Segoe UI',-apple-system,BlinkMacSystemFont,Roboto,'Helvetica Neue',Arial,sans-serif"
CSS = """
.flow{stroke-dasharray:4 16;stroke-linecap:round;animation:f 1.6s linear infinite}
.tw{animation:t 3s ease-in-out infinite}.tw2{animation:t 3s ease-in-out 1.5s infinite}
.bob{animation:b 3.2s ease-in-out infinite}
@keyframes f{to{stroke-dashoffset:-40}}
@keyframes t{50%{opacity:.25}}
@keyframes b{50%{transform:translateY(-5px)}}
@media (prefers-reduced-motion:reduce){.flow,.tw,.tw2,.bob{animation:none}}
"""
LANG = "vi"


def t(vi, en):
    return vi if LANG == "vi" else en


def on(color):
    return INK if color in DARK_TEXT_ON else "#ffffff"


# ---------- primitives ----------
def text(x, y, s, size=20, fill=INK, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def lines(x, y, rows, size=20, gap=None, **kw):
    gap = gap or size * 1.35
    return "".join(text(x, round(y + i * gap, 1), r, size, **kw) for i, r in enumerate(rows))


def rect(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


def circ(x, y, r, fill, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'


def path(d, fill="none", stroke="none", w=0, extra=""):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round" {extra}/>')


def group(x, y, s, body, cls=""):
    inner = f'<g class="{cls}">{body}</g>' if cls else body
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def check(x, y, r=13):
    return circ(x, y, r, "#0a8f1e") + path(f"M{x-r*.45} {y}l{r*.35} {r*.38}l{r*.6} {-r*.75}", stroke="#fff", w=3)


def card(x, y, w, h, top=None):
    out = rect(x, y, w, h, PAPER, 12, f'stroke="{LINE}" stroke-width="2"')
    if top:
        out += path(f"M{x} {y+12}a12 12 0 0 1 12-12h{w-24}a12 12 0 0 1 12 12z", top)
    return out


def person(x, y, s=1.0, shirt=DA, skin=0, hair="#2b2230", style="short", hat=None, sad=False,
           la=(-30, -50), ra=(30, -50), legs=True, extra=""):
    """Flat character. (x, y) is the point between the feet, height about 132*s."""
    sk, b = SKINS[skin], ""
    if style == "long":
        b += path("M-21 -114v26q0 10 10 10h22q10 0 10-10v-26z", hair)
    if legs:
        b += path("M-9 -44L-11 -6M9 -44L11 -6", stroke="#34405a", w=12)
        b += path("M-11 -4h-7M11 -4h7", stroke="#1b2233", w=9)
    b += rect(-5, -98, 10, 12, sk) + rect(-20, -92, 40, 52, shirt, 14)
    for (ax, ay), sx in ((la, -16), (ra, 16)):
        b += path(f"M{sx} -81L{ax} {ay}", stroke=shirt, w=11) + circ(ax, ay, 6.5, sk)
    b += circ(0, -112, 19, sk)
    b += path("M-20 -110a20 20 0 0 1 40 0q-5 -11 -15 -12q-14 4 -25 12z", hair)
    b += circ(-7, -109, 2.3, INK) + circ(7, -109, 2.3, INK) + path("M-5 -99q5 -5 10 0" if sad else "M-5 -102q5 5 10 0", stroke=INK, w=2)
    if hat == "chef":
        b += path("M-17 -124v-12q-10 -2 -8 -12q3 -10 14 -8q5 -9 12 -9t12 9q11 -2 13 8q1 10 -9 12v12z",
                  "#fff", "#cfd6e2", 2)
    elif hat == "hard":
        b += path("M-21 -119a21 19 0 0 1 42 0z", "#ffd34d") + rect(-26, -121, 52, 6, "#f2b600", 3)
    elif hat == "detective":
        b += path("M-17 -121q2 -20 17 -20t17 20z", "#8a5a34") + rect(-29, -124, 58, 7, "#6f4526", 3)
        b += rect(-17, -129, 34, 5, "#3d2817")
    return group(x, y, s, b + extra)


def database(x, y, w=80, h=90, fill="#3b6fb5"):
    e, out = 12, path(f"M{x} {y}v{h}a{w/2} 12 0 0 0 {w} 0v{-h}z", fill)
    for i in (1, 2):
        out += path(f"M{x} {y+h*i/3}a{w/2} {e} 0 0 0 {w} 0", stroke="#ffffff", w=2.5, extra='opacity=".55"')
    return out + f'<ellipse cx="{x+w/2}" cy="{y}" rx="{w/2}" ry="{e}" fill="#8db7ea"/>'


def dashboard(x, y, s=1.0, accent=BI):
    b = rect(0, 0, 180, 118, "#232c42", 9) + rect(7, 7, 166, 104, "#ffffff", 5)
    b += rect(15, 15, 44, 22, "#e9eef7", 4) + rect(66, 15, 44, 22, "#e9eef7", 4) + rect(117, 15, 48, 22, "#e9eef7", 4)
    for i, h in enumerate((18, 28, 24, 40, 50)):
        b += rect(17 + i * 15, 103 - h, 10, h, accent, 2)
    return group(x, y, s, b + path("M102 92l16-16l14 8l28-30", stroke="#257de0", w=4))


def plant(x, y, s=1):
    return group(x, y, s, path("M0 -20q-22 -8 -20 -34q20 4 20 34q2 -40 22 -44q4 34 -22 44", "#2f9e6e")
                 + path("M-14 -22h28l-5 22h-18z", "#c96f45"))


LOGOS = {"MongoDB": "mongodb.svg", "GA4": "google-analytics.svg", "Web scraping": "selenium.svg", "Airbyte": "airbyte.png",
         "Fivetran": "fivetran.jpg", "dlt": "dlt.png", "BigQuery": "bigquery.svg", "Redshift": "redshift.svg",
         "Snowflake": "snowflake.svg", "dbt": "dbt.svg", "SQL": "postgresql.svg", "Python": "python.svg", "Power BI": "powerbi.svg",
         "Tableau": "tableau.svg", "Data Studio": "looker.svg", "Metabase": "metabase.svg", "Superset": "superset.svg",
         "Airflow": "airflow.svg", "Dagster": "dagster.png", "Mage": "mage.png", "Kestra": "kestra.svg",
         "Great Expectations": "great-expectations.png", "Soda": "soda.svg", "Elementary": "elementary.png",
         "OpenMetadata": "openmetadata.png", "Git": "git.svg", "Docker": "docker.svg", "Terraform": "terraform.svg"}


def logo(x, y, size, tool):
    """Embed assets/logos/<file>; GitHub blocks external files inside an SVG image."""
    f = ROOT / "logos" / LOGOS[tool]
    mime = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg"}[f.suffix]
    return f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="data:{mime};base64,{b64encode(f.read_bytes()).decode()}"/>'


def gear(x, y, r, fill, hole):
    teeth = "".join(f'<rect x="{-r*.17}" y="{-r*1.25}" width="{r*.34}" height="{r*2.5}" rx="3" '
                    f'fill="{fill}" transform="rotate({a})"/>' for a in (0, 45, 90, 135))
    return f'<g transform="translate({x} {y})">{teeth}{circ(0,0,r,fill)}{circ(0,0,r*.42,hole)}</g>'


def svg(name, h, title, body, bg=PAPER):
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" '
           f'font-family="{FONT}"><title>{escape(title)}</title><style>{CSS}</style>'
           f'<defs><clipPath id="c"><rect width="{W}" height="{h}" rx="20"/></clipPath>'
           '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d2b57"/>'
           '<stop offset=".55" stop-color="#6c5a9c"/><stop offset="1" stop-color="#ffb37a"/></linearGradient>'
           f'<linearGradient id="span"><stop offset="0" stop-color="{DA}"/><stop offset="1" stop-color="{BIE}"/>'
           '</linearGradient></defs>'
           f'<g clip-path="url(#c)">{rect(0,0,W,h,bg)}{body}</g>'
           f'<rect x="1" y="1" width="{W-2}" height="{h-2}" rx="19" fill="none" stroke="{LINE}" stroke-width="2"/></svg>\n')
    folder = ROOT / LANG
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{name}.svg").write_text(out, encoding="utf-8")


def heading(title, sub):
    return text(48, 62, title, 32, weight=700) + text(48, 96, sub, 21, MUTED)


# ---------- shared scenes ----------
def hero():
    b = rect(0, 0, W, 480, "url(#sky)")
    for i, (x, y, r) in enumerate([(90, 50, 2), (210, 30, 3), (420, 40, 2), (610, 60, 3), (700, 28, 2), (790, 95, 3),
                                   (880, 40, 2), (1140, 50, 3), (650, 130, 2), (560, 24, 2)]):
        b += circ(x, y, r, "#fff", f'class="{"tw" if i % 2 else "tw2"}"')
    b += circ(760, 250, 62, "#ffd98a", 'opacity=".95"')
    b += path("M0 400L190 300L330 360L560 250L760 340L940 170L1200 330V480H0z", "#54508c")
    b += path("M300 480L700 330L870 290L1060 128L1200 240V480z", "#3c3d73") + path("M1014 168L1060 128L1106 166L1084 176L1062 160L1040 180z", "#fff")
    b += path("M0 430Q260 360 520 410T1200 380V480H0z", "#26305c")
    road = "M110 452C260 450 330 420 420 410S600 400 640 360S760 330 830 300S900 240 960 226S1030 180 1056 142"
    b += path(road, stroke="#f6e3c5", w=20) + path(road, stroke="#c98d62", w=3, extra='stroke-dasharray="12 12"')
    for (x, y), lab, c in zip([(250, 444), (440, 408), (640, 360), (840, 296), (1058, 138)],
                              ["Intern", "Fresher", "Junior", "Mid", "Senior"], [DA, BI, BIE, DG, AE]):
        b += path(f"M{x} {y}v-62", stroke="#fff", w=4) + circ(x, y, 8, "#fff")
        b += path(f"M{x} {y-64}h98l-12 15l12 15h-98z", c) + text(x + 10, y - 42, lab, 20, on(c), 700)
    b += person(140, 452, .85, shirt=BI, extra=rect(-33, -90, 15, 40, "#8a5a34", 6))
    b += text(56, 108, "Data Career Roadmaps", 48, "#fff", 800)
    b += lines(56, 156, t(["Mọi senior đều từng là fresher lo lắng.", "Đây là tấm bản đồ cho chặng đường đó."],
                          ["Every senior was once an anxious fresher.", "This is the map for that journey."]), 25, fill="#f4ecff")
    svg("hero", 480, t("Con đường sự nghiệp data leo dần lên núi qua năm chặng: Intern, Fresher, Junior, Mid, Senior",
                       "A data career path climbing a mountain through five stops: Intern, Fresher, Junior, Mid, Senior"), b)


def restaurant():
    b = rect(0, 0, W, 400, "#fff3e2") + rect(0, 380, W, 250, "#f4f6fa") + rect(0, 372, W, 16, "#c98d62")
    b += rect(0, 112, 720, 260, "#e6f1f3") + "".join(path(f"M{i*60} 112v260", stroke="#d3e4e8", w=2) for i in range(1, 12))
    b += path("M720 112v260", stroke="#c98d62", w=10)
    b += heading(t("Data team như một nhà hàng", "The data team as a restaurant"),
                 t("Nguyên liệu thô đi từ bếp ra tới bàn ăn, qua tay từng vai trò", "Raw ingredients travel from kitchen to table, through every role"))
    b += text(700, 144, t("BẾP", "KITCHEN"), 18, MUTED, 700, "end") + text(742, 144, t("PHÒNG ĂN", "DINING ROOM"), 18, MUTED, 700)
    # BI Engineer: prep
    b += person(90, 372, 1.25, BIE, 1, hat="chef", ra=(38, -58))
    b += rect(122, 302, 92, 12, "#a9743f", 3) + rect(130, 314, 8, 58, "#8a5a34") + rect(198, 314, 8, 58, "#8a5a34")
    b += path("M146 302q-4 -20 12 -20t12 20z", "#e2574c") + path("M174 300l26 -14l5 9z", "#f08a24") + path("M200 286l9 -7M203 290l10 -2", stroke="#2f9e6e", w=4)
    # AE: recipe
    b += person(316, 372, 1.25, AE, 0, "#5a3a22", "long", "chef", ra=(40, -66), la=(-34, -66))
    b += group(262, 268, 1, rect(-24, -32, 46, 58, "#fff", 4, f'stroke="{LINE}" stroke-width="2"') + "".join(rect(-16, -22 + i * 12, 30, 5, "#b7c1d1", 2) for i in range(4)))
    b += rect(358, 318, 90, 54, "#56617a", 5) + path("M368 284h66v24a10 10 0 0 1 -10 10h-46a10 10 0 0 1 -10 -10z", "#8794ad") + rect(362, 279, 78, 8, "#56617a", 4)
    b += path("M386 268q-8 -12 0 -24M414 268q-8 -12 0 -24", stroke="#a9b6c8", w=5, extra='class="tw"')
    # DG: inspector
    b += person(580, 372, 1.25, DG, 2, ra=(34, -72))
    b += group(634, 276, 1, rect(-22, -30, 46, 62, "#a9743f", 5) + rect(-16, -22, 34, 48, "#fff", 2) + check(1, 2, 12))
    # BI: serving
    b += person(806, 372, 1.25, BI, 3, "#20222e", "long", ra=(40, -100))
    b += path("M820 244h80", stroke="#8794ad", w=8) + dashboard(822, 178, .42)
    # DA: tasting
    b += rect(1086, 316, 8, 56, "#8a5a34") + rect(1030, 306, 122, 12, "#a9743f", 4)
    b += person(1010, 372, 1.25, DA, 4, ra=(40, -66))
    b += f'<ellipse cx="1100" cy="302" rx="34" ry="7" fill="#fff" stroke="{LINE}" stroke-width="2"/>' + path("M1080 300q20 -26 40 0z", AE)
    b += path("M1060 290l10 -18", stroke="#8794ad", w=5)
    b += rect(1068, 176, 110, 58, "#fff", 12, f'stroke="{LINE}" stroke-width="2"') + path("M1076 230l-18 18l34 -16z", "#fff") + text(1123, 213, "★★★★", 23, "#c27f00", anchor="middle")
    jobs = [(BIE, "BI Engineer", ["Sơ chế nguyên liệu"], ["Preps ingredients"], "pipeline"),
            (AE, "Analytics Engineer", ["Chuẩn hóa công thức"], ["Standardizes recipes"], "transformation"),
            (DG, "Data Governance", ["Kiểm tra vệ sinh"], ["Inspects food safety"], "governance"),
            (BI, "BI Developer", ["Bày trí và phục vụ"], ["Plates and serves"], "dashboard"),
            (DA, "Data Analyst", ["Nếm và đánh giá"], ["Tastes and reviews"], "insight")]
    for i, (c, role, vi, en, out) in enumerate(jobs):
        x = 20 + i * 234
        b += card(x, 412, 224, 146, c) + text(x + 112, 458, role, 21, weight=700, anchor="middle")
        b += text(x + 112, 492, t(vi, en)[0], 20, MUTED, anchor="middle")
        b += rect(x + 32, 510, 160, 32, c, 16) + text(x + 112, 533, out, 18, on(c), 700, "middle")
        if i < 4:
            b += path(f"M{x+224} 485h10", stroke=MUTED, w=3)
    svg("restaurant", 580, t("Năm vai trò data trong một nhà hàng, từ sơ chế nguyên liệu tới nếm món",
                             "Five data roles in a restaurant, from prepping ingredients to tasting the dish"), b)


def decision():
    b = rect(0, 0, W, 660, "#eaf4fb") + path("M0 560Q300 500 620 560T1200 540V660H0z", "#bfe0c4") + path("M0 610Q400 570 1200 620V660H0z", "#9ccfa6")
    b += circ(1120, 74, 36, "#ffd98a") + path("M960 82a22 22 0 0 1 8 -43a30 30 0 0 1 56 6a19 19 0 0 1 4 37z", "#fff")
    b += heading(t("Bạn thích gì nhất?", "What do you enjoy the most?"),
                 t("Đọc từng biển, chọn câu nghe giống bạn nhất", "Read each sign and pick the one that sounds like you"))
    b += rect(396, 126, 22, 470, "#8a5a34", 6)
    signs = [(DA, "Tìm insight, kể chuyện bằng data", "Finding insights, telling stories with data", "Data Analyst"),
             (BI, "Xây dashboard đẹp cho cả công ty", "Building dashboards for the whole company", "BI Analyst / Developer"),
             (BIE, "Xây hệ thống pipeline và BI", "Building data pipelines and BI systems", "BI Engineer"),
             (DG, "Giữ data đúng, an toàn, tuân thủ", "Keeping data accurate, safe, compliant", "Data Governance"),
             (AE, "Viết code biến raw thành trusted data", "Writing code that turns raw into trusted data", "Analytics Engineer"),
             (INK, "Đang là DA, muốn nâng cấp kỹ năng", "Already a DA, looking to level up", "Switch DA → AE")]
    for i, (c, vi, en, role) in enumerate(signs):
        y = 130 + i * 74
        b += path(f"M340 {y}h716l34 32l-34 32h-716z", c)
        b += text(362, y + 40, t(vi, en), 21, on(c)) + text(1050, y + 40, role, 22, on(c), 700, "end")
    b += person(190, 600, 1.8, "#e2574c", 0, ra=(26, -104), extra=rect(-34, -90, 15, 42, "#8a5a34", 6))
    b += text(268, 360, "?", 62, MUTED, 800, "middle", 'class="tw"') + plant(70, 620, 1.1)
    svg("choose-your-path", 660, t("Người đứng trước cột biển chỉ đường, mỗi biển dẫn tới một vai trò data",
                                   "A person at a signpost, each sign pointing to a data role"), b)


def spectrum():
    b = heading(t("Mỗi vai trò đứng ở đâu?", "Where does each role stand?"),
                t("Càng sang phải, công việc càng nặng kỹ thuật", "Further right means more engineering-heavy work"))
    b += rect(90, 262, 1020, 12, "url(#span)", 6)
    b += text(90, 138, "Business", 22, MUTED, 700) + text(1110, 138, "Engineering", 22, MUTED, 700, "end")
    for i, (c, r, out, sk, st) in enumerate([(DA, "DA", "Insight", 4, "short"), (BI, "BI", "Report", 3, "long"), (DG, "DG", "Policy", 2, "short"),
                                             (AE, "AE", "Transform", 0, "long"), (BIE, "BI Eng", "Infra", 1, "short")]):
        x = 150 + i * 225
        b += person(x, 264, .82, c, sk, style=st) + circ(x, 268, 13, c, 'stroke="#fff" stroke-width="4"')
        b += text(x, 316, r, 24, weight=700, anchor="middle") + text(x, 346, out, 20, MUTED, anchor="middle")
    svg("role-spectrum", 376, t("Trục từ Business tới Engineering: DA, BI, DG, AE, BI Engineer",
                                "Axis from Business to Engineering: DA, BI, DG, AE, BI Engineer"), b)


def techmap():
    b = heading(t("Bản đồ tech stack", "Tech stack map"), t("Data chảy từ trái sang phải, mỗi chặng có bộ công cụ riêng", "Data flows left to right, and each stage has its own tools"))
    cols = [(t("Nguồn", "Sources"), DA, ["MongoDB", "GA4", "Web scraping"]), (t("Nạp dữ liệu", "Ingest"), BI, ["Airbyte", "Fivetran", "dlt"]),
            (t("Kho dữ liệu", "Warehouse"), BIE, ["BigQuery", "Redshift", "Snowflake"]), (t("Biến đổi", "Transform"), DG, ["dbt", "SQL", "Python"]),
            (t("Trực quan", "Visualize"), AE, ["Power BI", "Tableau", "Data Studio", "Metabase", "Superset"])]
    b += path("M60 186H1140", stroke="#cdd8e8", w=26) + path("M60 186H1140", stroke="#257de0", w=7, extra='class="flow"')
    icons = [lambda x: database(x - 24, 166, 48, 44), lambda x: path(f"M{x-22} 162h44l-14 24v26h-16v-26z", "#fff", INK, 3),
             lambda x: path(f"M{x-28} 182l28 -20l28 20v34h-56z", "#fff", INK, 3) + rect(x - 12, 194, 24, 22, INK, 2),
             lambda x: gear(x, 187, 20, INK, "#fff"), lambda x: dashboard(x - 34, 164, .38, AE)]
    for i, (n, c, tools) in enumerate(cols):
        x = 130 + i * 235
        b += circ(x, 187, 48, "#fff", f'stroke="{c}" stroke-width="6"') + icons[i](x)
        b += text(x, 272, n, 23, weight=700, anchor="middle")
        for j, tool in enumerate(tools):
            b += rect(x - 84, 290 + j * 42, 168, 35, "#f1f4f9", 9) + logo(x - 76, 294 + j * 42, 27, tool) + text(x - 42, 314 + j * 42, tool, 19)
    for i, (n, tools) in enumerate([(t("Điều phối", "Orchestrate"), ["Airflow", "Dagster", "Mage", "Kestra"]), (t("Chất lượng & catalog", "Quality & catalog"), ["Great Expectations", "Soda", "Elementary", "OpenMetadata"]),
                                    (t("Nền móng", "Foundation"), ["Git", "Docker", "Terraform"])]):
        y = 516 + i * 54
        b += rect(46, y, 1108, 46, ["#e4eefb", "#ebe7fb", "#e2e6ee"][i], 10)
        b += text(70, y + 31, n, 21, weight=700)
        x = 1140
        for tool in reversed(tools):
            x -= len(tool) * 10 + 58
            b += logo(x, y + 9, 28, tool) + text(x + 36, y + 30, tool, 19)
    svg("techstack-map", 690, t("Luồng dữ liệu từ nguồn, nạp, kho, biến đổi tới trực quan, kèm công cụ từng chặng",
                                "Data flow from sources through ingest, warehouse, transform and visualize, with tools for each"), b)


# ---------- role banners ----------
def banner(name, color, title, tag, scene, bg, alt):
    b = scene + rect(0, 0, 12, 380, color)
    b += text(56, 128, title, 42, weight=800) + lines(56, 180, tag, 25, 36, fill=MUTED)
    svg(name, 380, alt, b, bg)


def banner_da():
    s = rect(560, 40, 590, 260, "#b98352", 12) + rect(574, 54, 562, 232, "#e3bd8c", 6)
    notes = [(600, 78, 130, 82), (790, 74, 150, 104), (1000, 80, 112, 84), (620, 194, 128, 74), (990, 196, 124, 74)]
    for x, y, w, h in notes:
        s += rect(x, y, w, h, "#fff", 4)
    for i, h in enumerate((20, 34, 28, 48, 12)):
        s += rect(614 + i * 21, 150 - h, 14, h, DA if i != 4 else "#dc3c3d", 2)
    for i, (dx, dy) in enumerate([(20, 82), (40, 70), (56, 74), (74, 56), (92, 50), (112, 40), (124, 84)]):
        s += circ(790 + dx, 74 + dy, 6, DA if i != 6 else "#dc3c3d")
    s += path("M1012 146l20 -18l20 8l22 -26l26 -10", stroke=DA, w=5)
    s += lines(634, 224, ["SELECT …", t("-- vì sao?", "-- why?")], 17, 26, fill=MUTED, extra='font-family="monospace"')
    s += text(1052, 246, "-15%", 32, "#b92c2d", 800, "middle")
    s += path("M665 84L862 82L1054 88M665 84L684 200M862 82L1052 202", stroke="#dc3c3d", w=3)
    for x, y in [(665, 84), (862, 82), (1054, 88), (684, 200), (1052, 202)]:
        s += circ(x, y, 7, "#dc3c3d")
    s += rect(0, 352, W, 28, "#d9c3a5") + person(868, 360, 1.3, DA, 4, hat="detective", ra=(46, -98))
    s += circ(946, 196, 31, "#e6f4ff", 'fill-opacity=".72" stroke="#232c42" stroke-width="8"') + path("M932 224l-8 16", stroke="#232c42", w=10)
    banner("role-da", DA, "Data Analyst", t(["Thám tử của thế giới data:", "đặt đúng câu hỏi trước,", "tìm câu trả lời sau."], ["The detective of the data world:", "ask the right question first,", "then look for the answer."]),
           s, "#fbf4ea", t("Thám tử cầm kính lúp trước bảng manh mối đầy biểu đồ", "A detective with a magnifier at an evidence board full of charts"))


def banner_bi():
    s = rect(520, 300, 680, 80, "#9fd3ee") + path("M540 380V232h130l16 148z", "#7c8aa5") + path("M1200 380V232h-130l-16 148z", "#7c8aa5")
    s += rect(540, 222, 130, 14, "#5fae7b", 4) + rect(1070, 222, 130, 14, "#5fae7b", 4)
    s += path("M560 340q20 -8 40 0t40 0M740 350q20 -8 40 0t40 0M900 332q20 -8 40 0t40 0", stroke="#fff", w=4)
    s += database(566, 142, 72, 66) + text(602, 116, t("Dữ liệu", "Data"), 22, weight=700, anchor="middle")
    s += rect(655, 228, 430, 16, BI, 4) + path("M662 228Q870 20 1078 228", stroke=BI, w=10)
    for x, y in [(714, 180), (766, 149), (818, 131), (870, 125), (922, 131), (974, 149), (1026, 180)]:
        s += path(f"M{x} {y}V228", stroke=BI, w=4)
    s += person(880, 228, .98, "#fff", 3, hat="hard", ra=(34, -72), la=(-34, -66))
    s += dashboard(906, 126, .46) + dashboard(748, 62, .5) + dashboard(930, 50, .42)
    s += text(1122, 88, t("Quyết định", "Decisions"), 21, weight=700, anchor="middle") + person(1135, 222, .8, "#34405a", 1) + plant(1182, 224, .7)
    banner("role-bi", BI, "BI Analyst / Developer", t(["Xây cây cầu nối dữ liệu", "với quyết định, để cả", "tổ chức cùng đi qua."], ["Builds the bridge from data", "to decisions, so the whole", "company can cross it."]),
           s, "#eef8fd", t("Kỹ sư dựng cây cầu dashboard nối vách Dữ liệu với vách Quyết định", "A builder on a dashboard bridge linking the Data cliff to the Decisions cliff"))


def banner_bie():
    s = rect(520, 0, 680, 178, "#dff1fb") + rect(520, 178, 680, 202, "#4a3b36") + rect(520, 170, 680, 14, "#5fae7b")
    s += circ(1130, 52, 26, "#ffd98a") + path("M700 78L830 22L960 78z", "#c9553d") + rect(722, 76, 216, 96, "#fff6e6")
    s += dashboard(746, 88, .6) + rect(876, 110, 42, 62, "#8a5a34", 3) + text(1060, 124, t("Dashboard 2 giây", "2-second dashboard"), 20, weight=700, anchor="middle")
    pipe = "M604 282H700V230H800V176M800 282H1010"
    s += path(pipe, stroke="#93a0b5", w=20) + path("M604 282H700V230H800V180", stroke=BIE, w=7, extra='class="flow"') + path("M1010 282H800V230", stroke=BIE, w=7, extra='class="flow"')
    s += database(556, 246, 76, 76) + database(1000, 246, 76, 76, "#00806a") + gear(770, 322, 24, "#93a0b5", "#4a3b36") + gear(820, 340, 17, "#6f7c93", "#4a3b36")
    s += person(900, 366, .95, BIE, 1, hat="hard", ra=(36, -76)) + path("M934 290l22 -24", stroke="#dfe4ec", w=8) + circ(960, 262, 9, "#dfe4ec") + circ(964, 258, 5, "#4a3b36")
    s += text(1096, 220, "pipeline · CI/CD", 20, "#f7eee8", 700, "middle")
    banner("role-bi-engineer", BIE, "BI Engineer", t(["Không ai thấy nền móng,", "nhưng cả ngôi nhà", "đứng trên đó."], ["Nobody sees the foundation,", "but the whole house", "stands on it."]),
           s, "#f3faf8", t("Dưới ngôi nhà dashboard là đường ống, kho dữ liệu và người kỹ sư giữ cho mọi thứ chạy", "Beneath a dashboard house, an engineer keeps pipes and databases running"))


def banner_ae():
    s = rect(520, 330, 680, 50, "#d8dde7") + path("M760 330V150l60 34v-34l60 34v-34l60 34V330z", "#5a6781") + rect(900, 66, 32, 110, "#5a6781")
    s += path("M916 54q-16 -14 2 -28M934 46q-12 -12 4 -24", stroke="#b9c3d3", w=7, extra='class="tw"')
    s += rect(780, 216, 140, 76, "#eef2f8", 8) + gear(820, 254, 21, AE, "#eef2f8") + gear(868, 254, 21, "#8794ad", "#eef2f8")
    s += rect(548, 300, 216, 16, "#34405a", 8) + rect(936, 300, 220, 16, "#34405a", 8)
    s += path("M560 308H752M948 308H1144", stroke="#93a0b5", w=5, extra='class="flow"')
    for x, y, r in [(584, 284, 17), (632, 280, 20), (688, 285, 15), (728, 286, 14)]:
        s += path(f"M{x-r} {y+15}l{r*.3} {-r*1.3}l{r*.9} {-r*.3}l{r*.8} {r*.9}v{r*.8}z", "#8a6f5b")
    for x in (964, 1020):
        s += path(f"M{x} 300l7 -24h28l7 24z", AE, "#b97d00", 2)
    s += text(646, 236, "raw", 24, MUTED, 700, "middle") + text(1000, 222, "trusted", 24, weight=700, anchor="middle") + check(1000, 248, 14)
    s += person(1120, 334, 1.05, AE, 0, "#5a3a22", "long", "hard", la=(-32, -70)) + group(1078, 262, .8, rect(-18, -24, 36, 48, "#a9743f", 4) + rect(-13, -17, 26, 36, "#fff", 2) + check(0, 2, 9))
    banner("role-ae", AE, "Analytics Engineer", t(["Nhà máy lọc dữ liệu:", "quặng thô đi vào,", "vàng đã kiểm định đi ra."], ["The data refinery:", "raw ore goes in,", "tested gold comes out."]),
           s, "#fffaf0", t("Nhà máy lọc biến quặng dữ liệu thô thành vàng ròng đã kiểm định", "A refinery turning raw data ore into tested gold"))


def banner_dg():
    s = rect(520, 0, 680, 380, "#efeafc") + rect(520, 330, 680, 50, "#d9cff6")
    s += path("M860 62l118 36v92q0 92 -118 134q-118 -42 -118 -134v-92z", "#fff", DG, 9) + database(820, 138, 80, 92, DG)
    s += circ(912, 236, 25, "#fff") + check(912, 236, 20)
    for x, y, lab, c in [(566, 96, t("trùng lặp", "duplicate"), "#e2574c"), (548, 176, "null", "#e2574c"), (566, 256, t("lộ PII", "PII leak"), "#e2574c")]:
        s += rect(x, y, 124, 36, "#fff", 18, f'stroke="{c}" stroke-width="3"') + text(x + 62, y + 24, lab, 18, INK, 600, "middle")
        s += path(f"M{x+130} {y+18}H736", stroke=c, w=4, extra='stroke-dasharray="6 8"')
    s += person(1080, 352, 1.25, DG, 2, la=(-36, -80)) + group(1028, 246, .9, rect(-20, -28, 42, 58, "#a9743f", 4) + rect(-14, -20, 30, 44, "#fff", 2) + check(1, 2, 10))
    banner("role-dg", DG, "Data Governance", t(["Hệ miễn dịch của data:", "khi nó hoạt động tốt,", "không ai để ý tới nó."], ["The immune system of data:", "when it works well,", "nobody notices it."]),
           s, "#f8f6fe", t("Tấm khiên bảo vệ kho dữ liệu khỏi trùng lặp, null và lộ dữ liệu cá nhân, bên cạnh là người quản trị dữ liệu cầm bảng kiểm",
                           "A shield protects a database from duplicates, nulls and personal data leaks, next to a data steward holding a checklist"))


def banner_switch():
    s = ""
    steps = ["Git", "dbt", "Modeling", "Testing", "CI/CD", "Airflow"]
    for i, n in enumerate(steps):
        x, y = 590 + i * 84, 318 - i * 32
        s += rect(x, y, 84, 380 - y, ["#257de0", "#4b87c4", "#7693a5", "#a39c80", "#cca04f", AE][i])
        s += text(x + 42, y + 28, n, 17, "#fff" if i < 1 else INK, 700, "middle")
    s += rect(1094, 126, 106, 254, AE) + path("M1120 126v-96", stroke=INK, w=5) + path("M1120 30h66l-12 17l12 17h-66z", AE, INK, 2) + text(1129, 55, "AE", 22, weight=800)
    s += rect(500, 350, 90, 30, DA) + path("M524 350v-80", stroke=INK, w=5) + path("M524 270h60l-12 16l12 16h-60z", DA) + text(532, 294, "DA", 20, "#fff", 800)
    s += person(800, 254, .95, DA, 4, ra=(34, -84), extra=rect(-33, -90, 15, 40, "#8a5a34", 6))
    s += path("M850 148q60 -60 150 -70", stroke=MUTED, w=4, extra='stroke-dasharray="4 11"') + path("M984 66l18 11l-14 15", stroke=MUTED, w=4)
    banner("role-switch", AE, "DA → AE", t(["Không phải nhảy vực,", "mà là leo cầu thang.", "Mỗi bậc là một kỹ năng."], ["Not a leap off a cliff,", "but a staircase.", "Each step is one skill."]),
           s, "#f5f8fc", t("Cầu thang sáu bậc từ DA lên AE: Git, dbt, Modeling, Testing, CI/CD, Airflow", "Six-step staircase from DA to AE: Git, dbt, Modeling, Testing, CI/CD, Airflow"))


# ---------- learning journeys ----------
JOURNEY = {
    "da": (DA, [["Excel, SQL", "Python, Power BI", "Portfolio #1"], ["Window functions", "Hypothesis testing", "Storytelling"], ["Regression", "A/B testing", "Product analytics"], ["Causal inference", "ML basics, dbt", "Metric framework"]]),
    "bi": (BI, [["SQL, Power BI", "Star schema", "Portfolio #1"], ["DAX, SCD", "Row-level security", "Dashboard UX"], ["Semantic layer", "CI/CD cho BI|CI/CD for BI", "Cloud DW"], ["BI governance", "Self-service BI", "AI + BI"]]),
    "bi-engineer": (BIE, [["SQL, Python", "Kimball, Cloud", "Portfolio #1"], ["dbt, Airflow", "Data quality", "CI/CD"], ["Semantic layer", "Lineage, catalog", "Performance"], ["Lakehouse", "Cost engineering", "Real-time BI"]]),
    "dg": (DG, [["SQL, DAMA-DMBOK", "Glossary, metadata", "Portfolio #1"], ["Data quality rules", "Catalog, lineage", "Phân loại PII|PII classification"], ["Policy, RACI", "DPIA, MDM", "Data contracts"], ["Operating model", "AI governance", "DCAM, audit"]]),
    "ae": (AE, [["SQL, Git", "Star schema, dbt", "Portfolio #1"], ["Incremental, macros", "SCD, snapshots", "CI/CD"], ["Data Vault 2.0", "Semantic layer", "Airflow / Dagster"], ["Architecture", "Data mesh", "AI-ready models"]]),
}


def journey(role):
    c, phases = JOURNEY[role]
    b = heading(t("Hành trình bốn chặng", "A four-stage journey"), t("Mỗi người một nhịp, đây là bản đồ chứ không phải deadline", "Everyone moves at their own pace: this is a map, not a deadline"))
    road = "M0 292C120 300 200 262 330 268S520 274 620 252S800 236 900 214S1100 190 1200 158"
    b += path(road + "V526H0z", "#edf3ee")
    b += path(road, stroke="#4b556b", w=30) + path(road, stroke="#fff", w=3, extra='stroke-dasharray="14 14"')
    when = t(["0–6 tháng", "6–12 tháng", "12–24 tháng", "24+ tháng"], ["0–6 months", "6–12 months", "12–24 months", "24+ months"])
    lv = ["Intern → Fresher", "Fresher → Junior", "Junior → Mid", "Mid → Senior"]
    for i, y in enumerate([278, 262, 226, 186]):
        x = 156 + i * 296
        b += person(x - 26, y, .62 + i * .07, c, {"da": 4, "bi": 3, "bi-engineer": 1, "dg": 2, "ae": 0}[role], style="long" if role in ("bi", "ae") else "short")
        b += circ(x + 34, y, 21, c, 'stroke="#fff" stroke-width="4"') + text(x + 34, y + 7, str(i + 1), 21, on(c), 800, "middle")
        cx = 24 + i * 292
        b += card(cx, 318, 276, 186, c) + text(cx + 22, 360, lv[i], 22, weight=700) + text(cx + 22, 388, when[i], 19, MUTED)
        for j, item in enumerate(phases[i]):
            item = t(item.split("|")[0], item.split("|")[-1])
            b += circ(cx + 28, 414 + j * 30, 4, c) + text(cx + 42, 421 + j * 30, item, 20)
    svg(f"journey-{role}", 526, t("Bốn giai đoạn học từ Intern tới Senior và kỹ năng chính mỗi giai đoạn", "Four learning stages from Intern to Senior with the key skills of each"), b)


def journey_switch():
    b = heading(t("12 tháng, 6 trạm dừng", "12 months, 6 stops"), t("Hành trang mang theo: SQL, hiểu business, hiểu người dùng", "Already in your backpack: SQL, business sense, user empathy"))
    road = "M0 236C150 250 250 180 400 200S650 250 800 206S1050 180 1200 200"
    b += path(road, stroke="#4b556b", w=28) + path(road, stroke="#fff", w=3, extra='stroke-dasharray="14 14"')
    data = [("1–2", "Git", ["Branch, PR", "sqlfluff"]), ("3–4", "dbt Core", ["Models, refs", "Incremental"]), ("5–6", "Modeling", ["Kimball", "SCD 1 & 2"]),
            ("7–8", "Testing", ["dbt tests", "Docs"]), ("9–10", "CI/CD", ["Slim CI", "Pre-commit"]), ("11–12", "Production", ["Airflow", "MetricFlow"])]
    ramp = ["#257de0", "#4b87c4", "#7693a5", "#a39c80", "#cca04f", AE]
    for i, ((m, n, items), y) in enumerate(zip(data, [226, 198, 212, 220, 194, 192])):
        x = 22 + i * 195
        b += circ(x + 91, y, 21, ramp[i], 'stroke="#fff" stroke-width="4"') + text(x + 91, y + 7, str(i + 1), 21, INK if i else "#fff", 800, "middle")
        b += card(x, 270, 182, 166, ramp[i]) + text(x + 18, 310, t("Tháng ", "Month ") + m, 18, MUTED) + text(x + 18, 340, n, 23, weight=700) + lines(x + 18, 374, items, 20, 29)
    b += person(48, 222, .72, DA, 4, extra=rect(-33, -90, 15, 40, "#8a5a34", 6)) + person(1158, 190, .78, AE, 4)
    svg("journey-switch", 458, t("Lộ trình 12 tháng từ DA sang AE: Git, dbt Core, Modeling, Testing, CI/CD, Production", "12-month route from DA to AE: Git, dbt Core, Modeling, Testing, CI/CD, Production"), b)


# ---------- charts (million VND per month, same numbers as the tables) ----------
SALARY = {
    "da": (DA, [(3, 7), (8, 15), (12, 22), (20, 40), (28, 55), (50, 100)], "Lead/Principal"),
    "bi": (BI, [(3, 7), (8, 15), (13, 25), (22, 45), (40, 75), (55, 110)], "Lead/Manager"),
    "bi-engineer": (BIE, [(4, 8), (10, 18), (15, 28), (25, 50), (45, 85), (60, 120)], "Lead/Principal"),
    "dg": (DG, [(3, 7), (9, 15), (14, 25), (22, 45), (35, 65), (50, 90)], "Lead/Manager"),
    "ae": (AE, [(4, 8), (10, 18), (15, 30), (28, 55), (45, 90), (65, 130)], "Staff/Principal"),
}


def range_chart(name, title, sub, rows, top, ticks, alt, step=54, legend=""):
    """rows: (label, low, high, color, open_ended). Floating bars on one shared axis."""
    x0, x1, y0 = 230, 1060, 150
    sx = lambda v: round(x0 + (x1 - x0) * v / top, 1)
    bottom = y0 + step * len(rows)
    b = heading(title, sub) + legend
    for v in range(0, top + 1, ticks):
        b += path(f"M{sx(v)} {y0-14}V{bottom}", stroke="#e8ecf2", w=1.5) + text(sx(v), bottom + 28, str(v), 18, MUTED, anchor="middle")
    for i, (lab, lo, hi, c, open_) in enumerate(rows):
        y = y0 + i * step
        b += text(x0 - 22, y + 21, lab, 21, weight=600, anchor="end") + rect(sx(lo), y + 2, round(sx(hi) - sx(lo), 1), 24, c, 4)
        b += text(sx(hi) + 12, y + 21, f"{lo}–{hi}{'+' if open_ else ''}", 20, weight=700)
    b += text(x1, bottom + 56, t("triệu VND/tháng · ước tính 2025–2026", "million VND/month · 2025–2026 estimates"), 18, MUTED, anchor="end")
    svg(name, bottom + 78, alt, b)


def salary_levels(role):
    c, vals, last = SALARY[role]
    names = ["Intern", "Fresher", "Junior", "Mid", "Senior", last]
    range_chart(f"salary-{role}", t("Lương theo level", "Salary by level"), t("Khoảng lương rộng dần khi bạn lên cao", "The range widens as you move up"),
                [(n, lo, hi, c, n == last) for n, (lo, hi) in zip(names, vals)], 140, 20,
                t("Biểu đồ khoảng lương theo level, ", "Salary range by level, ") + ", ".join(f"{n} {lo}-{hi}" for n, (lo, hi) in zip(names, vals)))


def salary_mid():
    rows = [("DA", 20, 40, DA), ("BI", 22, 45, BI), ("DG", 22, 45, DG), ("BI Engineer", 25, 50, BIE), ("AE", 28, 55, AE)]
    range_chart("salary-mid", t("Lương level Mid giữa các vai trò", "Mid-level salary across roles"), t("AE có khoảng cao nhất, nhưng các vai trò chồng lấn nhiều", "AE has the highest range, but the roles overlap a lot"),
                [(*r, False) for r in rows], 60, 10, t("Biểu đồ khoảng lương Mid: ", "Mid-level salary ranges: ") + ", ".join(f"{r[0]} {r[1]}-{r[2]}" for r in rows))


def salary_switch():
    rows = []
    for i, n in ((2, "Junior"), (3, "Mid"), (4, "Senior")):
        rows += [(f"{n} · DA", *SALARY["da"][1][i], DA, False), (f"{n} · AE", *SALARY["ae"][1][i], AE, False)]
    lg = rect(930, 42, 20, 20, DA, 4) + text(958, 60, "DA", 20) + rect(1020, 42, 20, 20, AE, 4) + text(1048, 60, "AE", 20)
    range_chart("salary-switch", t("DA và AE, cùng level", "DA vs AE at the same level"), t("AE cao hơn ở mọi level, khoảng lương vẫn chồng lên nhau", "AE pays more at every level, though the ranges overlap"),
                rows, 100, 20, t("So sánh khoảng lương DA và AE: ", "DA vs AE salary ranges: ") + ", ".join(f"{r[0]} {r[1]}-{r[2]}" for r in rows), 46, lg)


def before_after():
    b = rect(0, 0, 600, 480, "#f8ecea") + rect(600, 0, 600, 480, "#eaf6ef") + rect(0, 408, 600, 72, "#e9d3cf") + rect(600, 408, 600, 72, "#cfe8d8")
    b += text(40, 60, t("Trước: DA", "Before: DA"), 32, weight=800) + text(40, 94, t("Ba người, ba con số doanh thu", "Three people, three revenue numbers"), 21, MUTED)
    b += text(640, 60, t("Sau: AE", "After: AE"), 32, weight=800) + text(640, 94, t("Một nguồn sự thật, được test mỗi ngày", "One source of truth, tested every day"), 21, MUTED)
    for x, y, r, n in [(56, 142, -9, "final.sql"), (222, 126, 6, "final_v2.sql"), (404, 146, -5, "REAL_final.sql"), (66, 236, 7, "copy(3).sql"), (420, 244, 8, "old_logic.sql")]:
        b += f'<g transform="rotate({r} {x+70} {y+30})">' + rect(x, y, 152, 62, "#fff", 5, 'stroke="#d9b9b4" stroke-width="2"') + text(x + 76, y + 38, n, 16, anchor="middle", extra='font-family="monospace"') + "</g>"
    b += rect(180, 346, 250, 14, "#a9743f", 4) + rect(198, 360, 10, 62, "#8a5a34") + rect(402, 360, 10, 62, "#8a5a34")
    b += person(304, 408, 1.3, DA, 4, la=(-24, -116), ra=(24, -116), legs=False, sad=True) + rect(180, 346, 250, 14, "#a9743f", 4) + rect(336, 300, 74, 46, "#232c42", 5)
    b += text(304, 216, "?!", 36, "#b92c2d", 800, "middle", 'class="tw"')
    for i, v in enumerate(["98", "102", "117"]):
        b += rect(60 + i * 172, 424, 136, 40, "#fff", 20) + text(128 + i * 172, 451, v + t(" tỷ?", "B?"), 20, "#b92c2d", 700, "middle")
    b += path("M660 184H1140", stroke="#b9cfc2", w=18) + path("M660 184H1140", stroke="#0a8f1e", w=6, extra='class="flow"')
    for i, n in enumerate(["staging", "marts", "tests", "deploy"]):
        x = 640 + i * 136
        b += rect(x, 150, 116, 68, "#fff", 10, 'stroke="#9fc9ae" stroke-width="2"') + text(x + 58, 191, n, 20, weight=700, anchor="middle") + check(x + 104, 150, 14)
    b += path("M890 218V268", stroke="#9fc9ae", w=6) + dashboard(806, 268, .92, AE)
    b += person(1060, 420, 1.3, AE, 4, la=(-46, -88)) + plant(712, 420, 1.3)
    b += rect(780, 424, 220, 40, "#fff", 20) + text(890, 451, t("102 tỷ, đã test", "102B, tested"), 20, "#006c10", 700, "middle") + path("M600 0V480", stroke="#fff", w=8)
    svg("before-after", 480, t("Trước: file SQL rải rác và ba con số khác nhau. Sau: pipeline có test và một con số chung", "Before: scattered SQL files and three different numbers. After: a tested pipeline and one shared number"), b)


def main():
    global LANG
    for LANG in ("vi", "en"):
        for draw in (hero, restaurant, decision, spectrum, techmap, banner_da, banner_bi, banner_bie, banner_dg, banner_ae, banner_switch,
                     journey_switch, salary_mid, salary_switch, before_after):
            draw()
        for role in JOURNEY:
            journey(role)
            salary_levels(role)
    print(f"Wrote {sum(len(list((ROOT / l).glob('*.svg'))) for l in ('vi', 'en'))} files to {ROOT}")


if __name__ == "__main__":
    main()
