# 🔧 Analytics Engineer (AE) — Career Roadmap

<p align="center">
  <img src="../assets/vi/role-ae.svg" alt="Analytics Engineer: nhà máy lọc dữ liệu" width="100%">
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

> *Analytics Engineer là role mới nhất trong thế giới data — sinh ra từ nỗi đau thực sự. Trước đây, DA viết query ad-hoc, DE build pipeline — không ai sở hữu cái ở giữa. Kết quả? Metric không nhất quán, logic trùng lặp, bugs phát hiện muộn. AE ra đời để giải quyết đúng vấn đề đó. Nếu Data Engineer xây đường ống, Data Analyst tìm vàng cuối đường ống — thì Analytics Engineer là người xây nhà máy lọc: biến quặng thô thành vàng ròng, có kiểm định chất lượng, có quy trình, có documentation. AE là role trẻ nhất trong data nhưng đang trở thành "backbone" của mọi modern data team. Bạn không chỉ viết SQL — bạn xây hệ thống mà cả tổ chức tin tưởng.*

<!-- -->

> 💬 **Góc nhìn cá nhân:** Nội dung ở đây dựa trên kinh nghiệm và góc nhìn của bản thân mình, không đại diện cho tất cả mọi quan điểm. Nếu thấy lệch so với góc nhìn của bạn thì vui lòng bỏ qua nhé, haha 😄

## 1. Tổng quan vai trò

**Analytics Engineer** là bridge giữa Data Engineering và Data Analysis. AE sở hữu transformation layer — biến raw data thành trusted, modeled datasets mà toàn bộ tổ chức có thể sử dụng. AE áp dụng software engineering best practices (version control, testing, CI/CD, documentation) vào analytics code.

### Vị trí trong Data Team

```text
Data Engineer → [Raw Data] → Analytics Engineer → [Modeled Data] → Data Analyst/BI
     ↓                              ↓                                    ↓
Ingestion, Platform          Transform, Model, Test              Analysis, Insight
```

### Responsibilities chính

- Thiết kế & maintain data models (staging → intermediate → marts)
- Viết & tối ưu SQL transformations (dbt)
- Implement data tests & quality monitoring
- Build semantic layer / metrics definitions
- Document data models cho downstream consumers
- Own data lineage & impact analysis
- CI/CD cho analytics code
- Collaborate: upstream (DE) cho data sources, downstream (DA/BI) cho requirements
- Data governance: ownership, access control, PII handling

### Typical Day

| Thời gian | Hoạt động |
|---|---|
| 8:30 - 9:30 | Check dbt run results, data quality alerts |
| 9:30 - 11:00 | Code: new models, refactor existing, write tests |
| 11:00 - 12:00 | PR review, collaborate với DA on data needs |
| 13:00 - 15:00 | Deep work: complex modeling, performance optimization |
| 15:00 - 16:00 | Documentation, metric definitions |
| 16:00 - 17:30 | Sprint ceremonies, stakeholder sync |

---

## 2. Skill Matrix theo Level

> Khác với DA, skill matrix của AE nặng về "engineering discipline" hơn. Bạn không chỉ cần viết SQL đúng — bạn cần viết SQL có test, có docs, có CI/CD. Mỗi level là một bước từ "người code" sang "người thiết kế hệ thống." Nếu bạn từng frustrated vì "query đúng nhưng không ai maintain" — AE mindset sẽ giải phóng bạn.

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
| Dùng AI khi code | Hỏi để hiểu lỗi | Viết nháp model, test | AI viết, bạn review và test | Semantic layer, metadata cho AI agent | Chuẩn AI cho cả team, kiểm soát quyền |

### Soft Skills

| Skill | Intern | Fresher | Junior | Mid | Senior |
|---|:---:|:---:|:---:|:---:|:---:|
| Business Understanding | - | Domain basics | Metrics meaning | Define metrics | Strategy alignment |
| Documentation | Notes | README | Model docs, wiki | Standards, ADRs | Knowledge platform |
| Collaboration | Pair work | Team tasks | Cross-function | Lead initiatives | Org-wide influence |
| Code Review | - | Receive | Give + receive | Design feedback | Architecture review |
| Mentoring | - | - | - | Guide juniors | Build team practices |

