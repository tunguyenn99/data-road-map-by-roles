# 🛠️ Tech Stack Learning Guides — Mục lục

## Tổng quan

Bộ hướng dẫn học chi tiết từng tool trong Data stack, từ cơ bản → nâng cao. Mỗi guide bao gồm:

- Tổng quan & use cases
- Lộ trình: Beginner → Intermediate → Advanced
- Bài tập thực hành theo level
- Resources (free + paid)
- Tips & best practices
- Liên kết tới company stack (nếu applicable)

---

## 📂 Cấu trúc thư mục

Các guide được nhóm theo **layer trong data stack**:

| Thư mục | Nội dung |
|---|---|
| [`fundamentals/`](./fundamentals) | Nền tảng — SQL, Python, Git |
| [`ingestion/`](./ingestion) | Thu thập & nạp dữ liệu — Airbyte, Fivetran, dlt, Scraping, GA4 |
| [`transformation/`](./transformation) | Biến đổi & modeling — dbt |
| [`orchestration/`](./orchestration) | Điều phối pipeline — Airflow, Dagster, Kestra, Mage |
| [`storage/`](./storage) | Kho dữ liệu & database — BigQuery, Redshift, Cloud DW, MongoDB |
| [`bi-tools/`](./bi-tools) | Trực quan hóa & BI — Power BI, Tableau, Metabase, Superset, Data Studio |
| [`governance/`](./governance) | Quản trị & chất lượng — OpenMetadata, Data Quality |
| [`infrastructure/`](./infrastructure) | Hạ tầng & DevOps — Docker, Terraform |

---

<p align="center">
  <img src="../assets/vi/techstack-map.svg" alt="Bản đồ tech stack theo luồng dữ liệu" width="100%">
</p>

## 📚 Danh sách Guides

### 🧱 Fundamentals

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/postgresql.svg" alt="PostgreSQL" height="24"> **SQL** | [SQL.md](./fundamentals/SQL.md) | All roles |
| <img src="../assets/logos/python.svg" alt="Python" height="24"> **Python** | [PYTHON.md](./fundamentals/PYTHON.md) | All roles |
| <img src="../assets/logos/git.svg" alt="Git" height="24"> **Git** | [GIT.md](./fundamentals/GIT.md) | All roles |

### 📥 Ingestion

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/airbyte.png" alt="Airbyte" height="24"> **Airbyte** | [AIRBYTE.md](./ingestion/AIRBYTE.md) | DE, AE, BI Eng |
| <img src="../assets/logos/fivetran.jpg" alt="Fivetran" height="24"> **Fivetran** | [FIVETRAN.md](./ingestion/FIVETRAN.md) | DE, AE, Data teams |
| <img src="../assets/logos/dlt.png" alt="dlt" height="24"> **dlt (data load tool)** | [DLT.md](./ingestion/DLT.md) | DE, AE |
| <img src="../assets/logos/selenium.svg" alt="Selenium" height="24"> **Web Scraping** | [SCRAPING.md](./ingestion/SCRAPING.md) | DA, DE, Growth |
| <img src="../assets/logos/google-analytics.svg" alt="Google Analytics 4" height="24"> **Google Analytics 4** | [GA4.md](./ingestion/GA4.md) | DA, Growth, Marketing |
| <img src="../assets/logos/google-analytics.svg" alt="Google Analytics 4" height="24"> <img src="../assets/logos/selenium.svg" alt="Selenium" height="24"> **GA4 & Web Scraping** | [GA4-SCRAPING.md](./ingestion/GA4-SCRAPING.md) | DA, Growth, DE |

### 🔄 Transformation

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/dbt.svg" alt="dbt" height="24"> **dbt** | [DBT.md](./transformation/DBT.md) | AE, BI Eng, DE |

