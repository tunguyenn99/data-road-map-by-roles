# 🗺️ Data Career Roadmaps: Lộ trình Nghề nghiệp ngành Dữ liệu

<p align="center">
  <img src="./assets/vi/hero.svg" alt="Con đường sự nghiệp data qua năm chặng từ Intern tới Senior" width="100%">
</p>

<p align="center">
  <a href="./README.md"><img src="https://img.shields.io/badge/Ngôn_ngữ-Tiếng_Việt-blue?style=for-the-badge" alt="Tiếng Việt"></a>
  <a href="./README.en.md"><img src="https://img.shields.io/badge/Language-English-red?style=for-the-badge" alt="English"></a>
</p>

> *Nếu bạn đang đọc trang này, có thể bạn đang ở một trong những ngã rẽ sau: vừa tốt nghiệp và tự hỏi "data career bắt đầu từ đâu?", đang làm DA nhưng muốn growth mạnh hơn, hoặc đang ở ngành khác mà nghe nói "data is the new oil" quá nhiều lần. Dù bạn ở đâu — bạn đến đúng chỗ rồi. Bộ roadmaps này không phải lý thuyết suông — mà là bản đồ thực tế, viết từ góc nhìn của người đã đi qua và đang đi cùng bạn.*

<!-- -->

> 💬 **Góc nhìn cá nhân:** Nội dung ở đây dựa trên kinh nghiệm và góc nhìn của bản thân mình, không đại diện cho tất cả mọi quan điểm. Nếu thấy lệch so với góc nhìn của bạn thì vui lòng bỏ qua nhé, haha 😄

## Tổng quan

Bộ 5 Career Roadmaps (Data Governance sắp có) cho các vai trò trong Data team, thiết kế với 5 levels:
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

## 📚 Danh sách Roadmaps

Mỗi role trong data giống như một nghề thủ công riêng — cùng làm việc với dữ liệu, nhưng góc nhìn, công cụ, và "sản phẩm cuối" hoàn toàn khác nhau. DA giống thám tử tìm insight ẩn trong data. BI Developer là kiến trúc sư hệ thống thông tin cho cả tổ chức. BI Engineer là người xây nền móng phía sau mỗi dashboard đẹp. Data Governance là "hệ miễn dịch" giữ cho data organization khỏe mạnh. Analytics Engineer là nhà máy lọc — biến quặng thô thành vàng ròng, có quy trình, có kiểm định.

| # | Role | File | Mô tả |
|---|---|---|---|
| 1 | **Data Analyst (DA)** | [ROADMAP-DA.md](./roadmap_viet/ROADMAP-DA.md) | Phân tích dữ liệu, insight, storytelling — thám tử của thế giới data |
| 2 | **Business Intelligence (BI)** | [ROADMAP-BI.md](./roadmap_viet/ROADMAP-BI.md) | Dashboard, reporting systems, visualization — kiến trúc sư thông tin |
| 3 | **BI Engineer** | [ROADMAP-BI-ENGINEER.md](./roadmap_viet/ROADMAP-BI-ENGINEER.md) | BI infrastructure, pipelines, data warehouse — người xây nền móng |
| 4 | **Data Governance (DG)** | *Sắp có* | Policies, quality, compliance, catalog — hệ miễn dịch của data org |
| 5 | **Analytics Engineer (AE)** | [ROADMAP-AE.md](./roadmap_viet/ROADMAP-AE.md) | dbt, transformation layer, data modeling — nhà máy lọc dữ liệu |
| 6 | **Switch: DA → AE** | [ROADMAP-SWITCH-DA-TO-AE.md](./roadmap_viet/ROADMAP-SWITCH-DA-TO-AE.md) | Transition guide, timeline, portfolio — con đường tự nhiên nhất |

---

## 🔀 So sánh nhanh các roles

Hãy tưởng tượng data team như một nhà hàng: DA là người nếm thử và review món ăn (insight), BI Developer là người bày trí và serve (dashboard), BI Engineer là đầu bếp phụ chuẩn bị nguyên liệu sạch (pipeline), AE là người chuẩn hóa công thức nấu (transformation), và DG là người đảm bảo vệ sinh an toàn thực phẩm (governance). Mỗi role thiếu một thì nhà hàng không thể vận hành.

