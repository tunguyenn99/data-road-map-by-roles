# 🗺️ Data Career Roadmaps / Lộ trình Nghề nghiệp ngành Dữ liệu

<p align="center">
  <a href="./roadmap_viet/README.md"><img src="https://img.shields.io/badge/Ngôn_ngữ-Tiếng_Việt-blue?style=for-the-badge" alt="Tiếng Việt"></a>
  <a href="./roadmap_eng/README.md"><img src="https://img.shields.io/badge/Language-English-red?style=for-the-badge" alt="English"></a>
</p>

---

## 🇻🇳 Tiếng Việt (Vietnamese)

## 🗺️ Data Career Roadmaps — Mục lục

> *Nếu bạn đang đọc trang này, có thể bạn đang ở một trong những ngã rẽ sau: vừa tốt nghiệp và tự hỏi "data career bắt đầu từ đâu?", đang làm DA nhưng muốn growth mạnh hơn, hoặc đang ở ngành khác mà nghe nói "data is the new oil" quá nhiều lần. Dù bạn ở đâu — bạn đến đúng chỗ rồi. Bộ roadmaps này không phải lý thuyết suông — mà là bản đồ thực tế, viết từ góc nhìn của người đã đi qua và đang đi cùng bạn.*

### Tổng quan

Bộ 6 Career Roadmaps cho các vai trò trong Data team, thiết kế với 5 levels:
**Intern → Fresher → Junior → Mid → Senior**

Mỗi roadmap bao gồm:

- Tổng quan vai trò & responsibilities
- Skill matrix theo level (Technical + Soft skills)
- Learning path chi tiết theo phase
- Resources verified (courses, books, certifications, communities)
- Portfolio projects gợi ý
- Interview prep
- Salary benchmark (VN market 2025-2026)
- Career progression paths
- **Day-in-the-Life stories** (theo level: Intern → Senior)
- **Vietnam Job Market Analysis** (companies, JD mẫu, hiring trends)
- **Learning Schedule Templates** (part-time 2h/ngày & full-time intensive)

---

### 📚 Danh sách Roadmaps

Mỗi role trong data giống như một nghề thủ công riêng — cùng làm việc với dữ liệu, nhưng góc nhìn, công cụ, và "sản phẩm cuối" hoàn toàn khác nhau. DA giống thám tử tìm insight ẩn trong data. BI Developer là kiến trúc sư hệ thống thông tin cho cả tổ chức. BI Engineer là người xây nền móng phía sau mỗi dashboard đẹp. Data Governance là "hệ miễn dịch" giữ cho data organization khỏe mạnh. Analytics Engineer là nhà máy lọc — biến quặng thô thành vàng ròng, có quy trình, có kiểm định.

| # | Role | File | Mô tả |
|---|---|---|---|
| 1 | **Data Analyst (DA)** | [ROADMAP-DA.md](./roadmap_viet/ROADMAP-DA.md) | Phân tích dữ liệu, insight, storytelling — thám tử của thế giới data |
| 2 | **Business Intelligence (BI)** | [ROADMAP-BI.md](./roadmap_viet/ROADMAP-BI.md) | Dashboard, reporting systems, visualization — kiến trúc sư thông tin |
| 3 | **BI Engineer** | [ROADMAP-BI-ENGINEER.md](./roadmap_viet/ROADMAP-BI-ENGINEER.md) | BI infrastructure, pipelines, data warehouse — người xây nền móng |
| 4 | **Data Governance (DG)** | [ROADMAP-DG.md](./roadmap_viet/ROADMAP-DG.md) | Policies, quality, compliance, catalog — hệ miễn dịch của data org |
| 5 | **Analytics Engineer (AE)** | [ROADMAP-AE.md](./roadmap_viet/ROADMAP-AE.md) | dbt, transformation layer, data modeling — nhà máy lọc dữ liệu |
| 6 | **Switch: DA → AE** | [ROADMAP-SWITCH-DA-TO-AE.md](./roadmap_viet/ROADMAP-SWITCH-DA-TO-AE.md) | Transition guide, timeline, portfolio — con đường tự nhiên nhất |

---

### 🔀 So sánh nhanh các roles

Hãy tưởng tượng data team như một nhà hàng: DA là người nếm thử và review món ăn (insight), BI Developer là người bày trí và serve (dashboard), BI Engineer là đầu bếp phụ chuẩn bị nguyên liệu sạch (pipeline), AE là người chuẩn hóa công thức nấu (transformation), và DG là người đảm bảo vệ sinh an toàn thực phẩm (governance). Mỗi role thiếu một thì nhà hàng không thể vận hành.

#### Technical Focus

```text
                    Business ◄─────────────────────────────► Engineering
                         │                                       │
               DA ───────┼──── BI ──── DG ──── AE ──── BI Eng ──┤
                         │                                       │
             Insight      │    Report   Policy  Transform  Infra  │
```

#### Skill Overlap

