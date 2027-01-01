# 📊 Data Analyst (DA) — Career Roadmap

<p align="center">
  <img src="../assets/vi/role-da.svg" alt="Data Analyst: thám tử trước bảng manh mối" width="100%">
</p>

<p align="center">
  <a href="../techstack/fundamentals/SQL.md"><img src="../assets/logos/postgresql.svg" alt="SQL" height="44"></a>&nbsp;
  <a href="../techstack/fundamentals/PYTHON.md"><img src="../assets/logos/python.svg" alt="Python" height="44"></a>&nbsp;
  <a href="../techstack/bi-tools/POWERBI.md"><img src="../assets/logos/powerbi.svg" alt="Power BI" height="44"></a>&nbsp;
  <a href="../techstack/bi-tools/TABLEAU.md"><img src="../assets/logos/tableau.svg" alt="Tableau" height="44"></a>&nbsp;
  <a href="../techstack/fundamentals/GIT.md"><img src="../assets/logos/git.svg" alt="Git" height="44"></a>
</p>

> *Mỗi ngày, hàng triệu quyết định kinh doanh được đưa ra. Đằng sau mỗi quyết định đúng đắn, thường có một Data Analyst đã dành hàng giờ lọc qua dữ liệu, đặt đúng câu hỏi, và kể câu chuyện mà số liệu muốn nói. Bạn có bao giờ nhìn một bảng số liệu và tự hỏi "câu chuyện đằng sau đây là gì?" Nếu có, bạn đã mang trong mình tố chất của một Data Analyst. DA không chỉ là người biết SQL hay kéo dashboard — mà là người kể chuyện bằng dữ liệu, người đặt đúng câu hỏi trước khi tìm câu trả lời. Roadmap này sẽ dẫn bạn đi từ những bước chập chững đầu tiên cho đến khi bạn tự tin ngồi cùng bàn với C-level và nói "Dữ liệu cho thấy chúng ta nên..."*

<!-- -->

> 💬 **Góc nhìn cá nhân:** Nội dung ở đây dựa trên kinh nghiệm và góc nhìn của bản thân mình, không đại diện cho tất cả mọi quan điểm. Nếu thấy lệch so với góc nhìn của bạn thì vui lòng bỏ qua nhé, haha 😄

## 1. Tổng quan vai trò

**Data Analyst** là người biến dữ liệu thô thành insight hành động. DA thu thập, làm sạch, phân tích dữ liệu và trình bày kết quả cho stakeholder để hỗ trợ ra quyết định kinh doanh.

### Responsibilities chính

- Thu thập & làm sạch dữ liệu từ nhiều nguồn
- Xây dựng báo cáo, dashboard cho business
- Phân tích xu hướng, pattern trong dữ liệu
- Đề xuất hành động dựa trên data-driven insights
- Hỗ trợ A/B testing và đo lường hiệu quả
- Tự động hóa quy trình báo cáo

### Typical Day

| Thời gian | Hoạt động |
|---|---|
| 8:30 - 9:30 | Check metrics, data quality alerts |
| 9:30 - 11:00 | SQL queries, data exploration |
| 11:00 - 12:00 | Stakeholder meeting, đặt câu hỏi business |
| 13:00 - 15:00 | Build/update dashboard, viết analysis |
| 15:00 - 16:30 | Deep-dive analysis, tìm root cause |
| 16:30 - 17:30 | Document findings, chuẩn bị presentation |

---

## 2. Skill Matrix theo Level

> Vậy, từ một người mới bắt đầu đến một Senior DA — bạn cần gì? Mỗi level không phải một tấm bằng bạn nhận được rồi cất đi — mà là một tầng năng lực bạn xây dựng mỗi ngày. Từ Intern chỉ biết gõ SELECT * đến Senior tự tin đề xuất metric framework cho cả công ty, mỗi bước đều có thử thách riêng. Bảng dưới đây giúp bạn biết "mình đang ở đâu" và "cần gì để lên tầng tiếp."

### Technical Skills