<p align="center">
  <img src="./assets/vi/restaurant.svg" alt="Data team như một nhà hàng: năm vai trò, năm công việc" width="100%">
</p>

### Technical Focus

<p align="center">
  <img src="./assets/vi/role-spectrum.svg" alt="Vị trí các vai trò trên trục Business tới Engineering" width="100%">
</p>

<details>
<summary>Xem dạng văn bản</summary>

```text
                    Business ◄─────────────────────────────► Engineering
                         │                                       │
               DA ───────┼──── BI ──── DG ──── AE ──── BI Eng ──┤
                         │                                       │
             Insight      │    Report   Policy  Transform  Infra  │
```

</details>

### Skill Overlap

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

### Salary Ranges (Mid level, VND/tháng)

<p align="center">
  <img src="./assets/vi/salary-mid.svg" alt="Khoảng lương level Mid của từng vai trò" width="100%">
</p>

| Role | Range | Trần trung vị trong tin tuyển 2026 | Demand trend |
|---|---|---|---|
| DA | 20-40tr | 30tr (gộp DA + BI) | Stable, high supply |
| BI | 22-45tr | 30tr (gộp DA + BI) | Stable, moderate supply |
| BI Engineer | 25-50tr | 40tr (gộp DE + AE + BI Engineer) | Growing |
| DG | 22-45tr | Chưa tính | Growing (regulation-driven), ưu tiên người có kinh nghiệm |
| AE | 28-55tr | 40tr (gộp DE + AE + BI Engineer) | Ít ứng viên đủ kỹ năng |

---

## 🎯 Chọn role nào?

Nếu bạn đang phân vân — đừng lo, đó là bình thường. Không ai bắt đầu career bằng cách biết chính xác mình muốn gì. Flowchart dưới đây giúp bạn nhìn rõ hơn thiên hướng của mình. Nhưng nhớ: career paths không linear — nhiều người bắt đầu DA, rẽ sang AE, rồi quay lại BI. Quan trọng là bạn bắt đầu đi.

### Flowchart quyết định

<p align="center">
  <img src="./assets/vi/choose-your-path.svg" alt="Cột biển chỉ đường: chọn vai trò theo điều bạn thích" width="100%">
</p>

<details>
<summary>Xem dạng văn bản</summary>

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

</details>

---

## 📈 Thị trường 2026: số liệu từ 7.140 tin tuyển dụng

Mình tự thu thập tin tuyển Data/AI tại Việt Nam từ tháng 3/2026 đến 1/1/2027 rồi đếm xem nhà tuyển dụng cần gì. Các roadmap đã được đối chiếu với số liệu này.

<p align="center">
  <a href="./research/README.md"><img src="./research/images/vi/05-roadmap-skills.svg" alt="Top kỹ năng trong tin tuyển DA, BI, BI Engineer và Analytics Engineer" width="100%"></a>
</p>

- **Cửa vào hẹp:** chỉ khoảng 14% tin nhận Intern, Fresher hoặc Junior. Data Analyst rộng nhất, 20%
- **Nhãn "Fresher" không đáng tin:** 82% tin gắn nhãn này lại đòi từ 2 năm kinh nghiệm
- **SQL có ở 76–93% tin** của DA, BI, BI Engineer, AE và Data Engineer

👉 Xem [báo cáo đầy đủ với 13 biểu đồ](./research/README.md)

---

## 🛠️ Tech stack: học công cụ nào?

Mỗi công cụ có một guide riêng từ cơ bản tới nâng cao: [techstack/README.md](./techstack/README.md)

<p align="center">
  <img src="./assets/vi/techstack-map.svg" alt="Bản đồ tech stack theo luồng dữ liệu" width="100%">
</p>

