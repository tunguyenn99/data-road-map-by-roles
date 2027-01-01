# 🔄 Switch from Data Analyst → Analytics Engineer — Transition Roadmap

<p align="center">
  <img src="../assets/en/role-switch.svg" alt="A six-step staircase from DA to AE" width="100%">
</p>

<p align="center">
  <a href="../techstack/fundamentals/SQL.md"><img src="../assets/logos/postgresql.svg" alt="SQL" height="44"></a>&nbsp;
  <a href="../techstack/fundamentals/GIT.md"><img src="../assets/logos/git.svg" alt="Git" height="44"></a>&nbsp;
  <a href="../techstack/transformation/DBT.md"><img src="../assets/logos/dbt.svg" alt="dbt" height="44"></a>&nbsp;
  <a href="../techstack/orchestration/AIRFLOW.md"><img src="../assets/logos/airflow.svg" alt="Apache Airflow" height="44"></a>
</p>

> *Maybe you're sitting there, writing SQL queries better than anyone else on the team, yet feeling like something's missing. Every person queries a metric differently. SQL files are scattered everywhere. Nobody reviews code. You ask yourself: isn't there a better way? If you're a DA and you feel like "I keep querying the same logic over and over — why hasn't anyone built this for me already?" — congratulations, you're thinking like an Analytics Engineer. Good news: about half of what you need for AE, you already have from being a DA. Transitioning from DA to AE isn't jumping into a different world — it's going deeper into the world you're already in. You already have SQL, you already understand the business, you already know what end-users need. Now you just need to add engineering discipline to turn those ad-hoc queries into a reliable system.*

<!-- -->

> 💬 **Personal view:** Everything here is based on my own experience and perspective, and doesn't represent every point of view. If it doesn't match yours, please just let it slide, haha 😄

## 1. Transition Overview

### Why is DA → AE a natural path?

Analytics Engineer is the natural evolution of DA because:

- DA already has strong SQL → AE needs deeper SQL
- DA understands business context → AE translates business logic into code
- DA knows what end-users need → AE builds models that serve those exact needs
- DA feels the data quality pain → AE solves data quality systematically

### What changes?

| Dimension | Data Analyst | Analytics Engineer |
|---|---|---|
| **Mindset** | "I use data" | "I build data systems" |
| **Output** | Insight, report, dashboard | Code, models, pipelines |
| **Tooling** | BI tool + SQL + Python | dbt + SQL + Git + CI/CD |
| **Code practices** | Script/notebook (ad-hoc) | Version control, testing, docs |
| **Stakeholders** | Business users | DA + BI + DE teams |
| **Quality ownership** | Spot-check | Systematic testing & monitoring |
| **Lifecycle** | Query → Analyze → Present | Model → Test → Deploy → Monitor |

### Skill Gap Analysis: DA → AE

```text
✅ Already have (from DA):            🔲 Need to learn:
├── SQL (SELECT, JOIN, Window)        ├── dbt (core identity)
├── Business logic understanding      ├── Git workflow (branching, PR)
├── Data interpretation               ├── CI/CD (automation)
├── Stakeholder communication         ├── Data modeling (Kimball formal)
├── Problem framing                   ├── Testing practices
├── Python basics                     ├── Infrastructure basics
└── BI tool familiarity               └── Software engineering mindset
```

---

## 2. Transition Timeline: 6-12 months

> 6-12 months sounds like a lot, but in reality you'll "level up" noticeably every single month. In month 1 you're afraid of Git; in month 3 you're comfortable creating PRs; in month 6 you're deploying models to production. Every small milestone is a win — celebrate it. And remember: you're not starting from zero — you're starting from the DA foundation you already have. 6 months from now, you could be the one deploying your team's first dbt model.

<p align="center">
  <img src="../assets/en/journey-switch.svg" alt="A 12-month route with 6 stops" width="100%">
</p>

### Month 1-2: Git + Software Engineering Fundamentals

**Goal:** Move from "writing scripts" to "writing maintainable code"