---

## 3. Learning Path chi tiết

> Con đường của AE giống như xây một tòa nhà: trước tiên phải đổ móng SQL + dbt, rồi dựng khung testing + CI/CD, rồi mới bắt đầu thiết kế kiến trúc. Đừng vội nhảy vào Data Vault khi còn chưa viết nổi một incremental model chạy đúng. Solid foundation > fancy patterns. Và nhớ: "dbt is just SQL" — nhưng discipline xung quanh nó mới là thứ thay đổi cuộc chơi.

<p align="center">
  <img src="../assets/vi/journey-ae.svg" alt="Bốn chặng học từ Intern tới Senior" width="100%">
</p>

### Phase 1: Foundation (Intern → Fresher) — 0-6 tháng

**Mục tiêu:** SQL mastery, dbt basics, understand data pipeline

| Tuần | Chủ đề | Output |
|---|---|---|
| 1-3 | SQL deep-dive: JOINs, window fn, CTEs, subqueries | 30+ practice queries |
| 4-6 | Git workflow: branches, PRs, merge conflicts | Collaborative project |
| 7-9 | Data warehouse concepts: facts, dimensions, star schema | Model diagram |
| 10-12 | dbt fundamentals: models, sources, refs, freshness | dbt Learn certificate |
| 13-16 | dbt testing: schema tests, data tests, custom tests | Test suite |
| 17-20 | dbt docs: descriptions, docs blocks, lineage | Documented project |
| 21-24 | Mini project: build staging + marts layer from raw | Portfolio piece #1 |

### Phase 2: Core Competency (Fresher → Junior) — 6-12 tháng

**Mục tiêu:** Build production-ready dbt project, own data models

| Tuần | Chủ đề | Output |
|---|---|---|
| 1-4 | Incremental models: append, merge, delete+insert | Incremental patterns |
| 5-8 | dbt macros & Jinja: DRY principles, reusable code | Macro library |
| 9-12 | Data modeling patterns: SCD, snapshots, bridge tables | Complex model |
| 13-16 | dbt packages: dbt-utils, dbt-expectations, codegen | Package usage |
| 17-20 | CI/CD: GitHub Actions + sqlfluff + dbt slim CI | Pipeline setup |
| 21-24 | Project: full dbt project with tests, docs, CI/CD | Portfolio piece #2 |

### Phase 3: Advanced (Junior → Mid) — 12-24 tháng

**Mục tiêu:** Design data architecture, own metrics layer

| Tháng | Chủ đề | Output |
|---|---|---|
| 1-2 | Advanced modeling: Data Vault 2.0, activity schema | Pattern library |
| 3-4 | Semantic layer: dbt Semantic Layer (MetricFlow), Cube | Metrics layer |
| 5-6 | Performance: warehouse-specific optimization | Performance playbook |
| 7-8 | Orchestration: Airflow/Dagster + dbt integration | Production pipeline |
| 9-10 | Data governance: lineage, catalog, quality SLAs | Governance setup |
| 11-12 | Cross-domain modeling: multi-team, data mesh influence | Domain model |

### Phase 4: Expert (Mid → Senior) — 24+ tháng

**Mục tiêu:** Platform design, define data strategy

| Tháng | Chủ đề | Output |
|---|---|---|
| 1-3 | Analytics platform architecture: end-to-end design | Architecture blueprint |
| 4-6 | AI-ready data modeling: context engineering, feature stores | AI integration |
| 7-9 | Data mesh implementation: domain ownership, contracts | Mesh framework |
| 10-12 | Technical leadership: hiring, standards, culture | Team building |
| Ongoing | Conference talks, open source contribution, thought leadership | Community impact |

---

## 4. Resources

> AE community là một trong những community mở và helpful nhất trong tech. dbt Slack có hàng ngàn người sẵn sàng giúp bạn debug macro lúc 2h sáng. Tận dụng tối đa — đừng học một mình khi cả một cộng đồng đang đợi bạn hỏi. Và "dbt Discourse" là nơi bạn thấy senior AE giải thích architecture decisions — học không thua sách nào.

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

