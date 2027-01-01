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
| <img src="../assets/logos/postgresql.svg" alt="PostgreSQL" height="24"> **SQL** | [](./fundamentals/SQL.md) | All roles |
| <img src="../assets/logos/python.svg" alt="Python" height="24"> **Python** | [](./fundamentals/PYTHON.md) | All roles |
| <img src="../assets/logos/git.svg" alt="Git" height="24"> **Git** | [](./fundamentals/GIT.md) | All roles |

### 📥 Ingestion

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/airbyte.png" alt="Airbyte" height="24"> **Airbyte** | [](./ingestion/AIRBYTE.md) | DE, AE, BI Eng |
| <img src="../assets/logos/fivetran.jpg" alt="Fivetran" height="24"> **Fivetran** | [](./ingestion/FIVETRAN.md) | DE, AE, Data teams |
| <img src="../assets/logos/dlt.png" alt="dlt" height="24"> **dlt (data load tool)** | [](./ingestion/DLT.md) | DE, AE |
| <img src="../assets/logos/selenium.svg" alt="Selenium" height="24"> **Web Scraping** | [](./ingestion/SCRAPING.md) | DA, DE, Growth |
| <img src="../assets/logos/google-analytics.svg" alt="Google Analytics 4" height="24"> **Google Analytics 4** | [](./ingestion/GA4.md) | DA, Growth, Marketing |
| <img src="../assets/logos/google-analytics.svg" alt="Google Analytics 4" height="24"> <img src="../assets/logos/selenium.svg" alt="Selenium" height="24"> **GA4 & Web Scraping** | [](./ingestion/GA4-SCRAPING.md) | DA, Growth, DE |

### 🔄 Transformation

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/dbt.svg" alt="dbt" height="24"> **dbt** | [](./transformation/DBT.md) | AE, BI Eng, DE |

### ⏱️ Orchestration

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/airflow.svg" alt="Apache Airflow" height="24"> **Apache Airflow** | [](./orchestration/AIRFLOW.md) | AE, BI Eng, DE |
| <img src="../assets/logos/dagster.png" alt="Dagster" height="24"> **Dagster** | [](./orchestration/DAGSTER.md) | AE, DE, BI Eng |
| <img src="../assets/logos/kestra.svg" alt="Kestra" height="24"> **Kestra** | [](./orchestration/KESTRA.md) | DE, AE, DevOps |
| <img src="../assets/logos/mage.png" alt="Mage" height="24"> **Mage** | [](./orchestration/MAGE.md) | DA, DE, AE |

### 🗄️ Storage

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/bigquery.svg" alt="BigQuery" height="24"> **Google BigQuery** | [](./storage/BIGQUERY.md) | AE, DA, BI Eng, DE |
| <img src="../assets/logos/redshift.svg" alt="Amazon Redshift" height="24"> **Amazon Redshift** | [](./storage/REDSHIFT.md) | AE, BI Eng, DG |
| <img src="../assets/logos/snowflake.svg" alt="Snowflake" height="24"> <img src="../assets/logos/bigquery.svg" alt="BigQuery" height="24"> **Snowflake / BigQuery** | [](./storage/CLOUD-DW.md) | AE, BI Eng, DE |
| <img src="../assets/logos/mongodb.svg" alt="MongoDB" height="24"> **MongoDB** | [](./storage/MONGODB.md) | DE, Backend, DA |

### 📊 BI Tools

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/powerbi.svg" alt="Power BI" height="24"> **Power BI** | [](./bi-tools/POWERBI.md) | DA, BI |
| <img src="../assets/logos/tableau.svg" alt="Tableau" height="24"> **Tableau** | [](./bi-tools/TABLEAU.md) | DA, BI |
| <img src="../assets/logos/metabase.svg" alt="Metabase" height="24"> **Metabase** | [](./bi-tools/METABASE.md) | DA, BI, Product, Startups |
| <img src="../assets/logos/superset.svg" alt="Apache Superset" height="24"> **Apache Superset** | [](./bi-tools/SUPERSET.md) | DA, BI, AE |
| <img src="../assets/logos/looker.svg" alt="Data Studio" height="24"> **Data Studio** (tên cũ: Looker Studio) | [](./bi-tools/LOOKER-STUDIO.md) | DA, BI, Marketing |

### 🛡️ Governance

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/openmetadata.png" alt="OpenMetadata" height="24"> **OpenMetadata** | [](./governance/OPENMETADATA.md) | DG, AE |
| <img src="../assets/logos/great-expectations.png" alt="Great Expectations" height="24"> <img src="../assets/logos/soda.svg" alt="Soda" height="24"> <img src="../assets/logos/elementary.png" alt="Elementary" height="24"> <img src="../assets/logos/dbt.svg" alt="dbt" height="24"> **Data Quality Tools** | [](./governance/DATA-QUALITY.md) | AE, DE, DG, DA |

### 🏗️ Infrastructure

| Tool | File | Dùng cho role |
|---|---|---|
| <img src="../assets/logos/docker.svg" alt="Docker" height="24"> **Docker** | [](./infrastructure/DOCKER.md) | AE, BI Eng, DE |
| <img src="../assets/logos/terraform.svg" alt="Terraform" height="24"> **Terraform** | [](./infrastructure/TERRAFORM.md) | BI Eng, DE |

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
