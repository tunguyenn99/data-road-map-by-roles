# 🔧 Analytics Engineer (AE) — Career Roadmap

<p align="center">
  <img src="../assets/en/role-ae.svg" alt="Analytics Engineer: the data refinery" width="100%">
</p>

<p align="center">
  <a href="../techstack/fundamentals/SQL.md"><img src="../assets/logos/postgresql.svg" alt="SQL" height="44"></a>&nbsp;
  <a href="../techstack/transformation/DBT.md"><img src="../assets/logos/dbt.svg" alt="dbt" height="44"></a>&nbsp;
  <a href="../techstack/fundamentals/GIT.md"><img src="../assets/logos/git.svg" alt="Git" height="44"></a>&nbsp;
  <a href="../techstack/fundamentals/PYTHON.md"><img src="../assets/logos/python.svg" alt="Python" height="44"></a>&nbsp;
  <a href="../techstack/orchestration/AIRFLOW.md"><img src="../assets/logos/airflow.svg" alt="Apache Airflow" height="44"></a>&nbsp;
  <a href="../techstack/storage/REDSHIFT.md"><img src="../assets/logos/redshift.svg" alt="Amazon Redshift" height="44"></a>&nbsp;
  <a href="../techstack/storage/BIGQUERY.md"><img src="../assets/logos/bigquery.svg" alt="BigQuery" height="44"></a>&nbsp;
  <a href="../techstack/storage/CLOUD-DW.md"><img src="../assets/logos/snowflake.svg" alt="Snowflake" height="44"></a>
</p>

> *Analytics Engineer is the newest role in the data world — born out of real pain. In the past, DAs wrote ad-hoc queries and DEs built pipelines — nobody owned the layer in between. The result? Inconsistent metrics, duplicated logic, bugs caught too late. AE emerged to solve exactly that problem. If Data Engineers build the pipes and Data Analysts find the gold at the end of the pipe — then Analytics Engineers are the ones who build the refinery: turning raw ore into pure gold, with quality control, process, and documentation. AE is the youngest role in data, but it's becoming the "backbone" of every modern data team. You don't just write SQL — you build the system the whole organization trusts.*

<!-- -->

> 💬 **Personal view:** Everything here is based on my own experience and perspective, and doesn't represent every point of view. If it doesn't match yours, please just let it slide, haha 😄

## 1. Role Overview

**Analytics Engineer** is the bridge between Data Engineering and Data Analysis. AE owns the transformation layer — turning raw data into trusted, modeled datasets that the entire organization can use. AE applies software engineering best practices (version control, testing, CI/CD, documentation) to analytics code.

### Position in the Data Team

```text
Data Engineer → [Raw Data] → Analytics Engineer → [Modeled Data] → Data Analyst/BI
     ↓                              ↓                                    ↓
Ingestion, Platform          Transform, Model, Test              Analysis, Insight
```

### Core Responsibilities

- Design & maintain data models (staging → intermediate → marts)
- Write & optimize SQL transformations (dbt)
- Implement data tests & quality monitoring
- Build semantic layer / metrics definitions
- Document data models for downstream consumers
- Own data lineage & impact analysis
- CI/CD for analytics code
- Collaborate: upstream (DE) for data sources, downstream (DA/BI) for requirements
- Data governance: ownership, access control, PII handling

### Typical Day

| Time | Activity |
|---|---|
| 8:30 - 9:30 | Check dbt run results, data quality alerts |
| 9:30 - 11:00 | Code: new models, refactor existing, write tests |
| 11:00 - 12:00 | PR review, collaborate with DA on data needs |
| 13:00 - 15:00 | Deep work: complex modeling, performance optimization |
| 15:00 - 16:00 | Documentation, metric definitions |
| 16:00 - 17:30 | Sprint ceremonies, stakeholder sync |

---

## 2. Skill Matrix by Level

