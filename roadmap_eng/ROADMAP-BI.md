# 📈 Business Intelligence (BI Analyst/Developer) — Career Roadmap

<p align="center">
  <img src="../assets/en/role-bi.svg" alt="BI Developer: building the bridge from data to decisions" width="100%">
</p>

<p align="center">
  <a href="../techstack/bi-tools/POWERBI.md"><img src="../assets/logos/powerbi.svg" alt="Power BI" height="44"></a>&nbsp;
  <a href="../techstack/bi-tools/TABLEAU.md"><img src="../assets/logos/tableau.svg" alt="Tableau" height="44"></a>&nbsp;
  <a href="../techstack/fundamentals/SQL.md"><img src="../assets/logos/postgresql.svg" alt="SQL" height="44"></a>&nbsp;
  <a href="../techstack/bi-tools/METABASE.md"><img src="../assets/logos/metabase.svg" alt="Metabase" height="44"></a>&nbsp;
  <a href="../techstack/fundamentals/GIT.md"><img src="../assets/logos/git.svg" alt="Git" height="44"></a>
</p>

> *Have you ever looked at a beautiful, smoothly interactive dashboard and wondered who built it? Behind every dashboard the CEO opens each morning, behind every real-time number the operations team constantly monitors — there's a BI Developer who spent weeks designing the data model, tuning performance, and choosing just the right colors. A good dashboard can change the way 500 people in an organization make decisions every morning. BI isn't "the person who drags and drops charts" — it's the architect of the information system, the one who turns data chaos into visual clarity for the whole organization. If a DA finds insights, then BI builds the entire road so everyone can find insights themselves. BI is the bridge between data and decisions — and you're the one who builds that bridge.*

<!-- -->

> 💬 **Personal view:** Everything here is based on my own experience and perspective, and doesn't represent every point of view. If it doesn't match yours, please just let it slide, haha 😄

## 1. Role Overview

**BI Analyst/Developer** designs and builds reporting systems, dashboards, and data visualizations that help an organization track business performance. BI goes deeper than DA when it comes to building large-scale reporting systems and data modeling for visualization.

### Key Responsibilities

- Design & develop interactive dashboards and reports
- Build data models (star/snowflake schema) for reporting
- Create KPI tracking systems for management
- Optimize performance for large-scale dashboards
- Maintain data catalog and documentation
- Train business users to pull their own reports
- Collaborate with DE to define data requirements

### BI Analyst vs DA

| Criteria | Data Analyst | BI Analyst/Developer |
|---|---|---|
| Focus | Ad-hoc analysis, deep-dive | Scalable reporting systems |
| Output | Insight reports, recommendations | Dashboards, data products |
| Users | Specific stakeholders | The whole organization |
| Core tools | SQL + Python + Stats | BI Platform + Data Modeling |
| Frequency | On-demand analysis | Recurring, automated |

---

## 2. Skill Matrix by Level

> BI has an interesting paradox: the tools are easy to learn (basic Power BI takes just 2 weeks), but becoming great requires deep understanding of data modeling, performance, and UX. A fresher drags charts around; a senior designs a system for 500 concurrent users where the dashboard still loads in 3 seconds. That gap isn't about the tool — it's about mindset.

### Technical Skills

| Skill | Intern | Fresher | Junior | Mid | Senior |
|---|:---:|:---:|:---:|:---:|:---:|
| BI Platform (Power BI/Tableau/Looker) | Explore reports | Basic dashboard | Multi-page, filters, basic RLS | Composite model, dynamic RLS | Governance, deployment |
| SQL | SELECT, JOIN | Aggregation, subquery | Window fn, CTEs | Optimization, profiling | Architecture awareness |
| Data Modeling | - | Star schema concept | Dim/fact tables, SCD | Bridge, many-to-many, multi-fact | Enterprise model design |
| DAX / Calculated Fields | - | Basic measures | Time intelligence | Advanced patterns | Optimization |
| ETL/Data Pipeline | - | Understand flow | Power Query / Dataflows | Design pipelines | Orchestration strategy |
| Semantic Layer | - | - | Understand measures | Design metrics layer | Enterprise semantic layer |
| Performance Tuning | - | - | Query folding | Incremental refresh | At-scale optimization |
| Version Control | - | - | Basic Git | Branching, CI/CD | DevOps for BI |
| Cloud (AWS/Azure/GCP) | - | - | Basic concepts | Specific services | Multi-cloud |
| AI in BI (Copilot…) | - | Ask Copilot, double-check numbers | Write DAX with AI, verify it | Prepare semantic models for AI | Copilot policy, cost, access |

