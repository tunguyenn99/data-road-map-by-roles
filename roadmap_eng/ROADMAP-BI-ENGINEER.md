# ⚙️ BI Engineer — Career Roadmap

<p align="center">
  <img src="../assets/en/role-bi-engineer.svg" alt="BI Engineer: the foundation beneath the dashboard house" width="100%">
</p>

<p align="center">
  <a href="../techstack/fundamentals/SQL.md"><img src="../assets/logos/postgresql.svg" alt="SQL" height="44"></a>&nbsp;
  <a href="../techstack/fundamentals/PYTHON.md"><img src="../assets/logos/python.svg" alt="Python" height="44"></a>&nbsp;
  <a href="../techstack/transformation/DBT.md"><img src="../assets/logos/dbt.svg" alt="dbt" height="44"></a>&nbsp;
  <a href="../techstack/orchestration/AIRFLOW.md"><img src="../assets/logos/airflow.svg" alt="Apache Airflow" height="44"></a>&nbsp;
  <a href="../techstack/storage/REDSHIFT.md"><img src="../assets/logos/redshift.svg" alt="Amazon Redshift" height="44"></a>&nbsp;
  <a href="../techstack/storage/BIGQUERY.md"><img src="../assets/logos/bigquery.svg" alt="BigQuery" height="44"></a>&nbsp;
  <a href="../techstack/storage/CLOUD-DW.md"><img src="../assets/logos/snowflake.svg" alt="Snowflake" height="44"></a>&nbsp;
  <a href="../techstack/fundamentals/GIT.md"><img src="../assets/logos/git.svg" alt="Git" height="44"></a>&nbsp;
  <a href="../techstack/infrastructure/TERRAFORM.md"><img src="../assets/logos/terraform.svg" alt="Terraform" height="44"></a>
</p>

> *If the BI Developer is the one who builds a beautiful house, then the BI Engineer is the one who lays the foundation, runs the wiring and plumbing, and makes sure the house stands strong through the storms. Nobody praises the BI Engineer when the pipeline runs smoothly — but everyone comes looking for you when the dashboard takes 30 seconds to load, when this morning's data didn't refresh, when yesterday's metric came out wrong. You are the person "behind the stage" — when the CEO sees a dashboard load in 2 seconds with fresh data every morning, they have no idea that behind it someone is optimizing distribution keys, tuning incremental refresh, and setting up CI/CD for Power BI deployments. If you love building the systems that others rely on every day, if you feel satisfied when infrastructure runs invisible yet reliable — BI Engineer is your path.*

<!-- -->

> 💬 **Personal view:** Everything here is based on my own experience and perspective, and doesn't represent every point of view. If it doesn't match yours, please just let it slide, haha 😄

## 1. Role Overview

**BI Engineer** is a hybrid between Data Engineer and BI Developer. This role focuses on building and optimizing the data infrastructure behind the BI system — including ETL pipelines, data warehouse modeling, semantic layers, and CI/CD for the analytics platform.

### Distinguishing BI Engineer vs BI Developer vs Data Engineer

| Criteria | BI Developer | BI Engineer | Data Engineer |
|---|---|---|---|
| Focus | Visualization & reports | BI infrastructure & pipelines | General data platform |
| Primary output | Dashboards | Optimized data layer for BI | Data pipelines & platform |
| Core tools | Power BI, Tableau | dbt + Warehouse + BI tool | Spark, Airflow, Kafka |
| Data modeling | Semantic/report model | Physical + semantic model | Physical model |
| Code depth | DAX/LookML | SQL + Python + IaC | Python + Scala/Java |
| Users served | Business | BI team + Business | Data team + downstream |

### Core Responsibilities

- Design & maintain the data warehouse schema (Kimball/Data Vault)
- Build & optimize ETL/ELT pipelines feeding the BI layer
- Manage the semantic layer (MetricFlow, LookML, Cube)
- Implement data quality checks & monitoring
- CI/CD pipelines for BI deployments (Power BI / Tableau / Looker)
- Performance tuning: query optimization, materialization strategy
- Data governance: lineage, catalog, access control
- Bridge between the Data Engineering team and the BI/Analytics team