| Sách | Tác giả | Level |
|---|---|---|
| Analytics Engineering with SQL and dbt | Rui Machado & Hélder Russa | ⭐ Core |
| The Data Warehouse Toolkit (3rd Ed) | Ralph Kimball | Mid-Senior |
| Fundamentals of Data Engineering | Joe Reis & Matt Housley | Mid |
| Building a Scalable Data Warehouse with Data Vault 2.0 | Daniel Linstedt | Senior |
| Data Mesh | Zhamak Dehghani | Senior |
| Designing Data-Intensive Applications | Martin Kleppmann | Senior |

### Certifications

| Cert | Tổ chức | Giá trị |
|---|---|---|
| [dbt Analytics Engineering Certification](https://www.getdbt.com/certifications/analytics-engineer-certification-exam) | dbt Labs | ⭐⭐ Nên có. Thi theo dbt 1.11: 65 câu, 2 giờ, đạt từ 65%, 200 USD |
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

## 5. Portfolio Projects gợi ý

> Trong thế giới AE, portfolio = GitHub repo. Không cần slide đẹp, không cần PowerPoint. Một repo dbt có README rõ ràng, tests chạy xanh, docs generate ra đẹp — đó là "CV" mạnh nhất của bạn. Hãy viết code như thể senior đang review PR của bạn ngay lúc này.

### Intern/Fresher Level

1. **dbt Starter Project** — Staging + marts từ public dataset (Jaffle Shop extended)
2. **SQL Window Functions Lab** — 20 challenges với real scenarios
3. **Git Workflow Practice** — Branching, PRs, conflict resolution

### Junior Level

1. **Full dbt Project** — Sources → staging → intermediate → marts → docs → tests → CI
2. **Incremental Models** — Handle late-arriving data, backfill strategy
3. **dbt + Airflow Integration** — Orchestrated runs, freshness checks

### Mid Level

1. **Semantic Layer** — MetricFlow / Cube.js metrics cho org
2. **Data Quality Framework** — Custom tests, SLA monitoring, alerting
3. **Multi-team dbt Project** — Domain ownership, cross-refs, packages

### Senior Level

1. **Analytics Platform Design** — Full architecture: ingestion → transform → serve
2. **Data Mesh Transformation** — Domain-oriented dbt mono-repo → multi-repo
3. **AI Context Layer** — dbt models designed for LLM consumption (context engineering)

---

## 6. Interview Prep

> Interview AE khác DA ở chỗ: người ta muốn thấy bạn "nghĩ như engineer." Không chỉ query đúng — mà cần giải thích tại sao chọn incremental thay vì full-refresh, tại sao tách model ra 3 layers thay vì gộp 1. Hãy sẵn sàng vẽ architecture trên whiteboard. Và luôn giải thích trade-offs — đó là dấu hiệu của người có kinh nghiệm thật.

### Technical Questions (by level)

**Fresher/Junior:**

- ref() vs source() trong dbt — khi nào dùng cái nào?
- Incremental model: giải thích is_incremental() macro
- Star schema: fact vs dimension table — design cho e-commerce orders
- dbt test: schema test vs data test — ví dụ?

**Mid:**

- Project có 500 models, chạy 3h — optimization strategy?
- Design data model cho SCD Type 2 với dbt snapshots
- Slim CI: giải thích và implement
- Handling late-arriving facts trong incremental model

**Senior:**

- Data mesh: khi nào split mono-repo dbt thành multi-repo?
- Semantic layer strategy: centralized metrics vs domain metrics
- AI & analytics engineering: context engineering là gì? Ảnh hưởng đến modeling?
- Build AE team from 0: hiring, onboarding, standards, culture

### System Design Questions

1. **Design transformation layer** cho banking app: transactions, customers, products
2. **Design data quality framework**: automated testing, monitoring, alerting, SLA
3. **Design CI/CD pipeline** cho dbt: dev → staging → prod, rollback strategy

---

## 7. Salary Benchmark (VN Market 2025-2026)

> Ít người có đủ cả SQL, modeling lẫn thói quen kỹ sư, nên AE có lợi thế khi thương lượng. Nhưng mức lương chỉ tới khi bạn có bằng chứng: một repo dbt chạy được, có test, có CI, và bạn giải thích được vì sao thiết kế như vậy. Cert giúp hồ sơ nổi hơn, không thay được project.

<p align="center">
  <img src="../assets/vi/salary-ae.svg" alt="Biểu đồ khoảng lương theo level" width="100%">
</p>

| Level | YoE | Salary Range (VND/tháng) | Note |
|---|---|---|---|
| Intern | 0 | 4-8 triệu | Learning dbt + SQL |
| Fresher | 0-1 | 10-18 triệu | dbt basics |
| Junior | 1-2 | 15-30 triệu | Independent models |
| Mid | 2-4 | 28-55 triệu | Architecture ownership |
| Senior | 4-7+ | 35-80 triệu | Platform strategy |
| Staff/Principal | 7+ | 65-130+ triệu | Org-wide influence |

> *Theo bảng của bộ roadmap này, AE cao hơn DA cùng level khoảng 25–45% từ Junior tới Senior. Mức Senior AE chưa có khảo sát lớn nào xác nhận.*

### Đối chiếu với thị trường (kiểm tra 01/2027)

| Nguồn | Nhóm so sánh | Mức công bố (triệu VND/tháng) |
|---|---|---|
| [INDA](https://indaacademy.vn/cau-chuyen-nganh-data/muc-luong-analytics-engineer/) (trung tâm đào tạo, số tham khảo) | Analytics Engineer: Junior / Mid / Senior–Lead | 15–25 / 25–40 / 40–70+ |
| [CareerLink 05/2026](https://www.careerlink.vn/cam-nang-viec-lam/tu-van-nghe-nghiep/nhu-cau-tuyen-dung-data-engineer) | Data Engineer: Junior / Mid / Senior / Lead | 15–25 / 25–45 / 40–70 / 60–120 |
| ITviec 2025–2026, dẫn qua [TechData](https://techdata.ai/muc-luong-data-engineer-2026-va-du-bao-2027-cloud-ai-va-data-platform-dang-day-gia-tri-nghe-ky-su-du-lieu-len-dau/) | Trung vị Data Engineer 3–4 năm | 56,9 |
| [Tin tuyển dụng 2026](../research/README.md#10-lương-công-bố) (mình tự thu thập) | Nhóm gộp DE + AE + BI Engineer: Junior / Mid / Senior, từ sàn trung vị tới trần phân vị 75 | 13–29 / 20–60 / 35–78 |

> **Cách đọc:** Phần dưới của mỗi khoảng khớp thị trường, phần trên thì lạc quan hơn: Mid trên 40–45 triệu và Senior trên 70 triệu chỉ nên kỳ vọng ở công ty công nghệ, công ty nước ngoài hoặc remote. Senior đã được hạ từ 45–90 xuống 35–80 triệu (01/2027) theo tin tuyển dụng nhóm Data Engineer và AE, có trần trung vị 60 triệu. Nhóm này chỉ có 1 tin Senior AE ghi lương, và chưa có khảo sát lớn nào ở VN tách riêng AE.

---

## 8. Career Progression Paths từ AE

> AE senior không phải đỉnh — mà là bệ phóng. Từ đây bạn có thể chọn đi sâu vào platform engineering, rẽ ngang sang data architecture, hoặc lead cả team. AE là role cho người thích xây dựng — và khi hệ thống đủ phức tạp, bạn sẽ tự nhiên trở thành architect.

```text
AE Senior ─┬─→ Staff/Principal AE
           ├─→ Data Platform Engineer
           ├─→ Head of Analytics Engineering
           ├─→ Data Architect
           └─→ Engineering Manager (Data)
```

---

## 9. AE trong 2027 và beyond

> Giờ đây, AE không chỉ viết SQL nữa — họ thiết kế hệ thống cho cả con người lẫn AI consume. Tương lai không đợi ai. AI đang thay đổi cách chúng ta code, test, và thậm chí design models. Nếu bạn bắt đầu bây giờ, bạn sẽ là người định hình role này — chứ không phải người chạy theo. "dbt changed the game once. Context engineering is changing it again."

Dựa trên [dbt Labs State of Analytics Engineering 2026](https://www.getdbt.com/resources/state-of-analytics-engineering-2026) và thay đổi công cụ trong năm qua:

### 3 responsibilities mới của AE

1. **System Designer** — Focus vào how the system of models works, domain boundaries, metric consistency
2. **Governance Owner** — Data contracts, quality SLAs, lineage
3. **AI Context Provider** — Cung cấp trusted context cho LLM/AI systems

### AI impact:

- 72% người được khảo sát (363 người) **ưu tiên** AI hỗ trợ viết code, nhưng chỉ 24% ưu tiên AI để quản lý pipeline. Tức là code sinh ra nhanh hơn, còn test và giám sát vẫn là việc của bạn
- AI handles boilerplate → AE focuses on design & governance
- Mới: **Context Engineering** — design models cho AI consumption

### Key trends:

- **dbt v2.0 (Fusion)** ra chính thức 14/09/2026, v1.x vẫn song hành. dbt Labs và Fivetran hoàn tất sáp nhập 01/06/2026
- **SQLMesh** về Linux Foundation (03/2026), là lựa chọn mã nguồn mở đáng biết ngoài dbt
- **Airflow 2** hết hỗ trợ từ 22/04/2026, học Airflow 3
- Semantic layer adoption tăng
- Data contracts between domains
- Shift from model production → system design
- Data quality = product quality

---

## 10. Day-in-the-Life Stories

> Lý thuyết là một chuyện — thực tế ngồi code dbt 8 tiếng trông ra sao? Dưới đây là 3 ngày điển hình ở 3 level. Bạn sẽ thấy rõ: level càng cao, code càng ít, design + communicate càng nhiều. Nhưng ở mọi level, cảm giác merge PR và thấy CI xanh — luôn thỏa mãn.

### Fresher AE — Startup

| Thời gian | Hoạt động | Tools |
|---|---|---|
| 9:00 | Pull latest code, check CI on main | Git, GitHub |
| 9:30 | Pick up ticket: "Add staging model cho Stripe payments" | Jira |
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

> **Cảm nhận:** "Daily = code → test → PR → deploy. Fast feedback loop. dbt community helps a lot."

### Mid AE — E-commerce / Banking

| Thời gian | Hoạt động | Tools |
|---|---|---|
| 8:30 | Check Airflow DAG results: all green ✅ | Airflow UI |
| 9:00 | Standup: update on customer mart refactoring | Teams |
| 9:30 | Design: break monolithic model → 3 intermediate + 1 mart | dbdiagram.io |
| 10:30 | Implement SCD2 with merge strategy | dbt, SQL |
| 11:30 | Write reusable macro: SCD2 pattern for team | Jinja |
| 13:00 | Meeting với DA: "What metrics do you need?" | Teams |
| 13:30 | Define MetricFlow metrics: GMV, AOV, order_count | YAML |
| 14:30 | Performance investigation: query timeout | EXPLAIN |
| 15:00 | Fix: add sort key, change dist style | dbt config |
| 15:30 | Update data quality tests: volume checks | dbt-expectations |
| 16:00 | Code review: junior's first incremental model | GitHub |
| 16:30 | Write ADR: modeling decisions for new domain | dbt docs |

> **Cảm nhận:** "Own 1-2 domains. Balance between deep technical work và cross-team collaboration."

### Senior AE — Platform scale

| Thời gian | Hoạt động | Tools |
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

> **Cảm nhận:** "Less model writing, more system design + governance + team building. AI-readiness is the new frontier."

---

## 11. Vietnam Job Market Analysis

> AE là role đang ở giai đoạn "early majority" tại VN. Nhiều company gọi bạn là "BI Engineer" hay "Data Engineer" nhưng thực ra bạn làm AE work. Hiểu điều này giúp bạn không bỏ lỡ cơ hội chỉ vì title khác. Đọc JD kỹ — nếu thấy "dbt + modeling + testing" đó là AE.

### AE Demand tại VN (2025-2026)

- AE là role **newest** trong data — JD xuất hiện ~2022 tại VN
- Ít ứng viên đủ kỹ năng → lương thường cao hơn DA cùng YoE, gần với DE
- Khảo sát đăng ngày 24/12/2026: **57,9%** công ty IT định giảm tuyển người 0–2 năm kinh nghiệm, 17,6% giữ nguyên số lượng nhưng bắt buộc biết dùng AI, chỉ 5,4% tuyển thêm ([VietnamNet](https://vietnamnet.vn/en/ai-pushes-nearly-60-of-vietnam-s-it-firms-to-cut-entry-level-hiring-2588045.html)). Đây là số của ngành IT nói chung, không riêng data. Vì vậy, vào AE từ DA/BI/DE thường dễ hơn vào thẳng từ fresher
- Nhiều companies gọi role khác (BI Engineer, Data Engineer) nhưng làm AE work

### Số liệu từ tin tuyển dụng 2026

<p align="center">
  <img src="../research/images/vi/05-roadmap-skills.svg" alt="Top kỹ năng trong tin tuyển DA, BI, BI Engineer và AE" width="100%">
</p>

- **88 tin mang title "Analytics Engineer"**, khoảng 1,2% tổng số. TP.HCM chiếm 64%. Title còn hiếm, nên hãy tìm cả "Data Engineer" có nhắc dbt.
- **Kỹ năng hay gặp nhất:** SQL 91%, Python 74%, data modeling 69%, Power BI 53%, dbt 52%, Git 31%. Gần một nửa số tin không nhắc dbt, vì vậy SQL và modeling vẫn là nền.
- **Cửa vào:** chỉ 5% tin nhận Fresher hoặc Junior, và không có tin Intern nào. Đi từ DA, BI hoặc DE sang là đường thực tế hơn.

> Số này do mình tự thu thập và trích tự động, 93% từ LinkedIn, nên chỉ xem là tham khảo. Cách làm, biểu đồ và giới hạn nằm ở [báo cáo thị trường](../research/README.md).

### Top Companies tuyển AE/dbt

| Company | Role title | Stack |
|---|---|---|
| Infinite Lambda (VN) | Analytics Engineer | dbt + BQ/Snowflake |
| Holistics | Analytics Engineer | dbt + Holistics platform |
| Grab | Analytics Engineer | dbt + BigQuery |
| MoMo | Data Engineer (AE work) | dbt + cloud DW |
| Techcombank | BI/Analytics Engineer | dbt + Redshift + Airflow |
| Shopee | Data Analyst (modeling) | dbt-like + BigQuery |
| Remote global | AE (full-remote VN) | dbt + Snowflake + Fivetran |

> Cột Stack là tổng hợp tham khảo, mỗi team một khác và có thể đã đổi. Luôn kiểm tra JD mới nhất.

### JD mẫu — Analytics Engineer (Remote, global)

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
= 50-100 triệu VND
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

> Học dbt không phải đọc docs — mà là viết code mỗi ngày. 30 phút/ngày commit vào GitHub còn giá trị hơn đọc 3h sách vào cuối tuần. Consistency beats intensity. Và mỗi commit = mỗi bước tiến, dù nhỏ.

### Template A: Part-time (2h/ngày) — DA transitioning to AE

**Bản rút gọn 20 tuần (bản 24 tuần chi tiết hơn: [ROADMAP-SWITCH-DA-TO-AE.md](./ROADMAP-SWITCH-DA-TO-AE.md))**

| Tuần | Focus (2h/ngày weekday + 3h weekend) | Milestone |
|---|---|---|
| 1-3 | Git + CLI fundamentals | Comfortable with terminal |
| 4-6 | dbt Fundamentals course | dbt Learn certificate |
| 7-9 | Build first dbt project (10 models) | GitHub repo |
| 10-12 | Testing + documentation | 100% test coverage |
| 13-15 | Incremental models + macros | Production patterns |
| 16-18 | CI/CD setup | Automated pipeline |
| 19-20 | Portfolio polish + cert prep | Ready to apply |

### Template B: Full-time intensive (10 tuần)

| Tuần | Focus | Daily schedule (8h) | Output |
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