| Skill | DA | BI | BI Eng | DG | AE |
|---|:---:|:---:|:---:|:---:|:---:|
| SQL | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐ |
| Python | ⭐⭐ | ⭐ | ⭐⭐⭐ | ⭐ | ⭐⭐ |
| Statistics | ⭐⭐⭐ | ⭐ | ⭐ | ⭐ | ⭐ |
| BI Tools | ⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ | ⭐ | ⭐ |
| Data Modeling | ⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐ |
| dbt | - | - | ⭐⭐⭐ | ⭐ | ⭐⭐⭐⭐ |
| Git/CI/CD | ⭐ | ⭐ | ⭐⭐⭐ | ⭐ | ⭐⭐⭐ |
| Cloud DW | ⭐ | ⭐ | ⭐⭐⭐ | ⭐ | ⭐⭐⭐ |
| Policy/Compliance | - | ⭐ | ⭐ | ⭐⭐⭐⭐ | ⭐ |
| Business Acumen | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐ | ⭐⭐ |

#### Salary Ranges (Mid level, VND/tháng)

| Role | Range | Demand trend |
|---|---|---|
| DA | 20-40tr | Stable, high supply |
| BI | 22-45tr | Stable, moderate supply |
| BI Engineer | 25-50tr | Growing fast |
| DG | 22-45tr | Growing (regulation-driven) |
| AE | 28-55tr | Highest growth, lowest supply |

---

### 🎯 Chọn role nào?

Nếu bạn đang phân vân — đừng lo, đó là bình thường. Không ai bắt đầu career bằng cách biết chính xác mình muốn gì. Flowchart dưới đây giúp bạn nhìn rõ hơn thiên hướng của mình. Nhưng nhớ: career paths không linear — nhiều người bắt đầu DA, rẽ sang AE, rồi quay lại BI. Quan trọng là bạn bắt đầu đi.

#### Flowchart quyết định

```text
Bạn thích gì nhất?
│
├── "Tìm insight, kể story bằng data"
│   └── → Data Analyst
│
├── "Xây dashboard đẹp, serve cả company"
│   └── → BI Analyst/Developer
│
├── "Build hệ thống data pipeline + BI"
│   └── → BI Engineer
│
├── "Đảm bảo data đúng, an toàn, tuân thủ"
│   └── → Data Governance
│
├── "Write code biến raw → trusted data, apply SWE practices"
│   └── → Analytics Engineer
│
└── "Đang là DA, muốn upskill + salary growth"
    └── → Switch DA → AE
```

---

### 📅 Last Updated

June 2026

---

### 📝 Notes

- Salary benchmarks dựa trên market VN (HCM/HN), khảo sát từ TopDev, ITViec, LinkedIn, Glassdoor
- Resources links verified tại thời điểm viết (June 2026)
- Career paths không linear — có thể combine skills từ nhiều roles
- Context đã được thêm vào các roadmap relevant (DG, AE)

---

> *Dù bạn chọn con đường nào — nhớ rằng mọi senior đều từng là fresher lo lắng. Mọi expert đều từng Google "what is LEFT JOIN." Bạn không cần giỏi sẵn — bạn chỉ cần bắt đầu và không dừng lại. Data career tại Việt Nam đang ở thời điểm vàng: demand tăng, salary tăng, cơ hội remote tăng. Hãy tận dụng momentum này. Chúc bạn tìm được con đường phù hợp, và enjoy hành trình.*

---

## 🇬🇧 English

## 🗺️ Data Career Roadmaps — Table of Contents

> *If you are reading this page, you might be at one of these crossroads: a recent graduate wondering "where does a data career start?", a current DA looking for stronger growth, or transitioning from another field after hearing "data is the new oil" one too many times. Wherever you are — you've come to the right place. This set of roadmaps is not just empty theory — it is a practical guide written from the perspective of someone who has walked the path and is walking it with you.*

### Overview

A set of 6 Career Roadmaps for key roles in a Data team, designed across 5 levels:
**Intern → Fresher → Junior → Mid → Senior**

Each roadmap includes:

- Role overview & responsibilities
- Skill matrix by level (Technical + Soft skills)
- Detailed learning path by phase
- Verified resources (courses, books, certifications, communities)
- Suggested portfolio projects
- Interview preparation
- Salary benchmark (Vietnam market 2025-2026)
- Career progression paths
- **Day-in-the-Life stories** (by level: Intern → Senior)
- **Vietnam Job Market Analysis** (companies, sample JDs, hiring trends)
- **Learning Schedule Templates** (part-time 2h/day & full-time intensive)

---

### 📚 List of Roadmaps

Each role in data is like its own craft — working with the same data, but the perspectives, tools, and "end products" are completely different. A DA is like a detective finding hidden insights in data. A BI Developer is an information systems architect for the entire organization. A BI Engineer is the one building the foundation behind every beautiful dashboard. Data Governance is the "immune system" keeping the data organization healthy. An Analytics Engineer is the refinery — turning raw ore into pure gold, with standardized processes and quality control.