### ⏱️ Orchestration

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/airflow.svg" alt="Apache Airflow" height="24"> **Apache Airflow** | [AIRFLOW.md](./orchestration/AIRFLOW.md) | AE, BI Eng, DE |
| <img src="../assets/logos/dagster.png" alt="Dagster" height="24"> **Dagster** | [DAGSTER.md](./orchestration/DAGSTER.md) | AE, DE, BI Eng |
| <img src="../assets/logos/kestra.svg" alt="Kestra" height="24"> **Kestra** | [KESTRA.md](./orchestration/KESTRA.md) | DE, AE, DevOps |
| <img src="../assets/logos/mage.png" alt="Mage" height="24"> **Mage** | [MAGE.md](./orchestration/MAGE.md) | DA, DE, AE |

### 🗄️ Storage

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/bigquery.svg" alt="BigQuery" height="24"> **Google BigQuery** | [BIGQUERY.md](./storage/BIGQUERY.md) | AE, DA, BI Eng, DE |
| <img src="../assets/logos/redshift.svg" alt="Amazon Redshift" height="24"> **Amazon Redshift** | [REDSHIFT.md](./storage/REDSHIFT.md) | AE, BI Eng, DG |
| <img src="../assets/logos/snowflake.svg" alt="Snowflake" height="24"> <img src="../assets/logos/bigquery.svg" alt="BigQuery" height="24"> **Snowflake / BigQuery** | [CLOUD-DW.md](./storage/CLOUD-DW.md) | AE, BI Eng, DE |
| <img src="../assets/logos/mongodb.svg" alt="MongoDB" height="24"> **MongoDB** | [MONGODB.md](./storage/MONGODB.md) | DE, Backend, DA |

### 📊 BI Tools

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/powerbi.svg" alt="Power BI" height="24"> **Power BI** | [POWERBI.md](./bi-tools/POWERBI.md) | DA, BI |
| <img src="../assets/logos/tableau.svg" alt="Tableau" height="24"> **Tableau** | [TABLEAU.md](./bi-tools/TABLEAU.md) | DA, BI |
| <img src="../assets/logos/metabase.svg" alt="Metabase" height="24"> **Metabase** | [METABASE.md](./bi-tools/METABASE.md) | DA, BI, Product, Startups |
| <img src="../assets/logos/superset.svg" alt="Apache Superset" height="24"> **Apache Superset** | [SUPERSET.md](./bi-tools/SUPERSET.md) | DA, BI, AE |
| <img src="../assets/logos/looker.svg" alt="Data Studio" height="24"> **Data Studio** (tên cũ: Looker Studio) | [LOOKER-STUDIO.md](./bi-tools/LOOKER-STUDIO.md) | DA, BI, Marketing |

### 🛡️ Governance

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/openmetadata.png" alt="OpenMetadata" height="24"> **OpenMetadata** | [OPENMETADATA.md](./governance/OPENMETADATA.md) | DG, AE |
| <img src="../assets/logos/great-expectations.png" alt="Great Expectations" height="24"> <img src="../assets/logos/soda.svg" alt="Soda" height="24"> <img src="../assets/logos/elementary.png" alt="Elementary" height="24"> <img src="../assets/logos/dbt.svg" alt="dbt" height="24"> **Data Quality Tools** | [DATA-QUALITY.md](./governance/DATA-QUALITY.md) | AE, DE, DG, DA |

### 🏗️ Infrastructure

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/docker.svg" alt="Docker" height="24"> **Docker** | [DOCKER.md](./infrastructure/DOCKER.md) | AE, BI Eng, DE |
| <img src="../assets/logos/terraform.svg" alt="Terraform" height="24"> **Terraform** | [TERRAFORM.md](./infrastructure/TERRAFORM.md) | BI Eng, DE |

---

## 📊 Nhà tuyển dụng nhắc công cụ nào nhiều nhất?

Tỷ lệ tin tuyển dụng 2026 tại Việt Nam có nhắc tới từng công cụ. Số đậm là từ 40% trở lên.