### Soft Skills

| Skill | Intern | Fresher | Junior | Mid | Senior |
|---|:---:|:---:|:---:|:---:|:---:|
| Requirements Gathering | - | Listen & note | Ask clarifying Qs | Lead discovery sessions | Define strategy |
| UX/Design Thinking | - | Basic layout | User-centered design | Usability testing | Design system |
| Documentation | Note-taking | Basic guides | User guides | Standards & SOPs | Governance docs |
| Training | - | - | 1:1 support | Workshop delivery | Training program design |
| Stakeholder Mgmt | - | Respond | Proactive communication | Manage priorities | Influence roadmap |

---

## 3. Detailed Learning Path

> Learning BI is like learning to cook: you start with fried eggs (a basic dashboard), then move up to pho (a multi-source model), and finally to fine dining (an enterprise platform). Each phase needs time to sink in — don't rush to skip phase 1 just because "it looks easy." Only someone who can cook a great fried egg can go on to cook a great bowl of pho.

<p align="center">
  <img src="../assets/en/journey-bi.svg" alt="Four learning stages from Intern to Senior" width="100%">
</p>

### Phase 1: Foundation (Intern → Fresher) — 0-6 months

**Goal:** Build a basic dashboard, understand data flow

| Week | Topic | Output |
|---|---|---|
| 1-3 | SQL fundamentals: queries, joins, aggregation | 15+ practice queries |
| 4-6 | Power BI/Tableau basics: connect, transform, visualize | 2 basic dashboards |
| 7-9 | Data modeling intro: star schema, relationships | 1 model diagram |
| 10-12 | Chart selection & design principles | Dashboard redesign exercise |
| 13-16 | DAX/Calculated fields basics | Measures library |
| 17-20 | Power Query / ETL basics | Data prep workflow |
| 21-24 | Mini project: company metrics dashboard | Portfolio piece #1 |

### Phase 2: Core Competency (Fresher → Junior) — 6-12 months

**Goal:** Build end-to-end dashboards independently for a business use case

| Week | Topic | Output |
|---|---|---|
| 1-4 | Advanced data modeling: SCD, bridge tables | Complex model |
| 5-8 | DAX deep dive: time intelligence, filter context | Pattern library |
| 9-12 | Performance optimization: query folding, aggregations | Optimization checklist |
| 13-16 | Row-Level Security (RLS) & data governance | Security model |
| 17-20 | Storytelling with dashboards: layout, UX | Dashboard style guide |
| 21-24 | Project: multi-department reporting solution | Portfolio piece #2 |

### Phase 3: Advanced (Junior → Mid) — 12-24 months

**Goal:** Architect reporting solutions, manage the BI lifecycle

| Month | Topic | Output |
|---|---|---|
| 1-2 | Enterprise data modeling: conformed dimensions | Enterprise model |
| 3-4 | Semantic layer design (Looker LookML / dbt Semantic Layer) | Metrics layer |
| 5-6 | CI/CD for BI: Git, deployment pipelines | DevOps pipeline |
| 7-8 | Cloud warehousing: Redshift/BigQuery/Snowflake | Cloud architecture |
| 9-10 | Advanced viz: custom visuals, embedded analytics | Custom solutions |
| 11-12 | BI strategy & roadmap planning | Strategy document |

### Phase 4: Expert (Mid → Senior) — 24+ months

**Goal:** Define BI strategy, lead platform adoption

| Month | Topic | Output |
|---|---|---|
| 1-3 | BI platform governance: workspace, access, monitoring | Governance framework |
| 4-6 | Self-service BI strategy: training, templates, standards | Self-service program |
| 7-9 | AI-augmented BI: NLQ, automated insights, copilot | AI integration plan |
| 10-12 | Enterprise architecture: data mesh, federated BI | Architecture blueprint |
| Ongoing | Leadership, hiring BI talent, vendor evaluation | Team & platform growth |

---

## 4. Resources

> The BI world has SQLBI — the holy land for every Power BI developer. Marco Russo and Alberto Ferrari have written almost everything you need to know about DAX. On top of that, the Tableau Public community is where you watch others visualize data and ask yourself, "how do they make it look so good?" — that's the fastest way to learn. Learning BI isn't just reading docs — it's watching others build, then replicating it with your own hands.

### Courses (Verified ✓)

