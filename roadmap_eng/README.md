# 🗺️ Data Career Roadmaps — Table of Contents

<p align="center">
  <img src="../assets/en/hero.svg" alt="A data career path through five stops from Intern to Senior" width="100%">
</p>

<p align="center">
  <a href="../README.en.md"><img src="https://img.shields.io/badge/Home-Main_Page-orange?style=for-the-badge" alt="Home"></a>
  <a href="../roadmap_viet/README.md"><img src="https://img.shields.io/badge/Ngôn_ngữ-Tiếng_Việt-blue?style=for-the-badge" alt="Tiếng Việt"></a>
</p>

> *If you are reading this page, you might be at one of these crossroads: a recent graduate wondering "where does a data career start?", a current DA looking for stronger growth, or transitioning from another field after hearing "data is the new oil" one too many times. Wherever you are — you've come to the right place. This set of roadmaps is not just empty theory — it is a practical guide written from the perspective of someone who has walked the path and is walking it with you.*

<!-- -->

> 💬 **Personal view:** Everything here is based on my own experience and perspective, and doesn't represent every point of view. If it doesn't match yours, please just let it slide, haha 😄

## Overview

A set of 5 Career Roadmaps (Data Governance coming soon) for key roles in a Data team, designed across 5 levels:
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

## 📚 List of Roadmaps

Each role in data is like its own craft — working with the same data, but the perspectives, tools, and "end products" are completely different. A DA is like a detective finding hidden insights in data. A BI Developer is an information systems architect for the entire organization. A BI Engineer is the one building the foundation behind every beautiful dashboard. Data Governance is the "immune system" keeping the data organization healthy. An Analytics Engineer is the refinery — turning raw ore into pure gold, with standardized processes and quality control.

| # | Role | File | Description |
|---|---|---|---|
| 1 | **Data Analyst (DA)** | [ROADMAP-DA.md](./ROADMAP-DA.md) | Data analysis, insights, storytelling — the detective of the data world |
| 2 | **Business Intelligence (BI)** | [ROADMAP-BI.md](./ROADMAP-BI.md) | Dashboards, reporting systems, visualization — the information architect |
| 3 | **BI Engineer** | [ROADMAP-BI-ENGINEER.md](./ROADMAP-BI-ENGINEER.md) | BI infrastructure, pipelines, data warehouse — the foundation builder |
| 4 | **Data Governance (DG)** | *Coming soon* | Policies, quality, compliance, catalog — the immune system of the data org |
| 5 | **Analytics Engineer (AE)** | [ROADMAP-AE.md](./ROADMAP-AE.md) | dbt, transformation layer, data modeling — the data refinery |
| 6 | **Switch: DA → AE** | [ROADMAP-SWITCH-DA-TO-AE.md](./ROADMAP-SWITCH-DA-TO-AE.md) | Transition guide, timeline, portfolio — the most natural path |

---

## 🔀 Role Quick Comparison

Imagine the data team as a restaurant: the DA is the one tasting and reviewing the dishes (insights), the BI Developer is the one arranging and serving them (dashboards), the BI Engineer is the prep cook preparing clean ingredients (pipelines), the AE is the one standardizing the recipes (transformation), and the DG is the inspector ensuring food safety and hygiene (governance). If any role is missing, the restaurant cannot function.

<p align="center">
  <img src="../assets/en/restaurant.svg" alt="The data team as a restaurant: five roles, five jobs" width="100%">
</p>

### Technical Focus

<p align="center">
  <img src="../assets/en/role-spectrum.svg" alt="Where each role sits between Business and Engineering" width="100%">
</p>

<details>
<summary>View as text</summary>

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

### Salary Ranges (Mid level, VND/month)

<p align="center">
  <img src="../assets/en/salary-mid.svg" alt="Mid-level salary range for each role" width="100%">
</p>

| Role | Range | Median ceiling in 2026 job ads | Demand trend |
|---|---|---|---|
| DA | 20-40M | 30M (DA + BI combined) | Stable, high supply |
| BI | 22-45M | 30M (DA + BI combined) | Stable, moderate supply |
| BI Engineer | 25-50M | 40M (DE + AE + BI Engineer combined) | Growing |
| DG | 22-45M | Not calculated | Growing (regulation-driven), favors experienced people |
| AE | 28-55M | 40M (DE + AE + BI Engineer combined) | Few candidates have the full skill set |

---

## 🎯 Which role to choose?

If you are hesitant — don't worry, that's completely normal. No one starts their career knowing exactly what they want. The flowchart below helps you see your inclinations more clearly. But remember: career paths are not linear — many people start as a DA, transition to an AE, and then return to BI. The important thing is that you start moving.

### Decision Flowchart

<p align="center">
  <img src="../assets/en/choose-your-path.svg" alt="A signpost: pick a role by what you enjoy" width="100%">
</p>

<details>
<summary>View as text</summary>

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

</details>

---

## 🛠️ Tech stack: which tools to learn?

Each tool has its own beginner-to-advanced guide (in Vietnamese): [techstack/README.md](../techstack/README.md)

<p align="center">
  <img src="../assets/en/techstack-map.svg" alt="Tech stack map following the data flow" width="100%">
</p>