<p align="center">
  <a href="./techstack/fundamentals/SQL.md"><img src="./assets/logos/postgresql.svg" alt="SQL" height="36"></a>&nbsp;
  <a href="./techstack/fundamentals/PYTHON.md"><img src="./assets/logos/python.svg" alt="Python" height="36"></a>&nbsp;
  <a href="./techstack/fundamentals/GIT.md"><img src="./assets/logos/git.svg" alt="Git" height="36"></a>&nbsp;
  <a href="./techstack/transformation/DBT.md"><img src="./assets/logos/dbt.svg" alt="dbt" height="36"></a>&nbsp;
  <a href="./techstack/orchestration/AIRFLOW.md"><img src="./assets/logos/airflow.svg" alt="Apache Airflow" height="36"></a>&nbsp;
  <a href="./techstack/orchestration/DAGSTER.md"><img src="./assets/logos/dagster.png" alt="Dagster" height="36"></a>&nbsp;
  <a href="./techstack/orchestration/MAGE.md"><img src="./assets/logos/mage.png" alt="Mage" height="36"></a>&nbsp;
  <a href="./techstack/orchestration/KESTRA.md"><img src="./assets/logos/kestra.svg" alt="Kestra" height="36"></a>&nbsp;
  <a href="./techstack/ingestion/AIRBYTE.md"><img src="./assets/logos/airbyte.png" alt="Airbyte" height="36"></a>&nbsp;
  <a href="./techstack/ingestion/FIVETRAN.md"><img src="./assets/logos/fivetran.jpg" alt="Fivetran" height="36"></a>&nbsp;
  <a href="./techstack/ingestion/DLT.md"><img src="./assets/logos/dlt.png" alt="dlt" height="36"></a>&nbsp;
  <a href="./techstack/storage/MONGODB.md"><img src="./assets/logos/mongodb.svg" alt="MongoDB" height="36"></a>&nbsp;
  <a href="./techstack/ingestion/GA4.md"><img src="./assets/logos/google-analytics.svg" alt="Google Analytics 4" height="36"></a>&nbsp;
  <a href="./techstack/ingestion/SCRAPING.md"><img src="./assets/logos/selenium.svg" alt="Selenium" height="36"></a>&nbsp;
  <a href="./techstack/storage/BIGQUERY.md"><img src="./assets/logos/bigquery.svg" alt="BigQuery" height="36"></a>&nbsp;
  <a href="./techstack/storage/REDSHIFT.md"><img src="./assets/logos/redshift.svg" alt="Amazon Redshift" height="36"></a>&nbsp;
  <a href="./techstack/storage/CLOUD-DW.md"><img src="./assets/logos/snowflake.svg" alt="Snowflake" height="36"></a>&nbsp;
  <a href="./techstack/bi-tools/POWERBI.md"><img src="./assets/logos/powerbi.svg" alt="Power BI" height="36"></a>&nbsp;
  <a href="./techstack/bi-tools/TABLEAU.md"><img src="./assets/logos/tableau.svg" alt="Tableau" height="36"></a>&nbsp;
  <a href="./techstack/bi-tools/LOOKER-STUDIO.md"><img src="./assets/logos/looker.svg" alt="Data Studio" height="36"></a>&nbsp;
  <a href="./techstack/bi-tools/METABASE.md"><img src="./assets/logos/metabase.svg" alt="Metabase" height="36"></a>&nbsp;
  <a href="./techstack/bi-tools/SUPERSET.md"><img src="./assets/logos/superset.svg" alt="Apache Superset" height="36"></a>&nbsp;
  <a href="./techstack/governance/DATA-QUALITY.md"><img src="./assets/logos/great-expectations.png" alt="Great Expectations" height="36"></a>&nbsp;
  <a href="./techstack/governance/OPENMETADATA.md"><img src="./assets/logos/openmetadata.png" alt="OpenMetadata" height="36"></a>&nbsp;
  <a href="./techstack/infrastructure/DOCKER.md"><img src="./assets/logos/docker.svg" alt="Docker" height="36"></a>&nbsp;
  <a href="./techstack/infrastructure/TERRAFORM.md"><img src="./assets/logos/terraform.svg" alt="Terraform" height="36"></a>
</p>

---

<a id="changelog"></a>

## 📅 Cập nhật & Changelog

**Cập nhật lần cuối:** 01/01/2027