| # | Role | File | Description |
|---|---|---|---|
| 1 | **Data Analyst (DA)** | [ROADMAP-DA.md](./roadmap_eng/ROADMAP-DA.md) | Data analysis, insights, storytelling — the detective of the data world |
| 2 | **Business Intelligence (BI)** | [ROADMAP-BI.md](./roadmap_eng/ROADMAP-BI.md) | Dashboards, reporting systems, visualization — the information architect |
| 3 | **BI Engineer** | [ROADMAP-BI-ENGINEER.md](./roadmap_eng/ROADMAP-BI-ENGINEER.md) | BI infrastructure, pipelines, data warehouse — the foundation builder |
| 4 | **Data Governance (DG)** | [ROADMAP-DG.md](./roadmap_eng/ROADMAP-DG.md) | Policies, quality, compliance, catalog — the immune system of the data org |
| 5 | **Analytics Engineer (AE)** | [ROADMAP-AE.md](./roadmap_eng/ROADMAP-AE.md) | dbt, transformation layer, data modeling — the data refinery |
| 6 | **Switch: DA → AE** | [ROADMAP-SWITCH-DA-TO-AE.md](./roadmap_eng/ROADMAP-SWITCH-DA-TO-AE.md) | Transition guide, timeline, portfolio — the most natural path |

---

### 🔀 Role Quick Comparison

Imagine the data team as a restaurant: the DA is the one tasting and reviewing the dishes (insights), the BI Developer is the one arranging and serving them (dashboards), the BI Engineer is the prep cook preparing clean ingredients (pipelines), the AE is the one standardizing the recipes (transformation), and the DG is the inspector ensuring food safety and hygiene (governance). If any role is missing, the restaurant cannot function.

#### Technical Focus

```text
                    Business ◄─────────────────────────────► Engineering
                         │                                       │
               DA ───────┼──── BI ──── DG ──── AE ──── BI Eng ──┤
                         │                                       │
             Insight      │    Report   Policy  Transform  Infra  │
```

#### Skill Overlap

| Skill | DA | BI | BI Eng | DG | AE |
|---|:---:|:---:|:---:|:---:|:---:|
| SQL | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐ |
| Python | ⭐⭐ | ⭐ | ⭐⭐⭐ | ⭐ | ⭐⭐ |
| Statistics | ⭐⭐⭐ | ⭐ | ⭐ | ⭐ | ⭐ |
| BI Tools | ⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ | ⭐ | ⭐ |
| Data Modeling | ⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐ |
| dbt | - | - | ⭐⭐⭐ | ⭐ | ⭐⭐⭐⭐ |
| Git/CI/CD | ⭐ | ⭐ | ⭐⭐⭐ | ⭐ | ⭐⭐⭐ |
| Cloud DW | ⭐ | ⭐ | ⭐⭐⭐ | ⭐ | ⭐⭐⭐ |
| Policy/Compliance | - | ⭐ | ⭐ | ⭐⭐⭐⭐ | ⭐ |
| Business Acumen | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐ | ⭐⭐ |

#### Salary Ranges (Mid level, VND/month)

| Role | Range | Demand trend |
|---|---|---|
| DA | 20-40M | Stable, high supply |
| BI | 22-45M | Stable, moderate supply |
| BI Engineer | 25-50M | Growing fast |
| DG | 22-45M | Growing (regulation-driven) |
| AE | 28-55M | Highest growth, lowest supply |

---

### 🎯 Which role to choose?

If you are hesitant — don't worry, that's completely normal. No one starts their career knowing exactly what they want. The flowchart below helps you see your inclinations more clearly. But remember: career paths are not linear — many people start as a DA, transition to an AE, and then return to BI. The important thing is that you start moving.

#### Decision Flowchart

```text
What do you enjoy the most?
│
├── "Finding insights, telling stories with data"
│   └── → Data Analyst
│
├── "Building beautiful dashboards, serving the whole company"
│   └── → BI Analyst/Developer
│
├── "Building data pipeline infrastructure + BI"
│   └── → BI Engineer
│
├── "Ensuring data accuracy, security, and compliance"
│   └── → Data Governance
│
├── "Writing code to transform raw → trusted data, applying SWE practices"
│   └── → Analytics Engineer
│
└── "Currently a DA, looking to upskill + salary growth"
    └── → Switch DA → AE
```

---

### 📅 Last Updated

June 2026

---

### 📝 Notes

- Salary benchmarks are based on the Vietnam market (HCM/HN), surveyed from TopDev, ITViec, LinkedIn, Glassdoor
- Resource links verified at the time of writing (June 2026)
- Career paths are not linear — you can combine skills from multiple roles
- Context has been added to relevant roadmaps (DG, AE)

---

> *Whichever path you choose — remember that every senior was once an anxious fresher. Every expert once Googled "what is LEFT JOIN." You don't need to be good to start — you just need to start and not stop. The data career market in Vietnam is at a golden moment: demand is rising, salaries are rising, and remote opportunities are growing. Take advantage of this momentum. Wish you find the right path, and enjoy the journey.*