| Công cụ | DA | BI | AE | DE |
|---|---|---|---|---|
| SQL | **76%** | **84%** | **91%** | **80%** |
| Python | **58%** | **52%** | **74%** | **77%** |
| Power BI | **63%** | **71%** | **53%** | 19% |
| Tableau | **41%** | 28% | 35% | 10% |
| Data Studio | 16% | 6% | 9% | 1% |
| Metabase | 7% | 4% | 4% | 3% |
| Superset | 8% | 5% | 11% | 4% |
| Git | 4% | 2% | 31% | 31% |
| dbt | 8% | 1% | **52%** | 24% |
| Airflow | 6% | 1% | 22% | **43%** |
| BigQuery | 11% | 6% | 34% | 17% |
| Snowflake | 7% | 11% | 25% | 19% |
| Redshift | 4% | 2% | 17% | 13% |
| Docker | 1% | 0% | 6% | 17% |
| Terraform | 0% | 0% | 2% | 13% |
| MongoDB | 1% | 0% | 0% | 6% |
| Dagster | 0% | 0% | 1% | 5% |

- **Hiếm gặp trong JD** (trên 6.632 tin): Web scraping 57, OpenMetadata 30, Fivetran 29, Airbyte 26, Mage 1, Kestra 0. Các guide này vẫn hữu ích để làm project, nhưng đừng học trước những công cụ ở bảng trên.
- BI Engineer không có trong bảng vì chỉ có 28 tin.
- Số đầy đủ ở [tools.csv](../research/data/tools.csv), cách làm và giới hạn ở [báo cáo thị trường](../research/README.md).

---

## 🗺️ Learning Order (recommended)

### Path A: Data Analyst

```text
SQL → Excel/Sheets → Python → Power BI/Tableau → Git (basic)
```

### Path B: BI Developer

```text
SQL → Power BI → Data Modeling → DAX → Git → Python (light)
```

### Path C: Analytics Engineer / BI Engineer

```text
SQL → Git → Python → dbt → Airflow → Redshift/Snowflake → Docker → Terraform
```

### Path D: Data Governance

```text
SQL → Data Quality → OpenMetadata → Python (scripting) → Git → RBAC concepts
```

---

## ⏱️ Estimated Time Investment

| Tool | Beginner | Intermediate | Advanced | Total |
|---|---|---|---|---|
| SQL | 2 tuần | 4 tuần | 4 tuần | ~10 tuần |
| Python | 3 tuần | 6 tuần | 6 tuần | ~15 tuần |
| Git | 1 tuần | 2 tuần | 2 tuần | ~5 tuần |
| dbt | 2 tuần | 4 tuần | 6 tuần | ~12 tuần |
| Airflow | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| Redshift | 1 tuần | 3 tuần | 4 tuần | ~8 tuần |
| Power BI | 2 tuần | 4 tuần | 4 tuần | ~10 tuần |
| Tableau | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| Cloud DW | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| OpenMetadata | 1 tuần | 2 tuần | 3 tuần | ~6 tuần |
| Docker | 1 tuần | 2 tuần | 3 tuần | ~6 tuần |
| Terraform | 1 tuần | 3 tuần | 4 tuần | ~8 tuần |
| Dagster | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| Mage | 2 tuần | 3 tuần | 3 tuần | ~8 tuần |
| Kestra | 2 tuần | 3 tuần | 3 tuần | ~8 tuần |
| BigQuery | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| Data Studio | 2 tuần | 3 tuần | 3 tuần | ~8 tuần |
| Superset | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| Metabase | 1 tuần | 3 tuần | 3 tuần | ~7 tuần |
| MongoDB | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| Airbyte | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| Fivetran | 2 tuần | 3 tuần | 3 tuần | ~8 tuần |
| dlt | 2 tuần | 3 tuần | 3 tuần | ~8 tuần |
| Data Quality | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| GA4 + Scraping | 2 tuần | 4 tuần | 6 tuần | ~12 tuần |

> *Thời gian ước tính khi học ~2h/ngày*