---

## 2. Skill Matrix by Level

> A BI Engineer needs a broader skill set than a BI Developer: you don't just know DAX — you also need to know Python, Airflow, CI/CD, and cloud infrastructure. Sounds like a lot? Don't worry. Nobody is great at everything from the start. The table below helps you know what to prioritize at each level — don't try to learn everything at once, build one layer at a time.

### Technical Skills

| Skill | Intern | Fresher | Junior | Mid | Senior |
|---|:---:|:---:|:---:|:---:|:---:|
| SQL | Basic queries | Complex JOINs, CTEs | Window fn, optimization | Query plan analysis | Architecture design |
| Python | Basics | Scripting, Pandas | ETL scripts, APIs | Frameworks, testing | System design |
| Data Warehouse | Concept | Star schema | SCD, bridge tables | Data Vault, modeling patterns | Enterprise architecture |
| dbt | - | Project structure | Models, tests, incremental, macros | Package design, slim CI | Framework design |
| Cloud DW (Redshift/BQ/Snowflake) | - | Basic queries | Distribution, sort keys | Cost optimization | Multi-cluster strategy |
| ETL/Orchestration | - | Understand concepts | Airflow DAGs | Complex orchestration | Platform design |
| BI Tool (Power BI/Tableau) | - | Basic usage | Dataflows, datasets | Deployment pipelines | Governance & DevOps |
| CI/CD & DevOps | - | Git basics | PR workflow | Pipeline automation | Full GitOps |
| Data Quality | - | - | Basic tests | Framework design | Observability platform |
| IaC (Terraform/CloudFormation) | - | - | - | Basic resources | Full infrastructure |
| Coding with AI | Ask to understand errors | Draft SQL/Python | AI writes, you test and review | AI agents in CI with access control | Engineering and security standards for AI |

### Soft Skills

| Skill | Intern | Fresher | Junior | Mid | Senior |
|---|:---:|:---:|:---:|:---:|:---:|
| Cross-team Communication | - | Respond | Proactive | Lead discussions | Architecture decisions |
| Documentation | Note-taking | READMEs | Technical guides | ADRs, runbooks | Standards & frameworks |
| Problem Decomposition | Follow steps | Defined problems | Break into subtasks | Design solutions | Define approach |
| Project Management | - | - | Task tracking | Sprint planning | Roadmap ownership |
| Mentoring | - | - | - | Guide juniors | Build team capability |

---

## 3. Detailed Learning Path

> Unlike the BI Developer who learns the tools first, the BI Engineer learns the infrastructure first. SQL + Data Warehouse are the foundation, dbt is the main weapon, then Airflow + CI/CD are what turn you from "someone who writes queries" into "someone who operates the platform." Be patient — every layer you build up has a purpose. Just like building a house: foundation first, walls next, roof last.

<p align="center">
  <img src="../assets/en/journey-bi-engineer.svg" alt="Four learning stages from Intern to Senior" width="100%">
</p>

### Phase 1: Foundation (Intern → Fresher) — 0-6 months

**Goal:** SQL fluency, understanding data warehouse concepts

| Week | Topic | Output |
|---|---|---|
| 1-3 | SQL mastery: complex joins, aggregations, CTEs | Query portfolio |
| 4-6 | Python scripting: file processing, APIs, Pandas | ETL scripts |
| 7-9 | Data warehouse concepts: Kimball methodology, star schema | Model diagrams |
| 10-12 | Cloud basics: AWS/GCP fundamentals, Redshift/BigQuery intro | Cloud lab setup |
| 13-16 | Version control: Git workflow, branching strategy | Collaborative project |
| 17-20 | BI tool deep-dive: data layer (datasets, dataflows) | Data model in BI tool |
| 21-24 | Mini project: design + load star schema from raw data | Portfolio piece #1 |

### Phase 2: Core Competency (Fresher → Junior) — 6-12 months

**Goal:** Build data pipelines feeding BI, dbt proficiency