| Skill | Intern | Fresher | Junior | Mid | Senior |
|---|:---:|:---:|:---:|:---:|:---:|
| Excel/Google Sheets | Basic formulas | VLOOKUP, Pivot | Advanced (Power Query) | VBA/Macros | Template design |
| SQL | SELECT, WHERE | JOINs, GROUP BY | Subquery, CTE, Window fn | Optimization, query plan | Complex analytics |
| Python/R | - | Pandas cơ bản | EDA, Visualization | Statistical modeling | ML basics, Automation |
| BI Tools (Power BI/Tableau) | - | Kéo thả cơ bản | Calculated fields | Data modeling, DAX | Architecture, Governance |
| Statistics | Mô tả (mean, median) | Phân phối, Correlation | Hypothesis testing | Regression, A/B test | Causal inference |
| Data Storytelling | - | Chart đúng loại | Narrative structure | Executive summary | Strategic recommendation |
| Git/Version Control | - | - | Basic commit/push | Branching | CI/CD awareness |
| Dùng AI (Copilot, Claude, ChatGPT…) | Hỏi để hiểu khái niệm | Nhờ giải thích lỗi SQL/Python | Viết nháp bằng AI, tự kiểm lại số | Quy trình review output AI | Quy định dùng AI cho team |

### Soft Skills

| Skill | Intern | Fresher | Junior | Mid | Senior |
|---|:---:|:---:|:---:|:---:|:---:|
| Communication | Viết report cơ bản | Trình bày trong team | Present cho PM/Lead | Present cho Director | Executive presentation |
| Business Acumen | Hiểu product | Hiểu metrics | Đặt đúng câu hỏi | Propose initiatives | Strategy alignment |
| Problem Solving | Follow instructions | Solve defined problems | Scope problems | Frame ambiguous problems | Define methodology |
| Stakeholder Mgmt | - | Respond to requests | Proactive updates | Manage expectations | Influence decisions |
| Mentoring | - | - | - | Guide junior/intern | Build team capability |

---

## 3. Learning Path chi tiết

> Đây là hành trình mà hầu hết DA đã đi qua. Không ai nhảy từ bước 1 lên bước 10. Hành trình từ zero đến hero không phải là đường thẳng. Có những tuần bạn sẽ thấy mọi thứ "click", và có những tuần bạn muốn đập laptop. Đó là bình thường. Roadmap dưới đây không phải deadline — mà là bản đồ. Bạn đi nhanh hay chậm tùy nhịp, miễn là không dừng lại.

<p align="center">
  <img src="../assets/vi/journey-da.svg" alt="Bốn chặng học từ Intern tới Senior" width="100%">
</p>

### Phase 1: Foundation (Intern → Fresher) — 0-6 tháng

**Mục tiêu:** Nắm vững công cụ cơ bản, query data tự tin

| Tuần | Chủ đề | Output |
|---|---|---|
| 1-2 | Excel: formulas, pivot tables, charts | Dashboard đơn giản từ sample data |
| 3-4 | SQL cơ bản: SELECT, WHERE, JOIN | 10 queries trên sample DB |
| 5-8 | SQL nâng cao: GROUP BY, HAVING, subqueries | Bộ report queries hoàn chỉnh |
| 9-12 | Intro Python: Pandas, basic visualization | EDA notebook trên real dataset |
| 13-16 | Statistics cơ bản: mô tả, phân phối | Statistical summary report |
| 17-20 | BI Tool (Power BI): kết nối data, dashboard | 1 dashboard end-to-end |
| 21-24 | Mini project: phân tích dataset thực tế | Portfolio piece #1 |

### Phase 2: Core Competency (Fresher → Junior) — 6-12 tháng

**Mục tiêu:** Tự chủ phân tích, deliver insight có giá trị

| Tuần | Chủ đề | Output |
|---|---|---|
| 1-4 | SQL window functions, CTEs, performance + Git (commit, push, PR) | Optimized query set on GitHub |
| 5-8 | Python: Matplotlib, Seaborn, Plotly | Visualization portfolio |
| 9-12 | Statistics: hypothesis testing, correlation | A/B test analysis |
| 13-16 | Power BI/Tableau: DAX, calculated fields | Multi-page dashboard |
| 17-20 | Data storytelling & presentation | 3 case study presentations |
| 21-24 | End-to-end project: business problem → insight | Portfolio piece #2 |

