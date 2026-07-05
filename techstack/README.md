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
| [`bi-tools/`](./bi-tools) | Trực quan hóa & BI — Power BI, Tableau, Metabase, Superset, Looker Studio |
| [`governance/`](./governance) | Quản trị & chất lượng — OpenMetadata, Data Quality |
| [`infrastructure/`](./infrastructure) | Hạ tầng & DevOps — Docker, Terraform |

---

## 📚 Danh sách Guides

### 🧱 Fundamentals

| Tool | File | Dùng cho role |
|---|---|---|
| **SQL** | [SQL.md](./fundamentals/SQL.md) | All roles |
| **Python** | [PYTHON.md](./fundamentals/PYTHON.md) | All roles |
| **Git** | [GIT.md](./fundamentals/GIT.md) | All roles |

### 📥 Ingestion

| Tool | File | Dùng cho role |
|---|---|---|
| **Airbyte** | [AIRBYTE.md](./ingestion/AIRBYTE.md) | DE, AE, BI Eng |
| **Fivetran** | [FIVETRAN.md](./ingestion/FIVETRAN.md) | DE, AE, Data teams |
| **dlt (data load tool)** | [DLT.md](./ingestion/DLT.md) | DE, AE |
| **Web Scraping** | [SCRAPING.md](./ingestion/SCRAPING.md) | DA, DE, Growth |
| **Google Analytics 4** | [GA4.md](./ingestion/GA4.md) | DA, Growth, Marketing |
| **GA4 & Web Scraping** | [GA4-SCRAPING.md](./ingestion/GA4-SCRAPING.md) | DA, Growth, DE |

### 🔄 Transformation

| Tool | File | Dùng cho role |
|---|---|---|
| **dbt** | [DBT.md](./transformation/DBT.md) | AE, BI Eng, DE |

### ⏱️ Orchestration

| Tool | File | Dùng cho role |
|---|---|---|
| **Apache Airflow** | [AIRFLOW.md](./orchestration/AIRFLOW.md) | AE, BI Eng, DE |
| **Dagster** | [DAGSTER.md](./orchestration/DAGSTER.md) | AE, DE, BI Eng |
| **Kestra** | [KESTRA.md](./orchestration/KESTRA.md) | DE, AE, DevOps |
| **Mage** | [MAGE.md](./orchestration/MAGE.md) | DA, DE, AE |

### 🗄️ Storage

| Tool | File | Dùng cho role |
|---|---|---|
| **Google BigQuery** | [BIGQUERY.md](./storage/BIGQUERY.md) | AE, DA, BI Eng, DE |
| **Amazon Redshift** | [REDSHIFT.md](./storage/REDSHIFT.md) | AE, BI Eng, DG |
| **Snowflake / BigQuery** | [CLOUD-DW.md](./storage/CLOUD-DW.md) | AE, BI Eng, DE |
| **MongoDB** | [MONGODB.md](./storage/MONGODB.md) | DE, Backend, DA |

### 📊 BI Tools

| Tool | File | Dùng cho role |
|---|---|---|
| **Power BI** | [POWERBI.md](./bi-tools/POWERBI.md) | DA, BI |
| **Tableau** | [TABLEAU.md](./bi-tools/TABLEAU.md) | DA, BI |
| **Metabase** | [METABASE.md](./bi-tools/METABASE.md) | DA, BI, Product, Startups |
| **Apache Superset** | [SUPERSET.md](./bi-tools/SUPERSET.md) | DA, BI, AE |
| **Looker Studio** | [LOOKER-STUDIO.md](./bi-tools/LOOKER-STUDIO.md) | DA, BI, Marketing |

### 🛡️ Governance

| Tool | File | Dùng cho role |
|---|---|---|
| **OpenMetadata** | [OPENMETADATA.md](./governance/OPENMETADATA.md) | DG, AE |
| **Data Quality Tools** | [DATA-QUALITY.md](./governance/DATA-QUALITY.md) | AE, DE, DG, DA |

### 🏗️ Infrastructure

| Tool | File | Dùng cho role |
|---|---|---|
| **Docker** | [DOCKER.md](./infrastructure/DOCKER.md) | AE, BI Eng, DE |
| **Terraform** | [TERRAFORM.md](./infrastructure/TERRAFORM.md) | BI Eng, DE |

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
SQL → OpenMetadata → Python (scripting) → Git → RBAC concepts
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
| Looker Studio | 2 tuần | 3 tuần | 3 tuần | ~8 tuần |
| Superset | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| Metabase | 1 tuần | 3 tuần | 3 tuần | ~7 tuần |
| MongoDB | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| Airbyte | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| Fivetran | 2 tuần | 3 tuần | 3 tuần | ~8 tuần |
| dlt | 2 tuần | 3 tuần | 3 tuần | ~8 tuần |
| Data Quality | 2 tuần | 3 tuần | 4 tuần | ~9 tuần |
| GA4 + Scraping | 2 tuần | 4 tuần | 6 tuần | ~12 tuần |

> *Thời gian ước tính khi học ~2h/ngày*