| Week | Topic | Output |
|---|---|---|
| 1-4 | dbt fundamentals: models, sources, tests, docs | dbt project |
| 5-8 | dbt advanced: incremental models, macros, packages | Production patterns |
| 9-12 | Airflow basics: DAGs, operators, scheduling | Orchestrated pipeline |
| 13-16 | Data quality: dbt tests, great expectations, monitoring | Quality framework |
| 17-20 | CI/CD for analytics: GitHub Actions, pre-commit, sqlfluff | Automated pipeline |
| 21-24 | Project: full ELT pipeline → dbt → BI dashboard | Portfolio piece #2 |

### Phase 3: Advanced (Junior → Mid) — 12-24 months

**Goal:** Architect the BI platform, optimize at scale

| Month | Topic | Output |
|---|---|---|
| 1-2 | Advanced warehouse: distribution styles, sort keys, workload mgmt | Optimization report |
| 3-4 | Semantic layer: dbt Semantic Layer (MetricFlow), Cube | Metrics platform |
| 5-6 | Data governance: lineage, catalog (OpenMetadata, Atlan) | Governance setup |
| 7-8 | Advanced orchestration: dynamic DAGs, deadline alerts | Production Airflow |
| 9-10 | BI DevOps: Power BI Git integration, Tableau migration | CI/CD for BI |
| 11-12 | Performance at scale: materialized views, caching, query patterns | Performance playbook |

### Phase 4: Expert (Mid → Senior) — 24+ months

**Goal:** Platform vision, cross-org influence

| Month | Topic | Output |
|---|---|---|
| 1-3 | Data platform architecture: lakehouse, data mesh principles | Architecture blueprint |
| 4-6 | Cost engineering: compute optimization, storage tiering | Cost reduction plan |
| 7-9 | Real-time BI: streaming, CDC, near-real-time refresh | Real-time architecture |
| 10-12 | AI-enhanced BI: automated insights, NLQ, vector search | AI integration strategy |
| Ongoing | Technical leadership, vendor evaluation, hiring | Platform & team growth |

---

## 4. Resources

> BI Engineering sits at the intersection of many domains — so the resources are diverse too: from the Kimball book (data modeling) to Astronomer Academy (Airflow) to the dbt docs (transformation). Don't try to read everything — pick according to the phase you're in. Each phase has 2-3 "must-read" resources, the rest are "nice-to-have."

### Courses (Verified ✓)