### Phase 3: Advanced (Junior → Mid) — 12-24 tháng

**Mục tiêu:** Tự define scope, dẫn dắt analysis direction

| Tháng | Chủ đề | Output |
|---|---|---|
| 1-2 | Advanced statistics: regression, time series | Forecasting model |
| 3-4 | Python automation: scheduling, ETL basics | Automated report pipeline |
| 5-6 | Data modeling: star schema, dimensional | Redesigned data model |
| 7-8 | A/B testing: design, power analysis, interpretation | Test framework document |
| 9-10 | Product analytics: funnel, cohort, retention | Product analysis playbook |
| 11-12 | Leadership: mentoring, project management | Lead 1 cross-team initiative |

### Phase 4: Expert (Mid → Senior) — 24+ tháng

**Mục tiêu:** Define methodology, influence strategy

| Tháng | Chủ đề | Output |
|---|---|---|
| 1-3 | Causal inference, experimentation platform | Experimentation framework |
| 4-6 | ML basics: classification, clustering for segmentation | Customer segmentation model |
| 7-9 | Analytics engineering: dbt, data quality | Self-serve analytics layer |
| 10-12 | Strategic thinking: OKR setting, metric framework | Company metric tree |
| Ongoing | Mentoring, hiring, building analytics culture | Team growth |

---

## 4. Resources

> Tin vui là nguồn học miễn phí ngày nay cực kỳ phong phú. Thời đại này không thiếu tài liệu — thiếu người biết chọn đúng tài liệu cho đúng giai đoạn. Đừng nhảy vào đọc "Causal Inference" khi bạn còn chưa viết nổi một CTE. Dưới đây là những resources đã được filter — chọn vài cái hợp giai đoạn của bạn là đủ, không cần học hết.

### Courses (Verified ✓)