> Unlike DA, the AE skill matrix leans more heavily on "engineering discipline." You don't just need to write correct SQL — you need to write SQL that has tests, docs, and CI/CD. Each level is a step from being a "coder" to being a "system designer." If you've ever been frustrated because "the query is correct but nobody maintains it" — the AE mindset will set you free.

### Technical Skills

| Skill | Intern | Fresher | Junior | Mid | Senior |
|---|:---:|:---:|:---:|:---:|:---:|
| SQL | Basics | JOINs, CTEs, Window fn | Optimization, advanced | Architecture-aware | Design patterns |
| dbt | - | Models, sources, basic tests | Incremental, macros, packages | Testing strategy, slim CI | Framework design, custom materializations |
| Data Modeling | - | Star schema concept | Kimball, SCD | Data Vault, advanced patterns | Enterprise modeling |
| Python | Basics | Scripting | dbt packages, automation | Testing frameworks | Platform tools |
| Git & CI/CD | - | Commit, push | Branching, PR | Pipeline design | GitOps strategy |
| Cloud DW (Redshift/BQ/Snowflake) | - | Basic queries | Distribution, performance | Cost optimization | Architecture |
| Data Quality | - | Understand tests | Write custom tests | Quality framework | Observability platform |
| Semantic Layer | - | - | Use metrics | Design MetricFlow/Cube | Enterprise metrics |
| Orchestration (Airflow) | - | - | Understand DAGs | Configure, troubleshoot | Design patterns |
| Data Governance | - | - | Docs, lineage | Ownership, classification | Framework design |
| Coding with AI | Ask to understand errors | Draft models and tests | AI writes, you review and test | Semantic layer, metadata for AI agents | Team-wide AI standards, access control |

### Soft Skills

| Skill | Intern | Fresher | Junior | Mid | Senior |
|---|:---:|:---:|:---:|:---:|:---:|
| Business Understanding | - | Domain basics | Metrics meaning | Define metrics | Strategy alignment |
| Documentation | Notes | README | Model docs, wiki | Standards, ADRs | Knowledge platform |
| Collaboration | Pair work | Team tasks | Cross-function | Lead initiatives | Org-wide influence |
| Code Review | - | Receive | Give + receive | Design feedback | Architecture review |
| Mentoring | - | - | - | Guide juniors | Build team practices |

---

## 3. Detailed Learning Path

> The AE journey is like constructing a building: first you pour the SQL + dbt foundation, then you erect the testing + CI/CD framework, and only then do you start designing the architecture. Don't rush into Data Vault when you can't yet write an incremental model that runs correctly. Solid foundation > fancy patterns. And remember: "dbt is just SQL" — but the discipline around it is what changes the game.

<p align="center">
  <img src="../assets/en/journey-ae.svg" alt="Four learning stages from Intern to Senior" width="100%">
</p>

### Phase 1: Foundation (Intern → Fresher) — 0-6 months

**Goal:** SQL mastery, dbt basics, understand data pipeline

| Week | Topic | Output |
|---|---|---|
| 1-3 | SQL deep-dive: JOINs, window fn, CTEs, subqueries | 30+ practice queries |
| 4-6 | Git workflow: branches, PRs, merge conflicts | Collaborative project |
| 7-9 | Data warehouse concepts: facts, dimensions, star schema | Model diagram |
| 10-12 | dbt fundamentals: models, sources, refs, freshness | dbt Learn certificate |
| 13-16 | dbt testing: schema tests, data tests, custom tests | Test suite |
| 17-20 | dbt docs: descriptions, docs blocks, lineage | Documented project |
| 21-24 | Mini project: build staging + marts layer from raw | Portfolio piece #1 |

### Phase 2: Core Competency (Fresher → Junior) — 6-12 months

**Goal:** Build production-ready dbt project, own data models