| Course | Platform | Level | Link |
|---|---|---|---|
| dbt Fundamentals | dbt Learn | Beginner | [Link](https://learn.getdbt.com/courses/dbt-fundamentals) |
| dbt Advanced Materializations | dbt Learn | Mid | [Link](https://learn.getdbt.com/courses/advanced-materializations) |
| Introduction to dbt | DataCamp | Mid | [Link](https://www.datacamp.com/courses/introduction-to-dbt) |
| Data Warehouse Concepts (Kimball) | Udemy | Beginner-Mid | [Link](https://www.udemy.com/course/data-warehouse-fundamentals-for-beginners/) |
| AWS Certified Data Engineer – Associate | AWS Training | Mid | [Link](https://aws.amazon.com/certification/certified-data-engineer-associate/) |
| Snowflake SnowPro Core | Snowflake | Mid | [Link](https://www.snowflake.com/certifications/) |
| Apache Airflow Fundamentals | Astronomer | Mid | [Link](https://academy.astronomer.io/) |
| Data Engineering Zoomcamp | DataTalks.Club | All (Free) | [Link](https://github.com/DataTalksClub/data-engineering-zoomcamp) |

### Books

| Book | Author | Level |
|---|---|---|
| The Data Warehouse Toolkit (3rd Ed) | Ralph Kimball | ⭐ Must-read |
| Fundamentals of Data Engineering | Joe Reis & Matt Housley | Mid |
| Data Pipelines Pocket Reference | James Densmore | Mid |
| Building a Scalable Data Warehouse with Data Vault 2.0 | Daniel Linstedt | Senior |
| Designing Data-Intensive Applications | Martin Kleppmann | Senior |
| Analytics Engineering with SQL and dbt | Rui Machado & Hélder Russa | Mid |

### Certifications

| Cert | Organization | Value |
|---|---|---|
| dbt Analytics Engineering Certification | dbt Labs | ⭐ Core identity |
| AWS Certified Data Engineer – Associate | AWS | Cloud + data |
| Snowflake SnowPro Core | Snowflake | Modern warehouse |
| Google Professional Data Engineer | GCP | Comprehensive |
| Microsoft DP-700 (Fabric Data Engineer) | Microsoft | Azure/Fabric ecosystem |
| Astronomer Certification for Apache Airflow | Astronomer | Orchestration |

> DP-203 was retired on March 31, 2025 and AWS Data Analytics – Specialty on April 9, 2024. A course still preparing for either is out of date.

### Communities & Practice

| Resource | Link |
|---|---|
| dbt Community (Slack + Discourse) | [community.getdbt.com](https://community.getdbt.com/) |
| DataTalks.Club | [datatalks.club](https://datatalks.club/) |
| r/dataengineering | [reddit.com/r/dataengineering](https://www.reddit.com/r/dataengineering/) |
| Seattle Data Guy (blog) | [seattledataguy.substack.com](https://seattledataguy.substack.com/) |
| Modern Data Stack Blog | [moderndatastack.xyz](https://www.moderndatastack.xyz/) |
| Locally Optimistic (analytics community) | [locallyoptimistic.com](https://locallyoptimistic.com/) |

---

## 5. Suggested Portfolio Projects

> A BI Engineer portfolio needs to show "end-to-end pipeline thinking" — not just a single dashboard, but the whole flow: source → dbt → warehouse → BI tool → monitoring. If you publish a repo with Airflow + dbt + dbt docs + CI/CD + a performance benchmark — that's clear proof you "think in systems."

### Intern/Fresher Level

1. **Star Schema Design** — Design + load a dimensional model from a normalized source
2. **SQL Performance Lab** — Benchmark queries, explain plans, optimize
3. **Git Workflow for SQL** — Version control for SQL scripts

### Junior Level

1. **dbt Project End-to-End** — Sources → staging → marts → docs → tests
2. **Automated Data Pipeline** — Airflow + dbt + data quality checks
3. **BI Dataset Optimization** — Redesign a dataset for Power BI DirectQuery performance

### Mid Level

1. **Semantic Layer Implementation** — MetricFlow + downstream consumption
2. **Data Catalog Setup** — OpenMetadata / Atlan integration with dbt
3. **CI/CD for Analytics** — GitHub Actions + dbt platform + slim CI + deployment

### Senior Level

1. **Data Platform Blueprint** — Full architecture: ingestion → warehouse → BI → governance
2. **Real-time BI Pipeline** — CDC + streaming → materialized views → live dashboard
3. **Cost Optimization Project** — Analyze warehouse spend, implement efficiency measures

---

## 6. Interview Prep

> BI Engineer interviews usually combine data modeling questions + system design. They want to know that you don't just "write a dbt model that runs correctly" but also "design a pipeline that scales for the organization." Be ready to draw an architecture diagram on the whiteboard — that's the moment you shine. And remember: always explain the "why," not just the "what."

### Technical Questions (by level)

**Fresher/Junior:**

- SCD Type 1 vs Type 2 — explain and provide the SQL implementation
- dbt: what is source freshness? When do you need it?
- Star schema: fact table vs dimension table
- Incremental model: append vs merge vs delete+insert

**Mid:**

- Design a data model for a banking transactions system (billions of rows)
- A dbt project is taking 2h to run — how do you optimize it?
- Airflow DAG dependency management for 200+ dbt models
- Data quality incident: a downstream dashboard is wrong — incident response?

**Senior:**

- Data mesh: the impact of domain-oriented ownership on BI infrastructure
- Migrate from legacy ETL (SSIS/Informatica) to a modern stack — what's the plan?
- Real-time vs batch BI — when do you need real-time? Trade-offs?
- BI platform selection: Power BI vs Tableau vs Looker — evaluation framework

### System Design Questions

1. **Design a metric layer** — Multi-tool consumption, consistent definitions
2. **Design data freshness monitoring** — SLA tracking, alerting, incident response
3. **Design a BI deployment pipeline** — Dev → UAT → Prod, rollback strategy

---

## 7. Salary Benchmark (VN Market 2025-2026)

> BI Engineer is the "sweet spot" for salary — higher technical depth than a BI Developer, but without needing the deep Spark/Kafka of a Data Engineer. Ads with the exact title "BI Engineer" ask for SQL, data modeling and Power BI first. dbt and Airflow are rarely mentioned under this title, but they open more doors into Data Engineer and Analytics Engineer roles.

<p align="center">
  <img src="../assets/en/salary-bi-engineer.svg" alt="Salary range by level" width="100%">
</p>

| Level | YoE | Salary Range (VND/month) | Note |
|---|---|---|---|
| Intern | 0 | 4-8 million | Lab + learning |
| Fresher | 0-1 | 10-18 million | SQL + basic tools |
| Junior | 1-2 | 15-28 million | dbt + pipeline |
| Mid | 2-4 | 25-50 million | Architecture |
| Senior | 4-7+ | 35-80 million | Platform ownership |
| Lead/Principal | 7+ | 60-120+ million | Strategy + team |

> *By the tables in this roadmap set, a BI Engineer earns about 12–13% more than a BI Developer at Junior and Mid, and about 20% more at Senior, thanks to the technical depth.*

### Market cross-check (checked Jan 2027)

| Source | Comparison group | Published range (million VND/month) |
|---|---|---|
| [CareerLink May 2026](https://www.careerlink.vn/cam-nang-viec-lam/tu-van-nghe-nghiep/nhu-cau-tuyen-dung-data-engineer) | Data Engineer: Junior / Mid / Senior / Lead | 15–25 / 25–45 / 40–70 / 60–120 |
| ITviec 2025–2026, via [TechData](https://techdata.ai/muc-luong-data-engineer-2026-va-du-bao-2027-cloud-ai-va-data-platform-dang-day-gia-tri-nghe-ky-su-du-lieu-len-dau/) | Data Engineer median: overall / 3–4 yrs | 41.3 / 56.9 |
| TopCV, via [TechData](https://techdata.ai/muc-luong-data-engineer-2026-va-du-bao-2027-cloud-ai-va-data-platform-dang-day-gia-tri-nghe-ky-su-du-lieu-len-dau/) | Common Data Engineer range | 20–30 |
| [2026 job ads](../research/README.en.md#10-advertised-salaries) (my own collection) | Combined DE + AE + BI Engineer: Junior / Mid / Senior, median floor to 75th-percentile ceiling | 13–29 / 20–60 / 35–78 |

> **How to read this:** No source separates "BI Engineer" in Vietnam, so this compares against Data Engineer, the closest role by skill set. Junior, Mid and Lead match. Senior was lowered from 45–85 to 35–80 million (Jan 2027) based on job ads (50 offers, almost all Data Engineer): the median ceiling is 60 million. The part above 70 million is still higher than CareerLink.

---

## 8. Career Progression Paths from BI Engineer

> A senior BI Engineer naturally becomes a platform thinker. From here, you can choose to go deep into Data Platform (Spark, Kafka), go broad into Solutions Architect, or lead a team. The overlap with Analytics Engineer is very large — many people switch back and forth between the two roles depending on context.

```text
BI Engineer Senior ─┬─→ Staff/Principal BI Engineer
                    ├─→ Data Platform Engineer
                    ├─→ Analytics Engineer (large overlap)
                    ├─→ Engineering Manager (Data)
                    └─→ Solutions Architect
```

---

## 9. Day-in-the-Life Stories

> Want to know how a BI Engineer differs from a BI Developer? Look at the daily routine: the BI Dev opens Power BI Desktop, the BI Engineer opens the terminal + VS Code + Airflow UI. Both serve the business — but at different layers. If you feel more excited debugging a query plan than picking chart colors — welcome aboard.

### Junior BI Engineer — Fintech

| Time | Activity | Tools |
|---|---|---|
| 8:30 | Check dbt run results: 2 tests failed | dbt platform, Slack |
| 9:00 | Debug: `unique` test fails on customer_dim → duplicate keys | DBeaver, SQL |
| 9:30 | Fix: add deduplication logic in the staging model | VS Code, dbt |
| 10:00 | Standup: report blocker, ask AE about source data | Teams |
| 10:30 | Write a new staging model for payment transactions | VS Code, SQL |
| 11:30 | Add schema tests: not_null, unique, accepted_values | YAML |
| 13:00 | Create PR, run CI checks (sqlfluff + dbt test) | GitHub, GitHub Actions |
| 14:00 | PR review from senior: "Add incremental logic" | GitHub |
| 14:30 | Implement incremental: append strategy + partition | VS Code, dbt |
| 15:30 | Local test: `dbt run -s +model_name --target dev` | Terminal |
| 16:00 | Update documentation: model description, column docs | dbt docs |
| 16:30 | Self-study: Kimball book chapter 5 (SCD) | Book |

> **Reflection:** "Daily workflow = code + test + PR + learn. dbt is life."

### Senior BI Engineer — Banking

| Time | Activity | Tools |
|---|---|---|
| 8:00 | Review overnight Airflow DAGs, check SLA compliance | Airflow UI |
| 8:30 | Investigate: golden model took 45min (usually 10min) | Redshift Query History |
| 9:00 | Root cause: distribution key mismatch → broadcast join | EXPLAIN |
| 9:30 | Fix: change distribution style, test on dev | dbt, Redshift |
| 10:00 | Architecture review: new source integration plan | Miro, Teams |
| 11:00 | Design a data model for a new loan product | dbdiagram.io |
| 13:00 | Code review: junior's PR (3 models + tests) | GitHub |
| 13:30 | Mentor session: explain incremental strategies | Whiteboard |
| 14:30 | Semantic layer: MetricFlow metric definitions | dbt, YAML |
| 15:30 | OpenMetadata lineage integration | Python, API |
| 16:30 | Write ADR: "Why append over merge for transactions" | Confluence |
| 17:00 | Sprint planning prep | Jira |

> **Reflection:** "Mix of deep technical + architecture + mentoring. Own the platform, not just the models."

---

## 10. Vietnam Job Market Analysis

> "BI Engineer" in Vietnam often hides under many titles: "Analytics Engineer", "Data Engineer (BI)", or simply "BI Developer" but with a JD demanding dbt + Airflow. Read the JD carefully, don't just look at the title. If you see "dbt + warehouse + CI/CD" — that's a BI Engineer job.

### What the 2026 job ads say

<p align="center">
  <img src="../research/images/en/05-roadmap-skills.svg" alt="Top skills in DA, BI, BI Engineer and AE ads" width="100%">
</p>

- **Only 28 of 7,140 ads carry the exact title "BI Engineer".** Also search "Data Engineer" (1,568 ads), "BI Developer" and "Analytics Engineer". With 28 ads, the percentages below are only a hint.
- **Most requested skills:** SQL 93%, data modeling 75%, Power BI 64%, ETL/ELT 50%, Python 43%.
- **dbt and Airflow each appear in just 7% of BI Engineer ads**, but in 24% and 43% of Data Engineer ads, and 52% and 22% of Analytics Engineer ads. Learn them to widen your options, once SQL, modeling and one BI tool are solid.

> I collected these ads myself and extracted the numbers automatically. 93% come from LinkedIn, so treat them as a reference. Method, charts and limits are in the [market report](../research/README.en.md).

### Top Companies Hiring BI Engineers in Vietnam

| Tier | Companies | Stack |
|---|---|---|
| Banking | VPBank, Techcombank, MBBank, VIB | dbt + Redshift + Airflow |
| Fintech | MoMo, ZaloPay, Timo | dbt + cloud DW + Airflow |
| E-commerce | Shopee, Lazada, Tiki | dbt/Spark + BigQuery |
| Tech | VNG, Grab | dbt + Snowflake/BigQuery |
| Outsource/Consulting | Infinite Lambda, Holistics, NAB (VN) | dbt + various DW |

> The Stack column is a rough summary: it varies by team and may have changed. Always check the latest JD.

### Sample JD — Middle Analytics/BI Engineer

```text
(Ref: Infinite Lambda Vietnam, Holistics)

Requirements:
- 2+ years of experience with dbt + SQL
- Cloud data warehouse (Redshift/BigQuery/Snowflake)
- Data modeling: Kimball dimensional modeling
- CI/CD: Git, GitHub Actions / GitLab CI
- Testing: dbt tests, data quality frameworks
- Nice-to-have: Airflow, Python, LookML

Description:
- Design & build automated analytics pipelines
- Model, transform, test, document data using dbt
- Collaborate with engineers and client teams
- Performance optimization on cloud DW
- CI/CD pipeline maintenance

Salary: 25-50 million (depending on level + company)
Remote: Many hybrid/full-remote positions
```

### Hiring Trends (2026-2027)

> A survey published on December 24, 2026 found that **57.9%** of IT companies plan to scale back hiring of people with 0–2 years of experience, 17.6% are keeping numbers but making AI proficiency mandatory, and only 5.4% are hiring more ([VietnamNet](https://vietnamnet.vn/en/ai-pushes-nearly-60-of-vietnam-s-it-firms-to-cut-entry-level-hiring-2588045.html)). This covers IT as a whole, not data roles specifically.

| Trend | Impact |
|---|---|
| dbt v2 (Fusion) shipped Sep 2026; dbt Labs merged with Fivetran | Learn dbt v1.x well and track what changes in v2. The cert helps your CV stand out; the project is what gets discussed |
| Airflow 2 reached end of life in Apr 2026 | Learn Airflow 3. Experience upgrading from 2 to 3 is a plus |
| Remote work from VN for global companies | Higher salary range (USD-based) |
| Infinite Lambda, Indicium, etc. hiring in VN | Outsource AE/BI Eng growing |
| Modern data stack becoming standard | Snowflake/BQ + dbt + Airflow |
| DataOps culture | CI/CD skills a differentiator |

---

## 11. Learning Schedule Templates

> Transitioning to BI Engineer requires more patience than BI Developer because the scope is broader. 16 weeks part-time or 8 weeks full-time — enough to get a basic portfolio. But truly "production-ready" takes another 3-6 months on the job. Don't wait for perfection to apply — apply when you have the foundation, then keep learning on the job.

### Template A: Part-time (2h/day) — DA/BI → BI Engineer transition

**16-week plan**

| Week | Focus (2h/day) | Weekend project |
|---|---|---|
| 1-2 | Git workflow: branch, PR, merge | Setup personal repo |
| 3-4 | dbt Fundamentals course | Jaffle Shop project |
| 5-6 | dbt testing + docs | Add tests to project |
| 7-8 | Incremental models | Convert 3 models to incremental |
| 9-10 | Airflow basics | Simple DAG triggering dbt |
| 11-12 | CI/CD: GitHub Actions | Automated pipeline |
| 13-14 | Cloud DW deep-dive (Redshift/BQ) | Query optimization lab |
| 15-16 | Portfolio project: end-to-end pipeline | Deploy + document |

### Template B: Full-time intensive (8 weeks)

| Week | Morning (3h) | Afternoon (3h) | Output |
|---|---|---|---|
| 1 | SQL advanced + DW concepts | Git + terminal | Query portfolio |
| 2 | dbt Fundamentals | Hands-on: first project | dbt cert prep |
| 3 | dbt Advanced: incremental, macros | Build staging layer | 10 models |
| 4 | dbt testing + packages | Quality framework | Test suite |
| 5 | Airflow fundamentals | dbt + Airflow integration | Running DAG |
| 6 | CI/CD: Actions + sqlfluff | Automated pipeline | Full CI/CD |
| 7 | Cloud DW: Redshift optimization | Performance tuning | Playbook |
| 8 | Portfolio polish + docs | Interview prep | Ready! |

### Weekly tracking template

```text
| Week | dbt models written | Tests added | PRs merged | Concepts mastered |
|------|-------------------|-------------|------------|-------------------|
| W1   | 0 (setup)         | 0           | 0          | Git, CLI          |
| W2   | 3 staging         | 5           | 1          | dbt refs, sources |
| W3   | 5 staging + 2 mart| 12          | 2          | Incremental       |
| ...  | ...               | ...         | ...        | ...               |
```