| Week | Topic | Practice |
|---|---|---|
| 1 | Git basics: init, commit, push, pull | Version control daily SQL work |
| 2 | Branching: feature branches, merge, conflicts | Practice on personal project |
| 3 | PR workflow: review, feedback, iterate | Open PRs on team repo |
| 4 | Code quality: linting (sqlfluff), formatting | Add linter to workflow |
| 5-6 | Software eng principles: DRY, modularity, naming | Refactor old SQL scripts |
| 7-8 | Terminal/CLI basics, environment setup | Comfortable with command line |

**Resources:**

- [Learn Git Branching (free, visual)](https://learngitbranching.js.org/)
- [Oh Shit, Git!?!](https://ohshitgit.com/)
- [sqlfluff docs](https://docs.sqlfluff.com/)

### Month 3-4: dbt Core

**Goal:** Build a dbt project from scratch, understand the fundamental concepts

| Week | Topic | Practice |
|---|---|---|
| 1-2 | dbt Fundamentals course | Complete dbt Learn certificate |
| 3-4 | Project structure: models, sources, refs | Migrate 5 DA queries into dbt models |
| 5-6 | Materializations: view, table, incremental | Convert existing queries |
| 7-8 | Testing: schema tests, custom tests | Add tests to every model |

**Key shift:** Instead of writing a query that runs once → write a model that deploys many times

**Resources:**

- [dbt Fundamentals (free course)](https://learn.getdbt.com/courses/dbt-fundamentals)
- [dbt Best Practices](https://docs.getdbt.com/best-practices)
- [Jaffle Shop tutorial](https://github.com/dbt-labs/jaffle-shop)

### Month 5-6: Formal Data Modeling

**Goal:** Understand & apply professional modeling patterns

| Week | Topic | Practice |
|---|---|---|
| 1-2 | Kimball dimensional modeling: facts, dimensions | Design a model for your current work |
| 3-4 | SCD (Slowly Changing Dimensions): Type 1, 2 | Implement SCD with dbt snapshots |
| 5-6 | Naming conventions, layer architecture (staging/marts) | Refactor dbt project |
| 7-8 | Performance: incremental strategies, late-arriving data | Optimize existing models |

**Key shift:** Instead of "query for the right result" → "design a model that is reusable, performant, trustworthy"

**Resources:**

- Kimball's Data Warehouse Toolkit (chapters 1-4)
- [dbt Modeling Guide](https://docs.getdbt.com/best-practices/how-we-structure/1-guide-overview)
- [Analytics Engineering with SQL and dbt (book)](https://www.oreilly.com/library/view/analytics-engineering-with/9781098142377/)

### Month 7-8: Testing & Documentation

**Goal:** Guarantee data quality systematically

| Week | Topic | Practice |
|---|---|---|
| 1-2 | dbt tests deep-dive: built-in, custom, packages | 100% test coverage for the project |
| 3-4 | dbt-expectations, dbt-utils packages | Advanced test patterns |
| 5-6 | Documentation: descriptions, docs blocks | Full model documentation |
| 7-8 | Data quality monitoring: freshness, volume, schema | Alerting setup |

**Key shift:** DA finds data issues after the fact → AE prevents data issues before they reach consumers

**Resources:**

- [dbt-expectations package](https://github.com/metaplane/dbt-expectations)
- [dbt testing best practices](https://docs.getdbt.com/docs/build/tests)

### Month 9-10: CI/CD & Automation

**Goal:** Deploy code confidently, automate repetitive work

| Week | Topic | Practice |
|---|---|---|
| 1-2 | CI basics: GitHub Actions / GitLab CI | Simple CI pipeline for dbt |
| 3-4 | dbt CI: slim CI, deferred runs, PR validation | CI running on every PR |
| 5-6 | Pre-commit hooks: sqlfluff, yaml lint | Automated code quality |
| 7-8 | Deployment: dev → staging → production | Production deployment workflow |

**Key shift:** DA manually runs queries → AE has automated, reliable deployment

**Resources:**

- [GitHub Actions docs](https://docs.github.com/en/actions)
- [dbt Cloud CI docs](https://docs.getdbt.com/docs/deploy/continuous-integration)
- [Pre-commit for dbt](https://github.com/dbt-checkpoint/dbt-checkpoint)

### Month 11-12: Production & Orchestration

**Goal:** Own the production analytics pipeline

| Week | Topic | Practice |
|---|---|---|
| 1-2 | Airflow basics: DAGs, operators, scheduling | dbt DAG in Airflow |
| 3-4 | Monitoring: dbt run alerts, freshness, SLA | Production monitoring |
| 5-6 | Incident response: debug failed runs, backfill | Runbook creation |
| 7-8 | Semantic layer intro: metrics, definitions | MetricFlow exploration |

**Resources:**

- [Astronomer Academy (free)](https://academy.astronomer.io/)
- [Cosmos: dbt + Airflow](https://github.com/astronomer/astronomer-cosmos)

---

## 3. Mindset Shifts (important!)

> This is the most important part of the entire roadmap. Tools take a few months to learn and you're done — but a mindset shift takes time and intentional practice. A DA thinks "the query runs correctly, that's it"; an AE thinks "the model runs correctly all the time, for every input, is tested, is documented." The difference lies in the word "systematic." Once you shift the mindset — the tools are just details.

### From Ad-hoc → Systematic

| DA mindset | AE mindset |
|---|---|
| "The query returns the right result" | "The model runs correctly all the time, for every input" |
| ".sql file in a local folder" | "Code in Git, reviewed, tested, deployed" |
| "I know the data is right" | "Tests prove the data is right" |
| "Quick fix on prod" | "Fix on dev → test → deploy" |
| "Comments explain the logic" | "Code is self-explanatory + docs auto-generated" |

### From Consumer → Producer

| DA mindset | AE mindset |
|---|---|
| "What data does the dashboard need?" | "How many use cases can this model serve?" |
| "A fast query for me" | "A model that performs well for 100 users" |
| "The data source has a problem, escalate it" | "The data source has a problem, I handle it in code" |
| "Analysis done, move to the next task" | "Model deployed, I monitor it ongoing" |

### From Individual → System Thinker

| DA mindset | AE mindset |
|---|---|
| "A separate query for each request" | "A reusable model for many consumers" |
| "Logic in the dashboard" | "Logic in the transformation layer (single source of truth)" |
| "Performance is OK for me" | "Performance is OK for production scale" |
| "I understand this data" | "Documentation + lineage so the team understands" |

---

## 4. Practical Transition Strategy

> There are 3 paths, each suited to a different situation. "Gradualist" is for those who are full-time DA but want to transition slowly. "Deep Dive" is for those ready to go all-in for 3-4 months. "Internal Transfer" is the shortest path if your company already has an AE team. Choose the one that fits your situation — don't copy someone else's.

### Strategy A: "Gradualist" (recommended if you're a full-time DA)

**Timeline:** 6-9 months part-time, then switch roles

1. **Month 1-3:** Self-learn dbt + Git in your spare time. Migrate 3-5 existing queries into dbt models
2. **Month 4-6:** Propose a "pilot" dbt project for a small use case within the team. Write tests, docs
3. **Month 7-9:** Scale the dbt project. Prove the value: "I reduced data issues by X%"
4. **Month 10+:** Formal role change or team switch

### Strategy B: "Deep Dive" (if you have full-time availability)

**Timeline:** 3-4 months intensive

1. **Month 1:** dbt Fundamentals + Advanced courses. Build a portfolio project
2. **Month 2:** Contribute to an open-source dbt package or build a custom package
3. **Month 3:** Full project: sources → staging → marts → tests → CI/CD → docs
4. **Month 4:** Interview prep + apply

### Strategy C: "Internal Transfer" (best if the company has an AE team)

1. Talk to the AE team lead, express interest
2. Ask to be assigned 1-2 dbt PRs/tasks
3. Shadow the AE team for 1-2 sprints
4. Formal transition request with evidence of capability

---

## 5. Portfolio to prove the transition

> When switching careers, words aren't enough — you need proof. A GitHub repo with 15+ dbt models, green tests, a running CI pipeline, and beautifully generated docs — that is the strongest "word." It doesn't need to be complex, it needs to be polished. A hiring manager reads the README for 30 seconds and knows whether you have the "engineer mindset" or not.

### Must-have portfolio items:

1. **dbt Project on GitHub** (public)

- At least 15-20 models (staging + marts)
- Tests coverage > 80%
- Full documentation (auto-generated + custom)
- CI pipeline (GitHub Actions)
- README explaining architecture decisions

1. **Blog post / Write-up**

2. **dbt Certification**

- [dbt Analytics Engineering Certification](https://www.getdbt.com/certifications/analytics-engineer-certification-exam) — based on dbt 1.11, USD 200
- A good signal when your CV has no AE title yet, but the repo in item 1 matters more

---

## 6. Interview Prep for DA switching to AE

> Interviews for career switchers usually start with "Why do you want to switch?" — and this is the question you must answer most smoothly. Not "I'm bored of DA" but "I want to build systems, I want to solve problems at scale." The technical part focuses on dbt + data modeling — two things you must be confident enough to live-code.

### Common questions:

**About the transition:**

- "Why do you want to switch from DA to AE?" → Focus on systematic thinking, scalability
- "How does DA experience help in an AE role?" → Business context, user empathy, data intuition
- "What are you missing compared to a traditional AE?" → Acknowledge, show a learning plan

**Technical:**

- Design a dbt project structure for a specific use case
- Write an incremental model with late-arriving data handling
- Debug a failed dbt run (common errors)
- Explain ref() vs source() vs this()
- SCD Type 2 implementation

**Behavioral:**

- "When there's a data quality issue, how do you handle it?" → Show a systematic approach
- "When the DA team requests a new model, what's the process?" → Requirements → design → implement → test → deploy

### Red flags to avoid:

- ❌ "I want to switch because I'm bored of DA" → ✅ "I want to build systems, not just consume"
- ❌ "dbt is easy, it's just SQL" → ✅ "dbt discipline changes how I think about data"
- ❌ Not mentioning testing/quality → ✅ Testing first mindset

---

## 7. Common Challenges & Solutions

> Everyone who switches careers hits obstacles — you're no exception. "I don't have production access," "My company doesn't use dbt," "Git scares me" — they all have solutions. What matters is not letting an obstacle turn into an excuse. Below are common blockers and ways around them.

| Challenge | Solution |
|---|---|
| "I don't have access to production" | Use dbt platform (formerly dbt Cloud, free tier) + public datasets |
| "My company doesn't use dbt" | Build a personal project, propose a pilot |
| "I don't have an AE mentor" | dbt Community Slack, Locally Optimistic |
| "Git/CLI scares me" | Start small: commit daily, GUI first (GitHub Desktop) |
| "Too many things to learn" | Focus on dbt first, everything else supports it |
| "Interviewer thinks I'm too junior" | Portfolio + certification = proof |
| "Salary cut when switching roles?" | Unlikely — AE pays more. Even a lateral move = growth potential |

---

## 8. Checklist: Am I Ready?

> This is the "fitness test" before you apply. You don't need to tick 100% — but if you can tick 7-8 items in the "minimum viable" list, you're ready. Don't wait for perfect. Apply early, fail fast, learn faster. Every interview is practice — even the ones you don't pass.

### Minimum viable AE (ready to apply):

- [ ] Comfortable with Git CLI (branch, commit, push, PR, merge)
- [ ] Completed dbt Fundamentals + Advanced course
- [ ] Built 1 dbt project (15+ models, tested, documented)
- [ ] Understand Kimball dimensional modeling
- [ ] Can write incremental models
- [ ] Have a CI/CD pipeline running
- [ ] Understand data quality testing patterns
- [ ] Can read & write dbt macros (basic Jinja)
- [ ] Portfolio on GitHub
- [ ] dbt Analytics Engineering Certification (strongly recommended)

### Stretch (competitive advantage):

- [ ] Contributed to an open-source dbt package
- [ ] Built a semantic layer (MetricFlow)
- [ ] Airflow orchestration experience
- [ ] Cloud DW optimization (Redshift/Snowflake)
- [ ] Written technical blog posts
- [ ] Led an internal dbt adoption initiative

---

## 9. Salary Comparison: DA vs AE (VN 2025-2026)

> Spoiler: AE pays more than DA at every level. By the estimates in this roadmap set, the gap is about 25–45% from Junior to Senior, because candidates are fewer and the technical bar is higher. Even if you make a lateral move (same salary), you open up a technical path for the next 1-2 years.

<p align="center">
  <img src="../assets/en/salary-switch.svg" alt="DA and AE salary ranges compared" width="100%">
</p>

| Level | DA Salary | AE Salary | Premium |
|---|---|---|---|
| Junior | 12-22 million | 15-30 million | +25-36% |
| Mid | 20-40 million | 28-55 million | +38-40% |
| Senior | 28-55 million | 35-80 million | +25-45%, uncertain |

> *AE premium due to: lower supply, higher technical bar, direct infrastructure impact.*

<!-- -->

> Market cross-check (Jan 2027): both Senior DA and Senior AE were lowered to fit public sources and the [2026 job ads](../research/README.en.md). The upper part of the Mid/Senior AE ranges still runs above general-market sources, and only 1 Senior AE ad states pay, so don't treat the Senior gap as certain when you switch. See the source tables in [ROADMAP-DA section 7](./ROADMAP-DA.md) and [ROADMAP-AE section 7](./ROADMAP-AE.md) before negotiating.

---

## 10. Day-in-the-Life: Before vs After the transition

> Nothing illustrates the transition better than a "before vs after" comparison. The same person, the same passion for data — but a completely different way of working. From "copy logic from an old report" to "single source of truth, tested, deployed, monitored." That's the power of engineering discipline. And the feeling when CI turns green, a model deploys to production, and DAs use the data you modeled — it's hard to describe.

<p align="center">
  <img src="../assets/en/before-after.svg" alt="Before and after moving from DA to AE" width="100%">
</p>

### Before (DA) — Typical day

| Time | Activity | Tools |
|---|---|---|
| 8:30 | Check dashboard, note abnormal figures | Power BI |
| 9:00 | Open DBeaver, write ad-hoc query | SQL |
| 10:00 | PM asks: "Why did revenue drop yesterday?" | Slack |
| 10:30 | Deep-dive query, find root cause | SQL, Excel |
| 11:30 | Write summary + chart, send to PM | PowerPoint |
| 13:00 | Build new report per request | Power BI |
| 15:00 | Copy logic from old report, modify | Local SQL file |
| 16:30 | Send output, done | Email |

**Pain points:**

- ❌ Query logic scattered across files, no version control
- ❌ The same metric, but 3 people query it differently → inconsistent
- ❌ Data quality issues discovered late (from business users)
- ❌ "Rerun this query every morning" → manual, error-prone

### After (AE) — Typical day

| Time | Activity | Tools |
|---|---|---|
| 8:30 | Check dbt run results + data quality alerts | Airflow, Slack |
| 9:00 | Standup: "PR for customer mart ready for review" | Teams |
| 9:30 | Code: refactor revenue logic → single source of truth | VS Code, dbt |
| 10:30 | Write test: `assert revenue > 0`, freshness < 2h | YAML |
| 11:00 | PR review from a teammate | GitHub |
| 13:00 | Meeting with DA: "What metrics do you need? I'll model them" | Teams |
| 14:00 | Design intermediate model, write docs | dbt, dbdiagram.io |
| 15:30 | CI finishes, merge to main, auto-deploy to staging | GitHub Actions |
| 16:00 | Monitor: check model performance on staging | Redshift |
| 16:30 | Update docs, close Jira ticket | dbt docs, Jira |

**Gains:**

- ✅ Single source of truth → everyone uses the same metric
- ✅ Tests run every day → issues caught early
- ✅ Version control → know who changed what, when
- ✅ Documentation auto-generates → the team self-serves
- ✅ CI/CD → deploy confidently, roll back easily

---

## 11. Vietnam Job Market: DA → AE transition

> In early 2027 the market favors experienced people over newcomers, and that works for you: a DA who knows the banking/fintech domain and adds dbt plus engineering habits is more convincing than a fresher with only a cert. The lowest-risk route is usually to do AE work inside your current company first, then change the title.

### Skill Gap in the 2026 Job Ads

| Skill | DA ads | AE ads | Gap |
|---|---|---|---|
| dbt | 8% | 52% | +44 pts |
| Data modeling | 31% | 69% | +38 pts |
| ETL/ELT | 17% | 46% | +29 pts |
| Git | 4% | 31% | +27 pts |
| Python | 58% | 74% | +16 pts |
| SQL | 76% | 91% | +15 pts |

> This gives you an order of priority: dbt and modeling first, then ETL and Git. Based on 1,149 DA ads and 88 AE ads; the method is in the [market report](../research/README.en.md).

### VN companies with AE-like work (for reference, check the latest JDs)

| Company | Context | Transition-friendly? |
|---|---|---|
| MoMo | Data team growing, dbt adoption | ✅ If you know dbt |
| Infinite Lambda VN | Hire remote AE, train internally | ✅ Good entry point |
| Holistics | Analytics product company | ✅ dbt + analytics focus |
| Grab VN | Large data team, structured | ⚠️ Competitive |
| Techcombank | Modern data stack initiative | ✅ Banking context helps |
| VIB | Data platform modernization | ✅ Internal move possible |

### Salary shift when transitioning

| Scenario | Before (DA) | After (AE) | Timeline |
|---|---|---|---|
| Junior DA → Junior AE | 15-20M | 18-28M | +20-40%, 6-12 months |
| Mid DA → Junior AE (new role) | 25-35M | 22-30M | Slight dip initially |
| Mid DA → Mid AE (proven) | 25-35M | 35-50M | about +40%, 12+ months |
| Senior DA → Mid AE | 40-55M | 40-55M | Lateral, growth potential |

> **Note:** Two of the four scenarios above bring no immediate raise: a Mid DA taking a Junior AE title may see a slight dip, and Senior DA to Mid AE is usually lateral. These figures are estimates. To avoid a dip, have a working dbt project before you change jobs.

### JD keywords to look for (DA → AE transition-friendly):

- "SQL + dbt" (explicit AE)
- "Data modeling + testing" (AE work, any title)
- "Analytics Engineer" (obvious)
- "BI Engineer" (often = AE work at VN banks)
- "Data Analyst - transformation" (AE in disguise)

---

## 12. Learning Schedule for the Transition

> 6 months, about 18h/week: 2h each evening, 3h on the weekend, plus a spare hour a day while commuting and at lunch. You still work your normal DA job, you still have a life. The key is consistency: every evening open the laptop for 2h, every morning commute read one blog post. 6 months later you won't recognize how far you've come.

### Template: Part-time while working as a DA (2h/day)

**24 weeks (6 months) from DA → interview-ready AE**

| Phase | Week | Weekday (2h/day) | Weekend (3h) | Milestone |
|---|---|---|---|---|
| Git + CLI | 1-3 | Git exercises, CLI practice | Setup repo, first PR | ✅ Comfortable with Git |
| dbt Basics | 4-7 | dbt Fundamentals course | Jaffle Shop project | ✅ dbt Learn cert |
| First Project | 8-11 | Migrate DA queries → dbt models | Build staging + marts | ✅ 10 models on GitHub |
| Testing + Docs | 12-14 | Tests + documentation | Full test coverage | ✅ Quality framework |
| Incremental | 15-17 | Incremental patterns | Convert to incremental | ✅ Production patterns |
| CI/CD | 18-20 | GitHub Actions + sqlfluff | Automated pipeline | ✅ Full CI/CD |
| Portfolio | 21-22 | Polish, README, diagrams | Record demo | ✅ Presentable project |
| Interview | 23-24 | Cert prep + mock interviews | Exam day | ✅ dbt Certified + ready |

### Daily routine suggestion (while full-time DA):

| Time | Activity |
|---|---|
| 7:00-7:30 | Morning: read 1 dbt blog post (commute) |
| Lunch 12:00-12:30 | Solve 1 SQL challenge (StrataScratch) |
| 20:00-22:00 | Evening: deep learning + practice |
| Weekend 9:00-12:00 | Project work (3h focused) |

**Total: ~18h/week** — Enough to transition in 6 months

---

> *You've read this far — which means you're serious. That's already the most important first step. 6 months from now, you could be the one deploying your team's first dbt model, the one DAs turn to when they need data, the one your manager trusts with ownership. The journey from DA to AE isn't leaping across a chasm — it's climbing a staircase. Every small step counts. Start today.*
