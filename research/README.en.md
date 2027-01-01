# 📈 Vietnam's Data & AI Job Market in 2026

<p align="center">
  <a href="../README.en.md"><img src="https://img.shields.io/badge/Home-Main_page-orange?style=for-the-badge" alt="Home"></a>
  <a href="./README.md"><img src="https://img.shields.io/badge/Ngôn_ngữ-Tiếng_Việt-blue?style=for-the-badge" alt="Tiếng Việt"></a>
</p>

> I collected more than 10,000 job ads between March 2026 and early 2027, then counted what employers actually ask for. The roadmaps in this repo are checked against these numbers.

<!-- -->

> 💬 **Personal view:** The grouping and comments here are my own and don't represent every point of view. If they don't match yours, feel free to skip them, haha 😄

## Five things to remember

1. **AI Engineers and Data Engineers make up 45% of ads.** Data Analyst is third at 16%.
2. **The door for newcomers is narrow.** Intern, Fresher and Junior together are only about 14% of ads with a known level. For Data Analyst it is 20%.
3. **Don't trust the "Fresher" tag.** Of the ads that carry it and state a number of years, 82% ask for 2 or more.
4. **SQL is the entry ticket for every analytics role.** At least 76% of DA, BI, BI Engineer, AE and DE ads mention it.
5. **Advertised ceilings at Senior:** the median is 40 million VND for DA/BI and 60 million for DE/AE/BI Engineer. Only about 12% of ads state pay.

## 1. Where does the data come from?

![Data cleaning steps](./images/en/01-funnel.svg)

**How to read it:** each bar is the number of ads left after a step. The grey number is how many that step removed.

- Sources: 93% LinkedIn; the rest from JobOKO, CareerViet, VietnamWorks, CareerLink, TopDev and company sites.
- Duplicates share the same title, company and location. I kept the newest copy.
- 97 ads posted in Vietnam for jobs in Bangkok, Malaysia and elsewhere were removed.
- The 467 "Other" ads cover data labeling, DBA, market research, data governance and data quality. Charts after section 2 leave them out.

## 2. Which roles are hiring most?

![Ads by job group](./images/en/02-roles.svg)

**How to read it:** the bold number is the ad count, the grey one its share of 7,140 ads. Each ad belongs to one group, based on its title. ([roles.csv](./data/roles.csv))

- **The titles "Analytics Engineer" (88 ads) and "BI Engineer" (28 ads) are rare.** If you're heading that way, also search "Data Engineer" and "BI Developer", then filter by reading the JD.
- Business Analyst is included because it is often grouped with data roles, but the work is mostly business process analysis.

## 3. Hanoi or Ho Chi Minh City?

![Share by city](./images/en/03-cities.svg)

**How to read it:** each row is 100% of a group's ads. ([cities.csv](./data/cities.csv))

- The two cities are close for AI, Data Engineer and Data Scientist roles.
- Business Analyst leans towards Hanoi (57%). BI Analyst/Developer and Analytics Engineer lean towards HCMC (63–64%).

## 4. Which skills do employers want?

![Skill heatmap by job group](./images/en/04-skills.svg)

**How to read it:** go down a column to see what a role needs, or across a row to see where a skill is useful. A cell showing 76 means 76% of that group's ads mention the skill. ([skills.csv](./data/skills.csv) has all 33 skills)

- **SQL and Python** open the most doors. Business Analyst is the exception, with almost no Python (5%).
- **Power BI** leads the BI tools for both DA (63%) and BI (71%), ahead of Tableau and Looker.
- **Spark and Airflow** signal a Data Engineer. **dbt** signals an Analytics Engineer.

## 5. The four roadmap roles

![Top skills for DA, BI, BI Engineer and AE](./images/en/05-roadmap-skills.svg)

**How to read it:** the 8 most common skills for each role. BI Engineer and AE have few ads, so a gap of a few points means nothing.

- **"Stakeholder" is in the top 5 for all four roles.** Working with people is written into the JD, not an extra.
- **52% of AE ads ask for dbt, but only 7% of BI Engineer ads do.** In Vietnam, BI Engineer leans towards data modeling, ETL and Power BI.
- From DA to AE, the biggest gaps are dbt (8% → 52%), data modeling (31% → 69%) and Git (4% → 31%).

## 6. Which levels are hired?

![Level mix](./images/en/06-levels.svg)

**How to read it:** darker means more senior. Very short segments have no label. The "All groups" row is the overall average. ([levels.csv](./data/levels.csv))

- Mid and Senior make up 78%.
- The widest entry doors are Data Analyst (20% Intern/Fresher/Junior) and AI Engineer (18%). The narrowest are Analytics Engineer (5%) and ML/MLOps (6%).