| Course | Platform | Level | Link |
|---|---|---|---|
| Microsoft Power BI Data Analyst (PL-300) | Microsoft Learn | Mid | [Link](https://learn.microsoft.com/en-us/credentials/certifications/data-analyst-associate/) |
| Tableau Desktop Foundations | Salesforce Trailhead | Beginner | [Link](https://trailhead.salesforce.com/credentials/tableaudesktopfoundations) |
| Google Business Intelligence Certificate | Coursera | Beginner-Mid | [Link](https://www.coursera.org/professional-certificates/google-business-intelligence) |
| DAX Patterns | SQLBI | Mid-Senior | [Link](https://www.daxpatterns.com/) |
| Power BI Guided Learning | Microsoft | Beginner | [Link](https://learn.microsoft.com/en-us/power-bi/guided-learning/) |
| Looker & LookML | Google Cloud Skills Boost | Mid | [Link](https://www.cloudskillsboost.google/paths/28) |
| Data Modeling for Power BI | SQLBI | Mid | [Link](https://www.sqlbi.com/training/) |

### Books

| Book | Author | Level |
|---|---|---|
| The Definitive Guide to DAX (2nd Ed) | Marco Russo & Alberto Ferrari | Mid-Senior |
| Star Schema: The Complete Reference | Christopher Adamson | Mid |
| Information Dashboard Design | Stephen Few | All |
| Storytelling with Data | Cole Nussbaumer Knaflic | All |
| The Data Warehouse Toolkit (3rd Ed) | Ralph Kimball | Mid-Senior |
| Fundamentals of Data Engineering | Joe Reis & Matt Housley | Mid |

### Certifications

| Cert | Organization | Value |
|---|---|---|
| Microsoft PL-300 (Power BI Data Analyst) | Microsoft | ⭐ Most common; the exam covers Copilot since Apr 2026 |
| Microsoft DP-600 (Fabric Analytics Engineer) | Microsoft | Next step after PL-300 |
| Tableau Desktop Foundations (formerly Desktop Specialist) | Salesforce | Visualization focus |
| Tableau Certified Data Analyst | Salesforce | Advanced |
| Google Business Intelligence Certificate | Google | Comprehensive |
| AWS Certified Data Engineer – Associate | AWS | Cloud data, only if your company runs on AWS |

> Two older certs are gone: AWS Data Analytics – Specialty (retired Apr 2024) and Looker LookML Developer (retired 2022).

### Communities & Practice

| Resource | Link |
|---|---|
| SQLBI (Power BI best practices) | [sqlbi.com](https://www.sqlbi.com/) |
| Power BI Community | [community.powerbi.com](https://community.powerbi.com/) |
| Tableau Public Gallery | [public.tableau.com](https://public.tableau.com/) |
| Workout Wednesday (Tableau) | [workout-wednesday.com](https://workout-wednesday.com/) |
| MakeoverMonday | [makeovermonday.co.uk](https://makeovermonday.co.uk/) |
| r/PowerBI | [reddit.com/r/PowerBI](https://www.reddit.com/r/PowerBI/) |

---

## 5. Suggested Portfolio Projects

> A BI portfolio is visual — let people "see" it before they read it. Publish your dashboard to Power BI Service or Tableau Public, along with a write-up explaining the data model behind it. A dashboard that looks good, runs fast and has RLS gives you plenty to talk about in the technical round. BI recruiters want to "watch" — not just "read."

### Intern/Fresher Level

1. **Sales Performance Dashboard** — Revenue, GP, top products (Power BI)
2. **HR Headcount Report** — Employee demographics, turnover (Tableau)
3. **Financial Snapshot** — P&L, balance sheet visualization (Excel → Power BI migration)

### Junior Level

1. **Multi-source Executive Dashboard** — Combining CRM + ERP + GA data
2. **Customer 360 Report** — Profile, transactions, segments, lifetime value
3. **Operational Monitoring** — Real-time metrics, alerts, SLA tracking

### Mid Level

1. **Self-service Analytics Platform** — Template dashboards, governed datasets, training
2. **Embedded Analytics** — Dashboard inside a product/app (Power BI Embedded / Tableau Embedded)
3. **Data Model Migration** — Legacy reports → modern semantic model

### Senior Level

1. **Enterprise BI Governance** — Standards, lifecycle, access control, audit
2. **AI-Powered Insights** — Natural language queries, anomaly detection
3. **BI Center of Excellence** — Framework, team, processes, tools selection

---

## 6. Interview Prep

> BI interviews usually have 2 parts: technical (DAX, data model) and case study (design a dashboard for scenario X). Tip: always ask back "Who is the end-user? How often do they look at the report? On mobile or desktop?" — that's the real BI mindset. The one who passes isn't the person who codes DAX the fastest — it's the person who understands the user best.

### Technical Questions (by level)

**Fresher/Junior:**

- Star schema vs snowflake schema — when to use which?
- Explain filter context in DAX
- When do you use Import mode vs DirectQuery?
- Designing a dashboard for a CFO who wants to track revenue — what do you ask?

**Mid:**

- Performance: a dashboard takes 30s to load, how do you troubleshoot?
- Design RLS for an org of 500 people, 5 departments, cross-department managers
- Composite model: when do you combine Import + DirectQuery?
- Incremental refresh strategy for a 100M-row table

**Senior:**

- BI platform migration: Tableau → Power BI, plan the migration for 200 users
- Self-service vs centralized BI — when do you apply which model?
- Data mesh impact on BI architecture
- AI/ML integration in the BI roadmap: realistic vs hype

### Case Study Format

1. **Understand** — Requirements, users, frequency, data sources
2. **Design** — Data model, visualizations, interactions
3. **Implement** — Tool selection, performance considerations
4. **Govern** — Security, refresh, monitoring
5. **Scale** — Self-service, adoption, training

---

## 7. Salary Benchmark (VN Market 2025-2026)

> Power BI is very common in Vietnamese banks and large enterprises. PL-300 helps at the CV screening stage, but it is not sufficient on its own. From Fresher to Mid, BI pay is on par with DA or slightly higher, and adding dbt/engineering skills lets you aim for the BI Engineer range.

<p align="center">
  <img src="../assets/en/salary-bi.svg" alt="Salary range by level" width="100%">
</p>

| Level | YoE | Salary Range (VND/month) | Note |
|---|---|---|---|
| Intern | 0 | 3-7 million | Part-time, practice tools |
| Fresher | 0-1 | 8-15 million | Basic dashboarding |
| Junior | 1-2 | 13-25 million | Independent delivery |
| Mid | 2-4 | 22-45 million | Complex solutions |
| Senior | 4-7+ | 30-65 million | Platform strategy |
| Lead/Manager | 7+ | 55-110+ million | Team + Architecture |

> *Power BI has the highest demand in VN (banking, enterprise). Tableau is popular at MNCs. Looker/Metabase are growing in startups.*

### Market cross-check (checked Jan 2027)

| Source | Comparison group | Published range (million VND/month) |
|---|---|---|
| [Talent Hunter](https://talenthunter.asia/blog/salary-insights/luong-data-analyst-va-data-scientist-tai-viet-nam) | Mid-level BI Analyst (Mid DA in the same source: 25–40) | 28–42 |
| ITviec 2025–2026, via [TechData](https://techdata.ai/muc-luong-data-analyst-2026-va-du-bao-2027-ai-dang-thay-doi-gia-tri-cua-nghe-phan-tich-du-lieu/) | Median of a combined DA, Data Scientist and BI group: 1–2 yrs / 5–8 yrs | 23.8 / 42.5 |
| [2026 job ads](../research/README.en.md#10-advertised-salaries) (my own collection) | Combined DA + BI: Junior / Mid / Senior, median floor to 75th-percentile ceiling | 12–30 / 17–43 / 30–65 |

> **How to read this:** Mid matches. Senior was lowered from 40–75 to 30–65 million (Jan 2027) based on job ads: the median ceiling for DA/BI is 40 million, and you should expect the part above 50 million only at high-paying companies. The Senior sample has just 19 offers. No source has enough data to separate BI for Fresher and Lead, so those rows remain estimates. When negotiating, also check the cross-check table in [ROADMAP-DA](./ROADMAP-DA.md).

---

## 8. Career Progression Paths from BI

> BI is a crossroads with many appealing turns. If you like deeper technical work → BI Engineer. If you like managing → Head of BI. If you like architecture → Solutions Architect. Don't think of BI as just "dragging dashboards" — that's the first step, not the destination.

```text
BI Senior ─┬─→ BI Manager → Head of BI/Analytics
           ├─→ BI Engineer (technical depth, see ROADMAP-BI-ENGINEER.md)
           ├─→ Data Engineer
           ├─→ Analytics Engineer
           └─→ Solutions Architect (BI/Data Platform)
```

---

## 9. Day-in-the-Life Stories

> "What does a BI Developer do all day?" — a question many people who haven't started often wonder about. Spoiler: it's not just dragging and dropping charts. The higher your level, the fewer new dashboards you build and the more time you spend governing, optimizing, and training others. But the feeling when a dashboard you built is used by 500 people every day — that's very worth it.

### Fresher BI — Retail

| Time | Activity | Tools |
|---|---|---|
| 9:00 | Check email, read requirements from the business | Outlook |
| 9:30 | Import data from Excel into Power BI | Power BI Desktop |
| 10:00 | Transform: rename columns, handle nulls | Power Query |
| 10:30 | Create relationships between tables | Power BI Model view |
| 11:00 | Build basic measures: Total Revenue, Count Orders | DAX |
| 11:30 | Ask a senior: "Slicer filter doesn't work cross-page?" | Teams |
| 13:00 | Design dashboard layout: cards, bar chart, table | Power BI |
| 14:30 | Senior review: "Colors aren't consistent, legend is redundant" | - |
| 15:00 | Fix UX issues, apply company color theme | Power BI |
| 16:00 | Publish to workspace, set refresh schedule | Power BI Service |
| 16:30 | Document: data sources, refresh time | Confluence |

> **Reflection:** "Mostly learning the tool, how to connect data, build simple visuals. The senior guides me a lot on UX."

### Mid BI — Banking

| Time | Activity | Tools |
|---|---|---|
| 8:30 | Check refresh failures, fix broken dataflow | Power BI Service |
| 9:00 | Requirements gathering meeting with the CFO team | Teams |
| 10:00 | Design data model: 5 fact tables, 8 dimensions | dbdiagram.io, Power BI |
| 11:00 | Implement RLS: each branch only sees its own data | DAX |
| 13:00 | Performance tuning: report load 25s → target 5s | DAX Studio, Perf Analyzer |
| 14:30 | Build composite model: Import + DirectQuery | Power BI |
| 15:30 | Deploy to UAT, share for feedback | Power BI Service |
| 16:00 | Create documentation: user guide + technical spec | Confluence |
| 16:30 | Review a junior's dashboard | Teams |

> **Reflection:** "Focus on architecture + performance. Balancing business needs and technical constraints."

### Senior BI — Enterprise (500+ users)

| Time | Activity | Tools |
|---|---|---|
| 8:00 | Monitor: workspace usage, refresh success rate | Power BI Admin Portal |
| 8:30 | Incident: finance dashboard broken after source change | Power BI, Slack |
| 9:30 | Strategy meeting: BI roadmap Q3, new data sources | Teams, Miro |
| 10:30 | Design self-service framework: templates, governed datasets | Power BI, Confluence |
| 11:30 | Vendor demo: evaluate embedded analytics solution | Teams |
| 13:00 | Workshop: train 20 business analysts on self-service | Power BI, Teams |
| 14:30 | Architecture: data mesh impact on BI workspace structure | Miro |
| 15:30 | 1:1 with a junior: career development, skill gaps | Teams |
| 16:30 | Write: "BI Governance Standards v2.0" | Confluence |

> **Reflection:** "Less building, more governing. Define how 500 users use the BI platform effectively and safely."

---

## 10. Vietnam Job Market Analysis

> Power BI is very common in VN banking. If you target banking/enterprise, learn Power BI first and consider PL-300. If you prefer startups/fintech, Looker or Metabase + dbt will be more relevant. Choose your tool based on your target market, not the trend.

### What the 2026 job ads say

<p align="center">
  <img src="../research/images/en/05-roadmap-skills.svg" alt="Top skills in DA, BI, BI Engineer and AE ads" width="100%">
</p>

- **261 BI Analyst/Developer ads.** HCMC has 63%, Hanoi 31%.
- **Most requested skills:** SQL 84%, Power BI 71%, stakeholder work 61%, data modeling 53%, Python 52%, Excel 41%, Tableau 28%.
- **Entry level:** only 11% of ads take an Intern, Fresher or Junior, a narrower door than Data Analyst (20%). Starting as a DA first is a realistic route into BI.

> I collected these ads myself and extracted the numbers automatically. 93% come from LinkedIn, so treat them as a reference. Method, charts and limits are in the [market report](../research/README.en.md).

### Top Companies Hiring BI in VN

| Tier | Companies | Stack |
|---|---|---|
| Banking | VPBank, Techcombank, MBBank, VIB, ACB | Power BI + Redshift/Oracle |
| Fintech | MoMo, VNPay, ZaloPay | Looker/Metabase + cloud DW |
| E-commerce | Shopee, Lazada, Tiki | Tableau/Looker + BigQuery |
| Enterprise | Vingroup, Masan, FPT | Power BI + SQL Server |
| MNCs | Unilever, Nestlé, Samsung | Tableau/Power BI |
| Consulting | Deloitte, PwC, EY | Power BI + various |

> The Stack column is a rough summary: it varies by team and may have changed. Always check the latest JD.

### Sample JD — Mid BI Developer (Banking)

```text
Requirements:
- 2-4 years of Power BI / Tableau experience
- Expert DAX, data modeling (star schema)
- Proficient SQL (Redshift/SQL Server)
- Understand ETL/data pipeline concepts
- RLS, workspace governance
- Conversational English

Description:
- Design enterprise data models for reporting
- Build interactive dashboards for C-level
- Implement RLS for 20+ branches
- Performance optimization (<5s load time)
- Train business users
- Collaborate with the DE team

Salary: 30-45 million + 2-4 months bonus
```

### Job Search Channels & Tips

| Channel | Best for |
|---|---|
| ITViec | The most BI JDs |
| LinkedIn "Power BI Vietnam" group | Networking, referral |
| Power BI Community VN (Facebook) | Jobs, tips, learning |
| Tableau User Group Vietnam | Tableau-specific |
| TopDev | Startup/tech companies |

### BI Hiring Trends (2026-2027)

> A survey published on December 24, 2026 found that **57.9%** of IT companies plan to scale back hiring of people with 0–2 years of experience, 17.6% are keeping numbers but making AI proficiency mandatory, and only 5.4% are hiring more ([VietnamNet](https://vietnamnet.vn/en/ai-pushes-nearly-60-of-vietnam-s-it-firms-to-cut-entry-level-hiring-2588045.html)). This covers IT as a whole, not data roles specifically.

| Trend | Impact |
|---|---|
| Power BI dominant in VN banking | PL-300 cert = strong advantage |
| Copilot replaces Q&A in Power BI | Microsoft says Q&A goes away in Feb 2027. Names, descriptions and synonyms in the semantic model decide whether Copilot answers correctly |
| Microsoft Fabric | Learn Fabric after PL-300, aiming for DP-600 |
| Self-service demand rising | BI shifts from "build" to "enable" |
| Semantic model standard | LookML/MetricFlow/Cube becoming popular |

---

## 11. Learning Schedule Templates

> PL-300 is a great goal for 12 weeks part-time. This cert both gives you structured learning and serves as "proof" for recruiters. Don't overthink it — pick one template and start today. 2h/day is enough. Every dashboard you build is a step forward.

### Template A: Part-time (2h/day)

**12 weeks — Power BI Fundamentals → PL-300 ready**

| Week | Focus | Practice |
|---|---|---|
| 1-2 | Power BI Desktop basics, data import | Build 2 simple reports |
| 3-4 | DAX fundamentals: measures, calculated columns | 20 DAX exercises |
| 5-6 | Data modeling: star schema, relationships | Design 2 models |
| 7-8 | DAX advanced: time intelligence, filter context | Pattern library |
| 9-10 | Power BI Service: publish, refresh, RLS | Deploy 1 workspace |
| 11-12 | PL-300 exam prep: practice tests | Mock exam ≥80% |

**Daily schedule (weekday):**

| Slot | Activity |
|---|---|
| 20:00-20:30 | Review yesterday + read theory |
| 20:30-21:30 | Hands-on practice |
| 21:30-22:00 | Note-taking, plan tomorrow |

**Weekend:** 3h Saturday deep-dive project work

### Template B: Full-time intensive (6 weeks)

| Week | Mon-Wed | Thu-Fri | Sat |
|---|---|---|---|
| 1 | SQL + Data modeling | Power BI basics | Mini project |
| 2 | DAX fundamentals | Viz best practices | Dashboard v1 |
| 3 | DAX advanced | Performance tuning | Optimize dashboard |
| 4 | Power Query + ETL | RLS + Governance | Enterprise model |
| 5 | Project: multi-source dashboard | Docs + deployment | Portfolio polish |
| 6 | PL-300 prep | Mock exams | Exam day |

### Progress Tracking

```text
| Week | Course % | DAX exercises | Dashboards built | PL-300 mock score |
|------|----------|---------------|------------------|-------------------|
| W1   | 15%      | 5             | 1 (basic)        | -                 |
| W2   | 30%      | 15            | 1 (improved)     | -                 |
| W3   | 50%      | 30            | 2                | -                 |
| ...  | ...      | ...           | ...              | 65% → 80%        |
```