| Week | Topic | Output |
|---|---|---|
| 1-4 | Incremental models: append, merge, delete+insert | Incremental patterns |
| 5-8 | dbt macros & Jinja: DRY principles, reusable code | Macro library |
| 9-12 | Data modeling patterns: SCD, snapshots, bridge tables | Complex model |
| 13-16 | dbt packages: dbt-utils, dbt-expectations, codegen | Package usage |
| 17-20 | CI/CD: GitHub Actions + sqlfluff + dbt slim CI | Pipeline setup |
| 21-24 | Project: full dbt project with tests, docs, CI/CD | Portfolio piece #2 |

### Phase 3: Advanced (Junior → Mid) — 12-24 months

**Goal:** Design data architecture, own metrics layer

| Month | Topic | Output |
|---|---|---|
| 1-2 | Advanced modeling: Data Vault 2.0, activity schema | Pattern library |
| 3-4 | Semantic layer: dbt Semantic Layer (MetricFlow), Cube | Metrics layer |
| 5-6 | Performance: warehouse-specific optimization | Performance playbook |
| 7-8 | Orchestration: Airflow/Dagster + dbt integration | Production pipeline |
| 9-10 | Data governance: lineage, catalog, quality SLAs | Governance setup |
| 11-12 | Cross-domain modeling: multi-team, data mesh influence | Domain model |

### Phase 4: Expert (Mid → Senior) — 24+ months

**Goal:** Platform design, define data strategy

| Month | Topic | Output |
|---|---|---|
| 1-3 | Analytics platform architecture: end-to-end design | Architecture blueprint |
| 4-6 | AI-ready data modeling: context engineering, feature stores | AI integration |
| 7-9 | Data mesh implementation: domain ownership, contracts | Mesh framework |
| 10-12 | Technical leadership: hiring, standards, culture | Team building |
| Ongoing | Conference talks, open source contribution, thought leadership | Community impact |

---

## 4. Resources

> The AE community is one of the most open and helpful communities in tech. dbt Slack has thousands of people ready to help you debug a macro at 2 AM. Take full advantage — don't learn alone when a whole community is waiting for you to ask. And "dbt Discourse" is where you'll see senior AEs explain architecture decisions — you'll learn as much as from any book.

### Courses (Verified ✓)