## 7. How many years of experience?

![Distribution of minimum years of experience](./images/en/07-experience.svg)

**How to read it:** an ad asking for "2–4 years" counts as 2. ([experience.csv](./data/experience.csv))

- The median is 3 years. Nearly a third of ads (32%) accept people with under 3 years.
- Almost no ad says "0 years" (16 ads). Newcomers usually have to apply to 1-year ads and use projects to make up the difference.

## 8. The "Fresher" tag trap

![Fresher tag vs required years](./images/en/08-fresher-label.svg)

**How to read it:** only ads tagged "Fresher" in the raw data. Dark columns ask for 2 or more years. ([source_label_vs_years.csv](./data/source_label_vs_years.csv))

- This is the level column in my collected file. A wrong tag may come from the job board or from my collection step, not necessarily from the employer.
- **When job hunting:** don't filter by level alone. Read the requirements. It works the other way too: some "Senior" ads ask for only 2 years.

## 9. How far has GenAI reached?

![Share of ads mentioning GenAI by job group](./images/en/09-genai.svg)

**How to read it:** this counts both ads for building LLM applications and ads that only want you to use AI assistants.

- About 1 in 5 Data Engineer and Analytics Engineer ads already mention GenAI.
- For DA and BI it is still 8–11%. Using AI is a plus; SQL and Power BI are still the core.

## 10. Advertised salaries

![Advertised salary ceilings by level and group](./images/en/10-salary.svg)

**How to read it:** each bar holds the middle 50% of offers, the black mark is the median, and `n` is the number of offers. The "ceiling" is the highest figure in the ad, including "up to" wording. ([salary_by_family_level.csv](./data/salary_by_family_level.csv))

| Median ceiling (million VND/month) | Junior | Mid | Senior |
|---|---|---|---|
| DA + BI | 15 | 30 | 40 |
| DE + AE + BI Engineer | 25 | 40 | 60 |
| AI + ML | 30 | 45 | 65 |
| Business Analyst | 20 | 34 | 40 |

- I merged similar roles so that every cell has at least 15 offers. AE alone has just 1 Senior offer, so nothing can be said about AE separately.
- **Don't treat the ceiling as your expectation.** For Senior DA/BI ads that state both ends, the typical range is 30–39 million.

## 11. Checked against the roadmaps

![Roadmap salary ranges vs job ads](./images/en/11-salary-vs-roadmap.svg)

**How to read it:** the coloured bar is the roadmap range. The grey bar runs from the median floor to the 75th-percentile ceiling in the ads. The chart shows the updated ranges.

After this check I lowered three Senior ranges:

| Roadmap | Before | After |
|---|---|---|
| BI | 40–75 | 30–65 |
| BI Engineer | 45–85 | 35–80 |
| Analytics Engineer | 45–90 | 35–80 |

Junior and Mid ranges stay because they still sit within the data. Lead ranges also stay, because 5–6 offers are too few to draw a conclusion.

## 12. Who is hiring?

![Companies posting the most ads](./images/en/12-companies.svg)

**How to read it:** unique ads across the 9 job groups. Many ads doesn't mean many openings, since one position can be posted several times under different titles. ([top_companies.csv](./data/top_companies.csv))

## 13. Why is there no trend chart?

![Ads collected per month](./images/en/13-crawl-months.svg)

The monthly count depends on my collection schedule, not on hiring demand. A trend drawn from it would mislead.

## Limits to keep in mind

- The data is mostly LinkedIn and misses nearly all of Q1 2026, so it does not represent the whole market. Jobs posted only on Facebook or filled by referral are not here.
- **Job group, level, skills and salary were extracted automatically.** I checked only a few hundred samples by hand, so some errors remain.
- Level comes from the title. If the title doesn't say, it comes from years: under 2 is Junior, 2 to under 4 is Mid, 4 or more is Senior. 12% of ads could not be placed.
- A skill being "mentioned" doesn't mean it is required. Ads written entirely in English may expect English without saying so.
- Companies that publish pay may differ from those that write "Negotiable". Figures mix gross and net, and USD is converted at 26,000 VND.

## Run it yourself

```bash
python3 research/make_charts.py   # redraw the 26 charts from data/, nothing to install
uv run research/analyze.py        # recompute data/ from the Excel file
```

The individual ads are in [xomjob-job-listings-2026-public.xlsx](./xomjob-job-listings-2026-public.xlsx) (10,352 rows, about 17 MB). Emails and phone numbers in the descriptions were masked automatically with [mask_contacts.py](./mask_contacts.py), so a few may remain. JD text belongs to the companies that posted it. If you want your ad removed, please open an issue.

The [data](./data) folder has the aggregate tables behind the charts.