<p align="center">
  <a href="../techstack/fundamentals/SQL.md"><img src="../assets/logos/postgresql.svg" alt="SQL" height="36"></a>&nbsp;
  <a href="../techstack/fundamentals/PYTHON.md"><img src="../assets/logos/python.svg" alt="Python" height="36"></a>&nbsp;
  <a href="../techstack/fundamentals/GIT.md"><img src="../assets/logos/git.svg" alt="Git" height="36"></a>&nbsp;
  <a href="../techstack/transformation/DBT.md"><img src="../assets/logos/dbt.svg" alt="dbt" height="36"></a>&nbsp;
  <a href="../techstack/orchestration/AIRFLOW.md"><img src="../assets/logos/airflow.svg" alt="Apache Airflow" height="36"></a>&nbsp;
  <a href="../techstack/orchestration/DAGSTER.md"><img src="../assets/logos/dagster.png" alt="Dagster" height="36"></a>&nbsp;
  <a href="../techstack/orchestration/MAGE.md"><img src="../assets/logos/mage.png" alt="Mage" height="36"></a>&nbsp;
  <a href="../techstack/orchestration/KESTRA.md"><img src="../assets/logos/kestra.svg" alt="Kestra" height="36"></a>&nbsp;
  <a href="../techstack/ingestion/AIRBYTE.md"><img src="../assets/logos/airbyte.png" alt="Airbyte" height="36"></a>&nbsp;
  <a href="../techstack/ingestion/FIVETRAN.md"><img src="../assets/logos/fivetran.jpg" alt="Fivetran" height="36"></a>&nbsp;
  <a href="../techstack/ingestion/DLT.md"><img src="../assets/logos/dlt.png" alt="dlt" height="36"></a>&nbsp;
  <a href="../techstack/storage/MONGODB.md"><img src="../assets/logos/mongodb.svg" alt="MongoDB" height="36"></a>&nbsp;
  <a href="../techstack/ingestion/GA4.md"><img src="../assets/logos/google-analytics.svg" alt="Google Analytics 4" height="36"></a>&nbsp;
  <a href="../techstack/ingestion/SCRAPING.md"><img src="../assets/logos/selenium.svg" alt="Selenium" height="36"></a>&nbsp;
  <a href="../techstack/storage/BIGQUERY.md"><img src="../assets/logos/bigquery.svg" alt="BigQuery" height="36"></a>&nbsp;
  <a href="../techstack/storage/REDSHIFT.md"><img src="../assets/logos/redshift.svg" alt="Amazon Redshift" height="36"></a>&nbsp;
  <a href="../techstack/storage/CLOUD-DW.md"><img src="../assets/logos/snowflake.svg" alt="Snowflake" height="36"></a>&nbsp;
  <a href="../techstack/bi-tools/POWERBI.md"><img src="../assets/logos/powerbi.svg" alt="Power BI" height="36"></a>&nbsp;
  <a href="../techstack/bi-tools/TABLEAU.md"><img src="../assets/logos/tableau.svg" alt="Tableau" height="36"></a>&nbsp;
  <a href="../techstack/bi-tools/LOOKER-STUDIO.md"><img src="../assets/logos/looker.svg" alt="Data Studio" height="36"></a>&nbsp;
  <a href="../techstack/bi-tools/METABASE.md"><img src="../assets/logos/metabase.svg" alt="Metabase" height="36"></a>&nbsp;
  <a href="../techstack/bi-tools/SUPERSET.md"><img src="../assets/logos/superset.svg" alt="Apache Superset" height="36"></a>&nbsp;
  <a href="../techstack/governance/DATA-QUALITY.md"><img src="../assets/logos/great-expectations.png" alt="Great Expectations" height="36"></a>&nbsp;
  <a href="../techstack/governance/OPENMETADATA.md"><img src="../assets/logos/openmetadata.png" alt="OpenMetadata" height="36"></a>&nbsp;
  <a href="../techstack/infrastructure/DOCKER.md"><img src="../assets/logos/docker.svg" alt="Docker" height="36"></a>&nbsp;
  <a href="../techstack/infrastructure/TERRAFORM.md"><img src="../assets/logos/terraform.svg" alt="Terraform" height="36"></a>
</p>

---

## 📅 Updates

**Last updated:** January 1, 2027. See the [changelog](../README.en.md#changelog).

---

## 📝 Notes

- Salaries are **2025–2026 estimates** for HCMC/Hanoi. Each roadmap has a cross-check against public sources (TopCV, ITviec, CareerLink…) stating what matches and what has no source to confirm it
- Links, certifications and tool versions were rechecked on January 1, 2027. Some sites block automated checks (Udemy, DataCamp, O'Reilly…), so those links are unconfirmed
- The **Data Engineer** role (building and running data pipelines and infrastructure) is mentioned often but has no roadmap in this set yet
- Career paths are not linear — you can combine skills from multiple roles

---

> *Whichever path you choose — remember that every senior was once an anxious fresher. Every expert once Googled "what is LEFT JOIN." You don't need to be good to start — you just need to start and not stop. The way in is narrower this year than it was a few years ago, which is a reason to prepare well: pick one direction, build real projects, and learn to verify what AI writes. Wish you find the right path, and enjoy the journey.*