| Course | Platform | Level | Link |
|---|---|---|---|
| dbt Fundamentals | dbt Learn | Beginner | [Link](https://learn.getdbt.com/courses/dbt-fundamentals) |
| dbt Advanced Materializations | dbt Learn | Mid | [Link](https://learn.getdbt.com/courses/advanced-materializations) |
| Jinja, Macros, Packages | dbt Learn | Mid | [Link](https://learn.getdbt.com/courses/jinja-macros-packages) |
| Data Warehouse Fundamentals | Udemy | Beginner | [Link](https://www.udemy.com/course/data-warehouse-fundamentals-for-beginners/) |
| The Complete dbt Bootcamp | Udemy | All | [Link](https://www.udemy.com/course/complete-dbt-data-build-tool-bootcamp/) |
| Data Engineering Zoomcamp | DataTalks.Club | All (Free) | [Link](https://github.com/DataTalksClub/data-engineering-zoomcamp) |
| Analytics Engineering Guide | dbt Docs | All (Free) | [Link](https://docs.getdbt.com/guides/best-practices) |

### Books

| Book | Author | Level |
|---|---|---|
| Analytics Engineering with SQL and dbt | Rui Machado & Hélder Russa | ⭐ Core |
| The Data Warehouse Toolkit (3rd Ed) | Ralph Kimball | Mid-Senior |
| Fundamentals of Data Engineering | Joe Reis & Matt Housley | Mid |
| Building a Scalable Data Warehouse with Data Vault 2.0 | Daniel Linstedt | Senior |
| Data Mesh | Zhamak Dehghani | Senior |
| Designing Data-Intensive Applications | Martin Kleppmann | Senior |

### Certifications

| Cert | Organization | Value |
|---|---|---|
| [dbt Analytics Engineering Certification](https://www.getdbt.com/certifications/analytics-engineer-certification-exam) | dbt Labs | ⭐⭐ Recommended. Based on dbt 1.11: 65 questions, 2 hours, 65% to pass, USD 200 |
| Snowflake SnowPro Core | Snowflake | Cloud DW |
| [AWS Certified Data Engineer – Associate](https://aws.amazon.com/certification/certified-data-engineer-associate/) | AWS | Cloud platform |
| Google Professional Data Engineer | GCP | Platform breadth |
| Astronomer Certification (Airflow) | Astronomer | Orchestration |

### Key Blogs & Resources

| Resource | Link |
|---|---|
| dbt Developer Blog | [getdbt.com/blog](https://www.getdbt.com/blog/) |
| dbt Best Practices | [docs.getdbt.com/best-practices](https://docs.getdbt.com/best-practices) |
| Analytics Engineering Guide (dbt) | [docs.getdbt.com/guides](https://docs.getdbt.com/guides/) |
| Locally Optimistic | [locallyoptimistic.com](https://locallyoptimistic.com/) |
| The Analytics Engineering Roundup (newsletter) | Substack |
| analyticsengineering.com | [analyticsengineering.com](https://www.analyticsengineering.com/) |
| State of Analytics Engineering 2026 (annual report) | [getdbt.com/resources](https://www.getdbt.com/resources/state-of-analytics-engineering-2026) |

### Communities

| Resource | Link |
|---|---|
| dbt Community (Slack) | [community.getdbt.com](https://community.getdbt.com/) |
| dbt Discourse | [discourse.getdbt.com](https://discourse.getdbt.com/) |
| DataTalks.Club | [datatalks.club](https://datatalks.club/) |
| Locally Optimistic Slack | [locallyoptimistic.com](https://locallyoptimistic.com/) |
| r/dataengineering | [reddit.com/r/dataengineering](https://www.reddit.com/r/dataengineering/) |

---

## 5. Suggested Portfolio Projects

> In the AE world, portfolio = GitHub repo. You don't need pretty slides or PowerPoint. A dbt repo with a clear README, tests running green, and beautifully generated docs — that's your strongest "CV." Write code as if a senior is reviewing your PR right now.

### Intern/Fresher Level

1. **dbt Starter Project** — Staging + marts from a public dataset (Jaffle Shop extended)
2. **SQL Window Functions Lab** — 20 challenges with real scenarios
3. **Git Workflow Practice** — Branching, PRs, conflict resolution

### Junior Level

1. **Full dbt Project** — Sources → staging → intermediate → marts → docs → tests → CI
2. **Incremental Models** — Handle late-arriving data, backfill strategy
3. **dbt + Airflow Integration** — Orchestrated runs, freshness checks

### Mid Level

1. **Semantic Layer** — MetricFlow / Cube.js metrics for the org
2. **Data Quality Framework** — Custom tests, SLA monitoring, alerting
3. **Multi-team dbt Project** — Domain ownership, cross-refs, packages

### Senior Level

1. **Analytics Platform Design** — Full architecture: ingestion → transform → serve
2. **Data Mesh Transformation** — Domain-oriented dbt mono-repo → multi-repo
3. **AI Context Layer** — dbt models designed for LLM consumption (context engineering)

---

## 6. Interview Prep

> AE interviews differ from DA in one key way: they want to see you "think like an engineer." Not just a correct query — you need to explain why you chose incremental over full-refresh, why you split a model into 3 layers instead of merging into 1. Be ready to draw architecture on a whiteboard. And always explain trade-offs — that's the mark of someone with real experience.

### Technical Questions (by level)

**Fresher/Junior:**

- ref() vs source() in dbt — when do you use which?
- Incremental model: explain the is_incremental() macro
- Star schema: fact vs dimension table — design for e-commerce orders
- dbt test: schema test vs data test — examples?

**Mid:**

- A project has 500 models and runs for 3h — optimization strategy?
- Design a data model for SCD Type 2 with dbt snapshots
- Slim CI: explain and implement
- Handling late-arriving facts in an incremental model

**Senior:**

- Data mesh: when do you split a dbt mono-repo into multi-repo?
- Semantic layer strategy: centralized metrics vs domain metrics
- AI & analytics engineering: what is context engineering? How does it affect modeling?
- Build an AE team from 0: hiring, onboarding, standards, culture

### System Design Questions

1. **Design a transformation layer** for a banking app: transactions, customers, products
2. **Design a data quality framework**: automated testing, monitoring, alerting, SLA
3. **Design a CI/CD pipeline** for dbt: dev → staging → prod, rollback strategy

---

## 7. Salary Benchmark (VN Market 2025-2026)

> Few people combine SQL, modeling and engineering habits, so AEs have some leverage in negotiations. But the pay only comes with proof: a dbt repo that runs, with tests and CI, and the ability to explain why you designed it that way. A cert helps your CV stand out; it does not replace the project.

<p align="center">
  <img src="../assets/en/salary-ae.svg" alt="Salary range by level" width="100%">
</p>

| Level | YoE | Salary Range (VND/month) | Note |
|---|---|---|---|
| Intern | 0 | 4-8 million | Learning dbt + SQL |
| Fresher | 0-1 | 10-18 million | dbt basics |
| Junior | 1-2 | 15-30 million | Independent models |
| Mid | 2-4 | 28-55 million | Architecture ownership |
| Senior | 4-7+ | 35-80 million | Platform strategy |
| Staff/Principal | 7+ | 65-130+ million | Org-wide influence |

> *By the tables in this roadmap set, an AE earns about 25–45% more than a DA from Junior to Senior. No large survey confirms the Senior AE range.*

### Market cross-check (checked Jan 2027)

| Source | Comparison group | Published range (million VND/month) |
|---|---|---|
| [INDA](https://indaacademy.vn/cau-chuyen-nganh-data/muc-luong-analytics-engineer/) (training center, reference figures) | Analytics Engineer: Junior / Mid / Senior–Lead | 15–25 / 25–40 / 40–70+ |
| [CareerLink May 2026](https://www.careerlink.vn/cam-nang-viec-lam/tu-van-nghe-nghiep/nhu-cau-tuyen-dung-data-engineer) | Data Engineer: Junior / Mid / Senior / Lead | 15–25 / 25–45 / 40–70 / 60–120 |
| ITviec 2025–2026, via [TechData](https://techdata.ai/muc-luong-data-engineer-2026-va-du-bao-2027-cloud-ai-va-data-platform-dang-day-gia-tri-nghe-ky-su-du-lieu-len-dau/) | Data Engineer median, 3–4 yrs | 56.9 |
| [2026 job ads](../research/README.en.md#10-advertised-salaries) (my own collection) | Combined DE + AE + BI Engineer: Junior / Mid / Senior, median floor to 75th-percentile ceiling | 13–29 / 20–60 / 35–78 |

> **How to read this:** The lower part of each range matches the market; the upper part is more optimistic. Expect Mid above 40–45 million and Senior above 70 million only at tech companies, foreign companies or remote jobs. Senior was lowered from 45–90 to 35–80 million (Jan 2027) based on Data Engineer and AE job ads, whose median ceiling is 60 million. Only 1 Senior AE ad in that group states pay, and no large Vietnamese survey separates AE yet.

---

## 8. Career Progression Paths from AE

> A senior AE is not the peak — it's a launchpad. From here you can choose to go deeper into platform engineering, pivot into data architecture, or lead a whole team. AE is a role for people who love building — and when the system gets complex enough, you'll naturally become an architect.

```text
AE Senior ─┬─→ Staff/Principal AE
           ├─→ Data Platform Engineer
           ├─→ Head of Analytics Engineering
           ├─→ Data Architect
           └─→ Engineering Manager (Data)
```

---

## 9. AE in 2027 and Beyond

> Today, AEs no longer just write SQL — they design systems for both humans and AI to consume. The future waits for no one. AI is changing how we code, test, and even design models. If you start now, you'll be the one shaping this role — not the one chasing it. "dbt changed the game once. Context engineering is changing it again."

Based on the [dbt Labs State of Analytics Engineering 2026](https://www.getdbt.com/resources/state-of-analytics-engineering-2026) and the past year's tooling changes:

### 3 new responsibilities of AE

1. **System Designer** — Focus on how the system of models works, domain boundaries, metric consistency
2. **Governance Owner** — Data contracts, quality SLAs, lineage
3. **AI Context Provider** — Provide trusted context for LLM/AI systems

### AI impact

- 72% of the 363 respondents **prioritize** AI-assisted coding, but only 24% prioritize AI for managing pipelines. Code gets written faster, while testing and monitoring are still on you
- AI handles boilerplate → AE focuses on design & governance
- New: **Context Engineering** — design models for AI consumption

### Key trends

- **dbt v2.0 (Fusion)** went GA on September 14, 2026, with v1.x still alongside. dbt Labs and Fivetran completed their merger on June 1, 2026
- **SQLMesh** moved to the Linux Foundation (March 2026) and is an open-source option worth knowing besides dbt
- **Airflow 2** reached end of life on April 22, 2026; learn Airflow 3
- Semantic layer adoption growing
- Data contracts between domains
- Shift from model production → system design
- Data quality = product quality

---

## 10. Day-in-the-Life Stories

> Theory is one thing — but what does sitting and coding dbt for 8 hours actually look like? Below are 3 typical days at 3 levels. You'll see clearly: the higher the level, the less code, the more design + communication. But at every level, the feeling of merging a PR and seeing CI go green — is always satisfying.

### Fresher AE — Startup

| Time | Activity | Tools |
|---|---|---|
| 9:00 | Pull latest code, check CI on main | Git, GitHub |
| 9:30 | Pick up ticket: "Add staging model for Stripe payments" | Jira |
| 10:00 | Read source docs, understand schema | Stripe docs |
| 10:30 | Write `stg_stripe__payments.sql`: clean, rename, cast | VS Code, dbt |
| 11:00 | Add YAML config: tests, descriptions | VS Code |
| 11:30 | Local run: `dbt run -s stg_stripe__payments` | Terminal |
| 13:00 | Fix: column type mismatch | VS Code |
| 13:30 | Add source freshness check | YAML |
| 14:00 | Create PR, write description | GitHub |
| 14:30 | Senior reviews: "Add custom test for amount > 0" | GitHub |
| 15:00 | Add custom test, push fix | VS Code, Git |
| 15:30 | PR merged! Check CI deployment | GitHub Actions |
| 16:00 | Document existing customer models | dbt docs |
| 16:30 | Self-study: incremental models | dbt docs |

> **Takeaway:** "Daily = code → test → PR → deploy. Fast feedback loop. dbt community helps a lot."

### Mid AE — E-commerce / Banking

| Time | Activity | Tools |
|---|---|---|
| 8:30 | Check Airflow DAG results: all green ✅ | Airflow UI |
| 9:00 | Standup: update on customer mart refactoring | Teams |
| 9:30 | Design: break monolithic model → 3 intermediate + 1 mart | dbdiagram.io |
| 10:30 | Implement SCD2 with merge strategy | dbt, SQL |
| 11:30 | Write reusable macro: SCD2 pattern for team | Jinja |
| 13:00 | Meeting with DA: "What metrics do you need?" | Teams |
| 13:30 | Define MetricFlow metrics: GMV, AOV, order_count | YAML |
| 14:30 | Performance investigation: query timeout | EXPLAIN |
| 15:00 | Fix: add sort key, change dist style | dbt config |
| 15:30 | Update data quality tests: volume checks | dbt-expectations |
| 16:00 | Code review: junior's first incremental model | GitHub |
| 16:30 | Write ADR: modeling decisions for new domain | dbt docs |

> **Takeaway:** "Own 1-2 domains. Balance between deep technical work and cross-team collaboration."

### Senior AE — Platform scale

| Time | Activity | Tools |
|---|---|---|
| 8:00 | Review: dbt platform job failures across 5 domains | dbt platform |
| 8:30 | Design: data contract between payment & customer domains | YAML, Notion |
| 9:30 | Architecture decision: mono-repo vs multi-repo for data mesh | Miro |
| 10:30 | Implement: custom materialization for slowly-updating dims | Jinja, Python |
| 11:30 | Present: "Context Engineering for AI" to data leadership | Slides |
| 13:00 | Interview: mid AE candidate | Zoom |
| 14:00 | Define: analytics platform roadmap Q3 | Notion |
| 15:00 | Open source: contribute fix to dbt-utils package | GitHub |
| 16:00 | 1:1 mentoring: help junior design their first mart | VS Code, Slack |
| 17:00 | Write: blog post on semantic layer patterns | Notion |

> **Takeaway:** "Less model writing, more system design + governance + team building. AI-readiness is the new frontier."

---

## 11. Vietnam Job Market Analysis

> AE is a role at the "early majority" stage in Vietnam. Many companies call you a "BI Engineer" or "Data Engineer" but you're actually doing AE work. Understanding this keeps you from missing opportunities just because of a different title. Read the JD carefully — if you see "dbt + modeling + testing," that's AE.

### AE Demand in Vietnam (2025-2026)

- AE is the **newest** role in data — JDs appeared ~2022 in Vietnam
- Few candidates have the full skill set → pay is usually higher than DA at the same YoE, and close to DE
- A survey published on December 24, 2026 found that **57.9%** of IT companies plan to scale back hiring of people with 0–2 years of experience, 17.6% are keeping numbers but making AI proficiency mandatory, and only 5.4% are hiring more ([VietnamNet](https://vietnamnet.vn/en/ai-pushes-nearly-60-of-vietnam-s-it-firms-to-cut-entry-level-hiring-2588045.html)). This covers IT as a whole, not data roles specifically. So moving into AE from DA/BI/DE is usually easier than entering as a fresher
- Many companies use a different role title (BI Engineer, Data Engineer) but do AE work

### What the 2026 job ads say

<p align="center">
  <img src="../research/images/en/05-roadmap-skills.svg" alt="Top skills in DA, BI, BI Engineer and AE ads" width="100%">
</p>

- **88 ads carry the title "Analytics Engineer"**, about 1.2% of the total. HCMC has 64%. The title is still rare, so also search "Data Engineer" ads that mention dbt.
- **Most requested skills:** SQL 91%, Python 74%, data modeling 69%, Power BI 53%, dbt 52%, Git 31%. Nearly half the ads never mention dbt, so SQL and modeling are still the base.
- **Entry level:** only 5% of ads take a Fresher or Junior, and none take an Intern. Moving over from DA, BI or DE is the more realistic route.

> I collected these ads myself and extracted the numbers automatically. 93% come from LinkedIn, so treat them as a reference. Method, charts and limits are in the [market report](../research/README.en.md).

### Top Companies Hiring AE/dbt

| Company | Role title | Stack |
|---|---|---|
| Infinite Lambda (VN) | Analytics Engineer | dbt + BQ/Snowflake |
| Holistics | Analytics Engineer | dbt + Holistics platform |
| Grab | Analytics Engineer | dbt + BigQuery |
| MoMo | Data Engineer (AE work) | dbt + cloud DW |
| Techcombank | BI/Analytics Engineer | dbt + Redshift + Airflow |
| Shopee | Data Analyst (modeling) | dbt-like + BigQuery |
| Remote global | AE (full-remote VN) | dbt + Snowflake + Fivetran |

> The Stack column is a rough summary: it varies by team and may have changed. Always check the latest JD.

### Sample JD — Analytics Engineer (Remote, global)

```text
(Ref: Infinite Lambda, Analytics Engineering openings for VN)

Requirements:
- 2+ years SQL + dbt experience
- Strong data modeling (Kimball methodology)
- Git workflow, CI/CD (GitHub Actions)
- Cloud DW: BigQuery / Snowflake / Redshift
- dbt tests, documentation, packages
- Good English communication (client-facing)

Nice to have:
- MetricFlow / Semantic layer
- Airflow / Dagster orchestration
- Python scripting
- Looker / LookML

Compensation: $2,000-4,000 USD/month (remote for global client)
= 50-100 million VND
```

### Hiring Trends (2026-2027)

| Trend | Impact |
|---|---|
| dbt certification | Helps your CV stand out; the project still decides |
| Remote work | VN AE can work for EU/US companies |
| AI + AE convergence | Context engineering = new skill |
| Data contracts emerging | AE owns interface definitions |
| Semantic layer standardization | MetricFlow/Cube.js knowledge valuable |

---

## 12. Learning Schedule Templates

> Learning dbt isn't about reading docs — it's about writing code every day. 30 minutes/day committed to GitHub is worth more than reading 3 hours of books on the weekend. Consistency beats intensity. And every commit = every step forward, no matter how small.

### Template A: Part-time (2h/day) — DA transitioning to AE

**Condensed 20-week plan (a more detailed 24-week version: [ROADMAP-SWITCH-DA-TO-AE.md](./ROADMAP-SWITCH-DA-TO-AE.md))**

| Week | Focus (2h/day weekday + 3h weekend) | Milestone |
|---|---|---|
| 1-3 | Git + CLI fundamentals | Comfortable with terminal |
| 4-6 | dbt Fundamentals course | dbt Learn certificate |
| 7-9 | Build first dbt project (10 models) | GitHub repo |
| 10-12 | Testing + documentation | 100% test coverage |
| 13-15 | Incremental models + macros | Production patterns |
| 16-18 | CI/CD setup | Automated pipeline |
| 19-20 | Portfolio polish + cert prep | Ready to apply |

### Template B: Full-time intensive (10 weeks)

| Week | Focus | Daily schedule (8h) | Output |
|---|---|---|---|
| 1 | SQL mastery | 4h practice + 4h theory | Query portfolio |
| 2 | Git + dbt setup | 3h Git + 5h dbt basics | First dbt project |
| 3 | dbt models: staging | 8h hands-on modeling | 8 staging models |
| 4 | dbt models: marts | 8h hands-on modeling | 5 mart models |
| 5 | Testing + docs | 4h tests + 4h documentation | Full test suite |
| 6 | Incremental + macros | 6h implementation + 2h theory | Production patterns |
| 7 | CI/CD + deployment | 8h pipeline setup | Automated CI |
| 8 | Airflow integration | 6h Airflow + 2h integration | Running DAG |
| 9 | Portfolio project | 8h building | Complete project |
| 10 | Cert prep + interviews | 4h study + 4h mock interviews | Certified! |

### Tracking spreadsheet

```text
| Week | Models written | Tests | PRs | dbt commands mastered | Cert prep % |
|------|---------------|-------|-----|----------------------|-------------|
| W1   | 0             | 0     | 0   | run, test            | 0%          |
| W2   | 3             | 5     | 1   | run, test, docs      | 10%         |
| W3   | 8             | 15    | 2   | + source, seed       | 20%         |
| W4   | 13            | 25    | 3   | + snapshot           | 30%         |
| ...  | 25+           | 50+   | 8+  | All core commands    | 80%+        |
```