| Ngày | Có gì mới |
|---|---|
| **01/01/2027** | 📈 Thêm [báo cáo thị trường 2026](./research/README.md) từ 7.140 tin tuyển dụng, 13 biểu đồ có bản Việt và bản Anh, kèm file dữ liệu đã che email và số điện thoại<br>🛠️ Thêm độ phổ biến của từng công cụ trong tin tuyển dụng vào [techstack](./techstack/README.md) và 27 guide, sửa link trống trong mục lục<br>💰 Hạ lương Senior theo tin tuyển dụng: BI 40–75 → 30–65, BI Engineer 45–85 → 35–80, AE 45–90 → 35–80 triệu<br>🎯 Sửa roadmap BI Engineer: tin tuyển đòi SQL, data modeling và Power BI trước, dbt chỉ có ở 7% tin<br>🔄 Cập nhật kiến thức: Airflow 3, dbt v2, Data Studio (tên cũ Looker Studio), Power BI bỏ Q&A, các chứng chỉ đã đổi hoặc ngừng<br>💰 Thêm bảng đối chiếu lương với nguồn công khai ở từng roadmap<br>📉 Viết lại phần thị trường 2026–2027: tuyển người mới khó hơn, kiểm chứng kết quả AI thành kỹ năng cốt lõi<br>🔗 Thay các link hỏng và sửa những chỗ nội dung tự mâu thuẫn<br>💬 Ghi rõ nội dung là góc nhìn cá nhân ở README và từng roadmap<br>🎨 Thêm 22 hình minh họa, mỗi hình có bản Việt và bản Anh: banner từng vai trò, hành trình học, biểu đồ lương, bản đồ tech stack<br>🧩 Thêm 28 logo công cụ vào [assets/logos](./assets/logos/README.md) và chèn vào README, roadmap, guide<br>🌐 Tách README thành bản tiếng Việt (chính) và [bản tiếng Anh](./README.en.md)<br>🛠️ Thêm mục Tech stack, dẫn tới [các guide công cụ](./techstack/README.md) |
| **05/07/2026** | 🇬🇧 Thêm bản tiếng Anh cho 5 roadmap (đóng góp của Mark Pham)<br>📁 Tách roadmap vào `roadmap_viet/` và `roadmap_eng/`, mỗi thư mục có mục lục riêng |
| **29/06/2026** | 📚 Thêm roadmap BI và Analytics Engineer, viết lại DA, BI Engineer và DA → AE<br>🛠️ Thêm 27 guide công cụ trong `techstack/` |
| **25/06/2026** | 🚀 Ra mắt với 3 roadmap: DA, BI Engineer, DA → AE |

> Khoảng lương ở các roadmap cũ giữ nguyên ước tính 2025–2026, **trừ level Senior**: DA hạ từ 35–70 xuống 28–55 triệu theo nguồn công khai, còn BI, BI Engineer và AE hạ theo tin tuyển dụng 2026. Mỗi roadmap có thêm bảng đối chiếu. Chỗ nào thị trường trả thấp hơn bảng của chúng tôi đều được ghi rõ.

---

## 📝 Notes

- Lương là **ước tính 2025–2026** cho HCM/HN. Mỗi roadmap có bảng đối chiếu với nguồn công khai (TopCV, ITviec, CareerLink…), ghi rõ chỗ nào khớp và chỗ nào chưa có nguồn xác nhận
- Links, chứng chỉ và phiên bản công cụ được kiểm tra lại ngày 01/01/2027. Một số trang chặn kiểm tra tự động (Udemy, DataCamp, O'Reilly…) nên chưa xác nhận được
- **Data Engineer** (xây và vận hành pipeline, hạ tầng dữ liệu) được nhắc nhiều nhưng chưa có roadmap riêng trong bộ này
- Career paths không linear — có thể combine skills từ nhiều roles

---

> *Dù bạn chọn con đường nào — nhớ rằng mọi senior đều từng là fresher lo lắng. Mọi expert đều từng Google "what is LEFT JOIN." Bạn không cần giỏi sẵn — bạn chỉ cần bắt đầu và không dừng lại. Cửa vào nghề năm nay hẹp hơn vài năm trước, và đó là lý do nên chuẩn bị kỹ: chọn một hướng, làm project thật, học cách kiểm chứng những gì AI viết ra. Chúc bạn tìm được con đường phù hợp, và enjoy hành trình.*