| Course | Platform | Level | Link |
|---|---|---|---|
| Google Data Analytics Professional Certificate | Coursera | Beginner | [Link](https://www.coursera.org/professional-certificates/google-data-analytics) |
| IBM Data Analyst Professional Certificate | Coursera | Beginner | [Link](https://www.coursera.org/professional-certificates/ibm-data-analyst) |
| Data Analyst in SQL | DataCamp | Beginner-Mid | [Link](https://www.datacamp.com/tracks/data-analyst-in-sql) |
| Data Analyst with Python | DataCamp | Mid | [Link](https://www.datacamp.com/tracks/data-analyst-with-python) |
| Statistics Fundamentals | Khan Academy | Beginner | [Link](https://www.khanacademy.org/math/statistics-probability) |
| SQL for Data Analysis | Udacity | Beginner | [Link](https://www.udacity.com/course/sql-for-data-analysis--ud198) |
| The Complete SQL Bootcamp | Udemy | Beginner | [Link](https://www.udemy.com/course/the-complete-sql-bootcamp/) |
| Microsoft Power BI Data Analyst (PL-300) | Microsoft Learn | Mid | [Link](https://learn.microsoft.com/en-us/credentials/certifications/data-analyst-associate/) |

### Books

| Sách | Tác giả | Level |
|---|---|---|
| Storytelling with Data | Cole Nussbaumer Knaflic | All |
| Naked Statistics | Charles Wheelan | Beginner |
| Python for Data Analysis (3rd Ed) | Wes McKinney | Mid |
| Thinking with Data | Max Shron | Mid |
| Lean Analytics | Alistair Croll & Benjamin Yoskovitz | Mid-Senior |
| The Art of Statistics | David Spiegelhalter | Mid |

### Certifications

| Cert | Tổ chức | Giá trị |
|---|---|---|
| Google Data Analytics Certificate | Google/Coursera | Entry-level, widely recognized |
| Microsoft PL-300 (Power BI) | Microsoft | Industry standard cho BI |
| Tableau Desktop Foundations (tên cũ: Desktop Specialist) | Salesforce | Visualization |
| IBM Data Analyst | IBM/Coursera | Comprehensive |
| AWS Certified Cloud Practitioner | AWS | Cloud fundamentals |

### Communities & Practice

| Resource | Link |
|---|---|
| Kaggle Datasets & Competitions | [kaggle.com](https://www.kaggle.com) |
| StrataScratch (SQL practice) | [stratascratch.com](https://www.stratascratch.com) |
| LeetCode Database | [leetcode.com/problemset/database](https://leetcode.com/problemset/database/) |
| r/dataanalysis | [reddit.com/r/dataanalysis](https://www.reddit.com/r/dataanalysis/) |
| DataTalks.Club | [datatalks.club](https://datatalks.club/) |
| Mode SQL Tutorial | [thoughtspot.com/sql-tutorial](https://www.thoughtspot.com/sql-tutorial) |

---

## 5. Portfolio Projects gợi ý

> Portfolio là bằng chứng bạn "làm được" chứ không chỉ "biết." Nhà tuyển dụng đọc CV 30 giây, nhưng xem portfolio 5 phút. Một project có GitHub link, có README sạch, có insight thực tế — đáng giá hơn 10 dòng bullet point trên CV. Hãy chọn 2-3 projects phù hợp level và làm cho tử tế.

### Intern/Fresher Level

1. **Sales Dashboard** — Phân tích doanh thu theo thời gian, khu vực (Excel + Power BI)
2. **Customer Survey Analysis** — Làm sạch survey data, tìm insight (Python + Pandas)
3. **Web Scraping + EDA** — Thu thập data từ web, exploratory analysis

### Junior Level

1. **E-commerce Funnel Analysis** — Conversion rate, drop-off analysis (SQL + Python)
2. **HR Attrition Analysis** — Tìm factors ảnh hưởng turnover (Statistical analysis)
3. **Marketing Campaign Performance** — ROI analysis, channel comparison

### Mid Level

1. **A/B Test Design & Analysis** — Design experiment, power calculation, interpretation
2. **Customer Segmentation** — RFM analysis, clustering (Python/R)
3. **Automated Reporting Pipeline** — Scheduled reports, alerting (Python + Airflow)

### Senior Level

1. **Metric Framework Design** — Define KPI tree cho product/company
2. **Experimentation Platform** — Build internal A/B testing framework
3. **Self-serve Analytics** — Data modeling + semantic layer cho business users

---

## 6. Interview Prep

> Chuẩn bị cho vòng phỏng vấn — nơi mà nhiều người giỏi nhưng vẫn trượt vì không biết cách trình bày. Interview là một skill riêng — nó không hoàn toàn phản ánh năng lực thực. Nhưng nó là cánh cửa bạn cần mở. Hãy chuẩn bị như một VĐV: luyện tập, mock, và tin vào quá trình. Người pass interview không phải người giỏi nhất — mà là người chuẩn bị tốt nhất.

### Technical Questions (by level)

**Fresher/Junior:**

- Viết SQL query: top 5 customers by revenue last month
- Window functions: running total, rank within group
- Giải thích sự khác nhau giữa INNER JOIN vs LEFT JOIN
- Khi nào dùng WHERE vs HAVING?

**Mid:**

- Design metrics cho feature mới (e.g., notification system)
- Detect data anomaly: revenue đột ngột tăng 50%, investigate gì?
- A/B test: sample size calculation, khi nào dừng test?
- Explain p-value cho non-technical stakeholder

**Senior:**

- Thiết kế metric framework cho product mới
- Trade-off giữa accuracy vs speed trong reporting
- Khi insight mâu thuẫn với gut feeling của leadership, xử lý thế nào?
- Build analytics team from scratch: hiring, process, tools

### Case Study Format

1. **Clarify** — Hỏi lại requirements, scope
2. **Structure** — Break down thành components
3. **Analyze** — Identify data sources, methodology
4. **Recommend** — Actionable next steps
5. **Measure** — Metrics to track success

---

## 7. Salary Benchmark (VN Market 2025-2026)

> Tiền không phải tất cả, nhưng biết được thị trường giúp bạn negotiate tự tin hơn. Những con số dưới đây là khoảng ước tính, kèm bảng đối chiếu với các nguồn công khai — không phải để bạn so sánh với người khác, mà để bạn đàm phán đúng giá trị khi ngồi bàn HR.

<p align="center">
  <img src="../assets/vi/salary-da.svg" alt="Biểu đồ khoảng lương theo level" width="100%">
</p>

| Level | YoE | Salary Range (VND/tháng) | Note |
|---|---|---|---|
| Intern | 0 | 3-7 triệu | Thường part-time |
| Fresher | 0-1 | 8-15 triệu | Entry-level |
| Junior | 1-2 | 12-22 triệu | Có portfolio |
| Mid | 2-4 | 20-40 triệu | Tự chủ delivery |
| Senior | 4-7+ | 28-55 triệu | Lead initiatives |
| Lead/Principal | 7+ | 50-100+ triệu | Strategy + team |

> *Salary phụ thuộc nhiều vào industry (fintech/banking > retail), company size, và khu vực. Trong tin tuyển dụng 2026 chưa thấy chênh lệch rõ giữa HCM và HN. Nhưng nhớ: salary chỉ là một phần — learning opportunity, team culture, và growth potential đôi khi đáng giá hơn 5 triệu/tháng.*

### Đối chiếu với thị trường (kiểm tra 01/2027)

| Nguồn | Nhóm so sánh | Mức công bố (triệu VND/tháng) |
|---|---|---|
| TopCV 2025–2026, dẫn qua [TechData](https://techdata.ai/muc-luong-data-analyst-2026-va-du-bao-2027-ai-dang-thay-doi-gia-tri-cua-nghe-phan-tich-du-lieu/) | Data Analyst: dưới 1 năm / 1–3 năm / 3–5 năm / từ 5 năm | 9,7–14,4 / 12,6–23,4 / 15,8–28,1 / 21–36,5 |
| [CareerLink 2026](https://www.careerlink.vn/cam-nang-luong/muc-luong-data-analyst/) | Fresher / 1–3 năm / Senior / Lead | 10–15 / 15–25 / 25–40 / 40–60 |
| [Talent Hunter](https://talenthunter.asia/blog/salary-insights/luong-data-analyst-va-data-scientist-tai-viet-nam) | Junior 1–2 năm / Mid 2–4 năm | 15–25 / 25–40 |
| ITviec 2025–2026, dẫn qua [TechData](https://techdata.ai/muc-luong-data-analyst-2026-va-du-bao-2027-ai-dang-thay-doi-gia-tri-cua-nghe-phan-tich-du-lieu/) | Trung vị nhóm gộp DA, Data Scientist, BI: 1–2 năm / 5–8 năm | 23,8 / 42,5 |
| [Tin tuyển dụng 2026](../research/README.md#10-lương-công-bố) (mình tự thu thập) | Nhóm gộp DA + BI: Junior / Mid / Senior, từ sàn trung vị tới trần phân vị 75 | 12–30 / 17–43 / 30–65 |

> **Cách đọc:** Fresher và Junior khớp thị trường. Mid khớp, nhưng TopCV nằm ở nửa dưới. Senior đã được hạ từ 35–70 xuống 28–55 triệu (01/2027), vì hai nguồn phổ thông dừng ở khoảng 36–40 triệu. Phần trên 40 triệu chỉ nên kỳ vọng ở công ty công nghệ, fintech hoặc công ty nước ngoài. Lead/Principal giữ nguyên, nhưng CareerLink chỉ ghi 40–60 triệu cho Lead. Tin tuyển dụng 2026 cho cùng bức tranh: trần trung vị của Senior nhóm DA/BI là 40 triệu (19 mức lương).

---

## 8. Career Progression Paths từ DA

> DA không phải ngõ cụt. Đây là ngã tư — và bạn có nhiều con đường phía trước hơn bạn nghĩ. Có người chọn đi sâu thành Senior DA, có người chuyển sang Analytics Engineer, có người nhảy sang Product. Quan trọng là bạn hiểu options để chọn con đường phù hợp nhất với mình.

```text
DA Senior ─┬─→ Analytics Manager → Head of Analytics
           ├─→ Analytics Engineer (xem ROADMAP-SWITCH-DA-TO-AE.md)
           ├─→ Data Scientist
           ├─→ Product Manager (Data-driven PM)
           └─→ BI Engineer
```

---

## 9. Day-in-the-Life Stories

> Đọc JD thì ai cũng viết hay — nhưng thực tế ngày đi làm trông như thế nào? Dưới đây là 3 ngày làm việc minh họa ở 3 level khác nhau. Để bạn hình dung không chỉ "học gì" mà còn "sống như thế nào" khi ở mỗi giai đoạn.

### Intern DA — Banking sector

| Thời gian | Hoạt động | Tools |
|---|---|---|
| 9:00 | Đến office, check email, đọc task trên Jira | Jira, Outlook |
| 9:30 | Senior giao: "Pull data khách hàng mở tài khoản tháng 6" | - |
| 10:00 | Viết SQL query, JOIN 3 bảng, filter by date | DBeaver, Redshift |
| 11:00 | Copy kết quả vào Excel, tạo pivot table | Excel |
| 11:30 | Hỏi senior: "Cột status có mấy giá trị?" | Slack |
| 13:30 | Tạo biểu đồ bar chart: số lượng theo khu vực | Excel |
| 14:30 | Senior review, feedback: "Thêm % so với tháng trước" | - |
| 15:00 | Sửa lại, thêm comparison | Excel |
| 16:00 | Gửi file cho senior, viết summary 3 dòng | Email |
| 16:30 | Self-study: video SQL window functions | YouTube, LeetCode |

> **Cảm nhận:** "Chủ yếu follow instructions. SQL skills improve nhanh nhất giai đoạn này."

### Junior DA — E-commerce

| Thời gian | Hoạt động | Tools |
|---|---|---|
| 8:30 | Check daily metrics dashboard, note anomalies | Power BI, Slack |
| 9:00 | Standup: report yesterday's findings | Google Meet |
| 9:30 | Deep-dive: "Tại sao conversion rate drop 15%?" | SQL (BigQuery) |
| 10:30 | Query funnel data, segment by device, region | BigQuery, Jupyter |
| 11:30 | Tìm ra: mobile checkout bug → drop ở payment step | - |
| 13:00 | Viết analysis doc, kèm charts | Notion, Python (Plotly) |
| 14:00 | Meeting với PM: discuss findings, next steps | Google Meet |
| 14:30 | PM request: "Build weekly campaign performance report" | - |
| 15:00 | Design report template, define metrics | Power BI |
| 16:30 | Set up scheduled refresh, test | Power BI Service |
| 17:00 | PR review: teammate's SQL query | GitHub |

> **Cảm nhận:** "Bắt đầu tự identify problems. Balance giữa ad-hoc requests và deep analysis."

### Senior DA — Fintech

| Thời gian | Hoạt động | Tools |
|---|---|---|
| 8:00 | Review overnight alerts: churn model drift | Slack, MLflow |
| 8:30 | 1:1 với junior: review analysis, coaching | Zoom |
| 9:30 | Leadership meeting: present Q2 growth analysis | Slides, Looker |
| 10:30 | Define experimentation framework cho new feature | Notion, Python |
| 11:30 | Review A/B test results: pricing experiment | Python (statsmodels) |
| 13:00 | Collaborate với AE: define metrics cho semantic layer | dbt docs, Slack |
| 14:00 | Design customer health score methodology | Python, SQL |
| 15:30 | Interview candidate (junior DA) | Zoom |
| 16:30 | Strategic doc: "Analytics Roadmap Q3-Q4" | Google Docs |
| 17:00 | Mentor session: guide mid DA on causal inference | Slack huddle |

> **Cảm nhận:** "Ít code hơn, nhiều strategic thinking. Define 'what we measure' chứ không chỉ 'how we measure'."

---

## 10. Vietnam Job Market Analysis

> Thị trường đang phân hóa: nhu cầu data vẫn tăng, nhưng cửa vào cho người mới hẹp hơn vài năm trước và kỳ vọng cao hơn hẳn. Hiểu thị trường giúp bạn biết cần học gì để "khớp" với những gì doanh nghiệp đang tìm — thay vì học mò rồi thất vọng khi đi phỏng vấn.

### Market Overview (đầu 2027)

- **Nhu cầu vẫn tăng:** tin tuyển Data/AI/ML tăng 42,1% và Python tăng 36,1% so với cùng kỳ ([ITviec Q3/2025](https://itviec.com/blog/vietnam-it-job-market-q3-2025-shifting-skill-requirements/)). Quý 2/2025 là 64%
- **Cửa vào hẹp lại:** Khảo sát đăng ngày 24/12/2026: **57,9%** công ty IT định giảm tuyển người 0–2 năm kinh nghiệm, 17,6% giữ nguyên số lượng nhưng bắt buộc biết dùng AI, chỉ 5,4% tuyển thêm ([VietnamNet](https://vietnamnet.vn/en/ai-pushes-nearly-60-of-vietnam-s-it-firms-to-cut-entry-level-hiring-2588045.html)). Đây là số của ngành IT nói chung, không riêng data.
- **Nghĩa là gì với bạn:** DA vẫn là lối vào data quen thuộc, nhưng "biết SQL và làm được dashboard" không còn đủ. Hồ sơ fresher nên có 1–2 project tự định nghĩa bài toán, và cho thấy bạn kiểm chứng kết quả AI viết như thế nào

### Số liệu từ tin tuyển dụng 2026

<p align="center">
  <img src="../research/images/vi/05-roadmap-skills.svg" alt="Top kỹ năng trong tin tuyển DA, BI, BI Engineer và AE" width="100%">
</p>

- **1.149 tin Data Analyst**, đứng thứ ba sau AI Engineer và Data Engineer. TP.HCM 53%, Hà Nội 40%.
- **Kỹ năng hay gặp nhất:** SQL 76%, Power BI 63%, Python 58%, thống kê 45%, Tableau 41%, Excel 38%. GenAI mới có ở 11% tin.
- **Cửa vào:** 20% tin nhận Intern, Fresher hoặc Junior, rộng nhất trong các nghề data mình đếm. Nhưng 82% tin gắn nhãn "Fresher" trên toàn bộ dữ liệu lại đòi từ 2 năm kinh nghiệm, nên hãy đọc phần yêu cầu thay vì chỉ lọc theo nhãn.

> Số này do mình tự thu thập và trích tự động, 93% từ LinkedIn, nên chỉ xem là tham khảo. Cách làm, biểu đồ và giới hạn nằm ở [báo cáo thị trường](../research/README.md).

### Top Companies tuyển DA tại VN

| Tier | Companies | Đặc điểm |
|---|---|---|
| Banking/Finance | VPBank, Techcombank, MBBank, TPBank, VIB, MSB | Salary cao, stable, SQL-heavy |
| Fintech | MoMo, ZaloPay, VNPay, Timo | Fast-paced, product analytics |
| E-commerce | Shopee, Lazada, Tiki | Large data, A/B testing |
| Tech/Product | VNG, FPT, Grab | Modern stack, Python-heavy |
| Consulting | BCG X, McKinsey (QuantumBlack) | Prestige, broad exposure |
| Foreign MNCs | Unilever, Nestlé, P&G | Structured, global standards |

### Kênh tìm việc

| Kênh | Link | Best for |
|---|---|---|
| ITViec | [itviec.com](https://itviec.com/) | IT/Data roles, salary transparent |
| TopDev | [topdev.vn](https://topdev.vn/) | Tech companies |
| LinkedIn | [linkedin.com](https://linkedin.com/) | Senior roles, MNCs |
| Glassdoor | [glassdoor.com](https://www.glassdoor.com/) | Salary research |
| VietnamWorks | [vietnamworks.com](https://www.vietnamworks.com/) | Enterprise companies |
| Facebook Groups | "Data Analytics Vietnam", "SQL Vietnam" | Community, referral |

### JD mẫu — Junior Data Analyst (Banking)

```text
Yêu cầu:
- 1-2 năm kinh nghiệm phân tích dữ liệu
- Thành thạo SQL (JOIN, subquery, window functions)
- Sử dụng tốt Excel/Power BI
- Biết Python (Pandas) là lợi thế
- Khả năng trình bày, communication tốt
- Tiếng Anh đọc hiểu tài liệu

Mô tả công việc:
- Xây dựng báo cáo định kỳ (daily, weekly, monthly)
- Phân tích ad-hoc theo yêu cầu từ business
- Phát triển dashboard theo dõi KPIs
- Hỗ trợ data quality monitoring
- Tham gia các dự án cross-functional

Quyền lợi:
- Lương: 15-22 triệu (negotiable)
- Thưởng: 2-4 tháng
- Bảo hiểm sức khỏe, teambuilding
- Training budget hàng năm
```

### Hiring Trends 2026-2027

| Trend | Impact cho DA |
|---|---|
| AI viết được query và chart cơ bản | Giá trị dồn về đặt đúng câu hỏi, kiểm chứng số liệu, hiểu business |
| Nhu cầu Python tăng 36,1% (Q3/2025) | Python nên có từ level Junior |
| Dữ liệu cá nhân có luật riêng từ 01/2026 | Biết phân loại, che (mask) dữ liệu khách hàng trước khi phân tích hoặc đưa vào AI. |
| Data quality focus | DA expected contribute vào DQ monitoring |
| Self-service analytics | DA shift từ "report maker" → "enabler" |
| Headcount tightening | Cần multi-skill (SQL + Python + BI + Stats) |

---

## 11. Learning Schedule Templates

> Có roadmap mà không có schedule thì giống có bản đồ mà không có lịch bay. Dưới đây là 2 template thực tế — một cho bạn đang đi làm (part-time), một cho bạn đang all-in career switch (full-time). Chọn cái phù hợp hoàn cảnh, đừng ép mình vào khuôn không vừa.

### Template A: Part-time (2h/ngày, đang đi làm)

**24 tuần (6 tháng) — Foundation phase**

| Ngày | Thời gian | Hoạt động | Duration |
|---|---|---|---|
| Thứ 2 | 20:00-22:00 | Course video + note | 2h |
| Thứ 3 | 20:00-22:00 | SQL practice (StrataScratch/LeetCode) | 2h |
| Thứ 4 | 20:00-22:00 | Course video + note | 2h |
| Thứ 5 | 20:00-22:00 | Python/Excel practice | 2h |
| Thứ 6 | 20:00-22:00 | Mini project work | 2h |
| Thứ 7 | 09:00-12:00 | Deep practice: project/portfolio | 3h |
| CN | 09:00-11:00 | Review tuần, plan tuần sau | 2h |

**Total: ~15h/tuần**

### Template B: Full-time (đang tìm việc/career switch)

**12 tuần intensive**

| Thời gian | Hoạt động | Duration |
|---|---|---|
| 8:00-9:00 | Review yesterday's learning | 1h |
| 9:00-12:00 | Course/Tutorial (focused learning) | 3h |
| 13:00-15:00 | Hands-on practice (SQL/Python/BI) | 2h |
| 15:00-17:00 | Project work (portfolio building) | 2h |
| 17:00-18:00 | Community (read articles, answer questions) | 1h |
| Evening | Light review, podcast/video | Optional |

**Total: ~9h/ngày, 5 ngày/tuần = 45h/tuần**

### Progress Tracking Template (Notion/Spreadsheet)

```text
| Tuần | Chủ đề | Course progress | Practice problems | Project milestone | Confidence (1-5) |
|------|---------|----------------|-------------------|-------------------|-------------------|
| W1   | SQL basics | 30% Google cert | 10 LeetCode Easy | Setup environment | 2 |
| W2   | SQL JOINs | 45% Google cert | 15 StrataScratch | First query set | 3 |
| W3   | SQL agg  | 60% Google cert | 20 problems total | Report queries | 3 |
| ...  | ...      | ...            | ...               | ...               | ... |
```

### Milestones to track:

| Milestone | Target date | Evidence |
|---|---|---|
| ✅ Complete SQL fundamentals course | Week 4 | Certificate |
| ✅ Solve 50 SQL problems | Week 8 | Profile link |
| ✅ First Power BI dashboard | Week 12 | Published link |
| ✅ Python EDA notebook | Week 16 | GitHub repo |
| ✅ Portfolio project #1 complete | Week 20 | Live demo |
| ✅ Ready for interview | Week 24 | Mock interview passed |
