# Interview Preparation Guide - WSCUC Senior Data Manager Role

## Overview

This guide prepares you for behavioral, technical, and scenario-based questions for the **Senior Data Manager and Analyst** position at WSCUC.

---

## Part 1: Core Competency Questions

### Data Analysis & Statistical Methods

**Q1: How do you ensure data accuracy and integrity when working with large datasets?**

**Strong Answer:**
"I validate data at multiple stages of the pipeline. First, I verify data at the source—checking IPEDS documentation to understand collection methods and known issues. Second, I perform consistency checks after merging datasets, looking for duplicate records and unexpected nulls. Third, I run sanity checks on distributions—flagging outliers or year-over-year changes that exceed reasonable thresholds, like 50% enrollment swings. Finally, I document all exclusions and anomalies in a methodology note so stakeholders understand what the data can and cannot say."

**Why This Works:**
- Shows systematic approach
- References specific tools (IPEDS)
- Mentions documentation (critical for institutional research)
- Demonstrates awareness of limitations

---

**Q2: Walk me through your experience with SPSS, SAS, and Python. Which do you use for what?**

**Strong Answer:**
"I've used SPSS extensively for inferential statistics in academic research—t-tests, ANOVA, chi-square tests, and regression models. It's my go-to for hypothesis testing and generating publication-ready outputs.

I have working experience with SAS, particularly PROC SQL for data manipulation and merging large datasets. I can translate workflows between SAS and other tools quickly.

For Python, I use pandas for ETL pipelines—cleaning, transforming, and reshaping data for analysis. It's ideal for reproducible workflows, especially when working with IPEDS or multi-year datasets. I also use NumPy for numerical calculations and matplotlib/seaborn for exploratory visualizations.

For this role, I'd likely use Python for data pipelines, SPSS for specific statistical analyses, and Power BI for stakeholder reporting—but I'm comfortable adapting to whatever WSCUC's existing workflows require."

**Why This Works:**
- Shows proficiency with all three tools
- Demonstrates understanding of when to use each
- Mentions adaptability to existing workflows
- Connects tools to job requirements

---

**Q3: How do you handle missing data in higher education datasets?**

**Strong Answer:**
"It depends on the context. For institutional research, I rarely impute missing values because it can mislead stakeholders. Instead, I:

1. **Document the missingness**: Is it structural (e.g., graduation rates suppressed for small cohorts) or random?
2. **Preserve it as blank/null**: In dashboards, I show missing data as blank rather than zero, which could be misinterpreted
3. **Communicate impact**: In methodology notes, I explain how missingness affects comparisons—for example, institutions with small cohorts won't appear in graduation rate benchmarks
4. **Use sensitivity analysis**: If missingness is significant, I'll show how results change under different assumptions

The key is transparency—stakeholders need to know what's missing and why."

**Why This Works:**
- Shows methodological sophistication
- Emphasizes communication (critical for this role)
- Mentions specific IPEDS context (suppression rules)
- Demonstrates stakeholder awareness

---

### Power BI & Dashboard Development

**Q4: Describe your approach to building a Power BI dashboard from scratch.**

**Strong Answer:**
"I follow a structured process:

1. **Understand the audience**: Who will use this? What decisions will it inform? For accreditation work, I know stakeholders need trend analysis and peer comparisons.

2. **Design the data model**: I build star schemas with fact and dimension tables—clean, normalized, and optimized for DAX calculations. For IPEDS data, that means DimInstitution, DimYear, and fact tables for enrollment and graduation rates.

3. **Create core measures**: I start with basic DAX measures like Total Enrollment and Average Grad Rate, then build time-intelligence measures for year-over-year changes.

4. **Prototype visuals**: I sketch layouts on paper first, focusing on KPIs, trend lines, and peer comparisons. I avoid clutter—every visual should answer a specific question.

5. **Test and iterate**: I validate measures against known values, test filters and slicers, and have colleagues review for clarity.

6. **Document methodology**: I always include a methodology page explaining data sources, definitions, and limitations. This builds trust.

For this role, I'd add a seventh step: collaborate with WSCUC staff to ensure the dashboard aligns with accreditation standards and member institution needs."

**Why This Works:**
- Demonstrates end-to-end thinking
- Shows technical depth (star schema, DAX)
- Emphasizes stakeholder focus
- Mentions documentation (critical for WSCUC)

---

**Q5: What's the difference between a calculated column and a measure in Power BI? When do you use each?**

**Strong Answer:**
"A calculated column is computed row-by-row and stored in the data model. It's evaluated once at data refresh and takes up memory. I use calculated columns for static classifications or attributes—like categorizing institutions as '2-year' or '4-year' based on IPEDS level codes.

A measure is computed dynamically based on filter context. It's not stored, so it's more memory-efficient and responds to slicers and filters. I use measures for aggregations like Total Enrollment, Average Grad Rate, or year-over-year changes—anything that needs to recalculate based on user selections.

For example, in my IPEDS dashboard, I'd use a calculated column for institution sector labels, but a measure for calculating state averages that update when users filter by year."

**Why This Works:**
- Shows technical precision
- Provides clear use cases
- Demonstrates understanding of performance implications
- Uses relevant examples

---

### Institutional Research & Higher Education Context

**Q6: Why are IPEDS graduation rates limited, and how would you communicate that to a non-technical audience?**

**Strong Answer:**
"IPEDS graduation rates track first-time, full-time students who complete at the same institution within 150% of normal time—6 years for a bachelor's degree. This misses three important groups:

1. **Transfer students**: If a student transfers and completes elsewhere, IPEDS counts them as a non-completion.
2. **Part-time students**: They're excluded from the cohort entirely, even though many community college students attend part-time.
3. **Stop-outs**: Students who take a break and return after 6 years aren't counted.

So the graduation rate is a useful benchmark, but it underestimates true completion—especially at community colleges and institutions serving adult learners.

When presenting this, I'd say: 'This metric shows how well institutions support students who start full-time and stay on a traditional timeline. But it doesn't capture the full picture, especially for institutions with high transfer rates or non-traditional students. That's why we also look at enrollment trends and peer comparisons.'

I'd pair this with visuals—maybe a footnote on dashboards or a methodology page explaining the limitations."

**Why This Works:**
- Shows deep understanding of IPEDS
- Demonstrates ability to translate technical concepts
- Acknowledges limitations honestly
- Provides a communication strategy

---

**Q7: How would you approach analyzing trends for WSCUC member institutions?**

**Strong Answer:**
"I'd start by defining the scope—WSCUC primarily covers California, Hawaii, and Pacific territories, with a mix of 2-year and 4-year institutions. My approach would be:

1. **Segment institutions thoughtfully**: Don't compare 2-year and 4-year institutions directly—they serve different missions. I'd create peer groups by sector, size, and state.

2. **Use longitudinal data**: Look at 5-10 years of trends to identify patterns—enrollment growth, shifts in completion rates, or emerging disparities.

3. **Benchmark appropriately**: Compare institutions to state averages, sector averages, or similar-size peers—not to the entire WSCUC region.

4. **Contextualize findings**: California's demographics, cost of living, and policy environment (like AB 705 or free community college) affect trends. I'd incorporate external context where relevant.

5. **Highlight actionable insights**: Focus on trends that WSCUC can act on—like identifying institutions with declining grad rates or enrollment challenges that may signal need for support.

I'd also collaborate with WSCUC staff to understand which metrics matter most for accreditation reviews and institutional support."

**Why This Works:**
- Shows regional knowledge (WSCUC geography)
- Demonstrates institutional research best practices
- Mentions policy context (AB 705, free community college)
- Emphasizes actionable insights

---

## Part 2: Behavioral Questions (STAR Method)

### Leadership & Initiative

**Q8: Tell me about a time you identified a data quality issue that others had missed.**

**STAR Answer:**
- **Situation**: "While conducting enrollment analysis for my school district, I noticed that fall enrollment numbers appeared unusually stable year-over-year—almost identical, which seemed unlikely."
- **Task**: "I needed to determine if this was real stability or a data error, and ensure our reporting was accurate."
- **Action**: "I traced the data back to the source system and discovered that the previous year's data had been copied forward due to a system migration issue. I flagged this to leadership, reprocessed the data from the correct source, and implemented a validation check—comparing year-over-year changes and flagging any below a 0.5% threshold for review."
- **Result**: "We corrected the reports before they were shared with the school board, avoiding a credibility issue. The validation check became part of our standard QA process and caught two similar issues in subsequent years."

---

**Q9: Describe a situation where you had to explain a complex statistical concept to a non-technical audience.**

**STAR Answer:**
- **Situation**: "I was presenting research findings on student performance to administrators who had limited statistical background."
- **Task**: "I needed to explain the concept of effect size and why a 'statistically significant' result wasn't necessarily meaningful in practice."
- **Action**: "I used a visual analogy: 'Statistical significance tells us the difference is real, not due to chance—like confirming the floor is slightly tilted. Effect size tells us how much it matters—is it tilted 1 degree or 45 degrees?' I then showed practical examples with real student data, comparing small vs. large effect sizes."
- **Result**: "Administrators understood the distinction and asked better questions about practical implications. They started requesting effect sizes in future reports, not just p-values."

---

**Q10: Tell me about a time you had to manage competing priorities or tight deadlines.**

**STAR Answer:**
- **Situation**: "While working on my capstone project, I had concurrent deadlines for three deliverables: a research paper, a presentation, and a final code submission."
- **Task**: "I needed to deliver high-quality work on all three without sacrificing standards."
- **Action**: "I broke each deliverable into smaller tasks with sub-deadlines, prioritized based on dependencies (e.g., analysis had to finish before writing), and used version control to track progress. I communicated proactively with my advisor when I identified potential bottlenecks and adjusted timelines accordingly. I also automated repetitive tasks—like data cleaning pipelines—to free up time for interpretation and writing."
- **Result**: "I submitted all three deliverables on time, received excellent feedback, and the project was selected for presentation at a student research symposium."

---

## Part 3: Scenario-Based Questions

**Q11: A WSCUC member institution questions your analysis of their graduation rate, claiming your numbers don't match their internal data. How do you respond?**

**Strong Answer:**
"First, I'd thank them for flagging the discrepancy—this is an opportunity to improve data quality, not a confrontation.

Then I'd systematically investigate:

1. **Verify the metric definition**: Are we both using the IPEDS 150% graduation rate, or are they using an internal calculation that includes transfers?
2. **Check the cohort year**: Graduation rates are backward-looking—are we comparing the same starting cohort?
3. **Review data sources**: Am I pulling from the correct IPEDS file? Could there have been a revision after initial submission?
4. **Compare side-by-side**: I'd ask them to share their calculation methodology and data so we can identify where the definitions diverge.

If the issue is a difference in methodology, I'd document both approaches and explain in reports that IPEDS data may differ from internal figures due to federal reporting requirements.

If it's an error on our end, I'd correct it immediately, notify other affected institutions, and update our QA process to prevent recurrence.

Throughout, I'd maintain open communication—institutional trust is essential for WSCUC's work."

**Why This Works:**
- Non-defensive approach
- Systematic problem-solving
- Acknowledges possibility of error
- Emphasizes relationship maintenance

---

**Q12: You're asked to create a dashboard comparing WSCUC institutions to a national benchmark, but the data has significant gaps. What do you do?**

**Strong Answer:**
"I'd approach this in stages:

1. **Assess the gaps**: How many institutions have missing data? Is it systematic (e.g., only small institutions) or random? If more than 20% is missing, the comparison may not be valid.

2. **Communicate limitations upfront**: I'd tell stakeholders that gaps exist and explain the potential for bias—e.g., if only large institutions have complete data, the comparison favors them.

3. **Offer alternatives**:
   - Use a complete-case analysis (only institutions with full data), clearly noting the reduced sample
   - Show national benchmarks with caveats—'This represents institutions with complete reporting'
   - Use sensitivity analysis—'Here's the range if we assume missing values are best-case vs. worst-case'

4. **Recommend long-term solutions**: Work with institutions to improve data completeness for future reports, or identify alternative data sources (e.g., College Scorecard).

5. **Document everything**: The methodology page would explicitly state sample sizes, exclusions, and why comparisons should be interpreted cautiously.

I'd never present an incomplete analysis as definitive—that erodes trust."

**Why This Works:**
- Shows analytical judgment
- Emphasizes transparency
- Provides multiple solutions
- Demonstrates long-term thinking

---

## Part 4: Questions to Ask Them

**At the end of the interview, ask thoughtful questions that demonstrate your understanding of the role:**

1. **"How does WSCUC currently use IPEDS data in accreditation reviews, and are there additional metrics you'd like to incorporate?"**
   - Shows you understand the mission
   - Signals interest in improvement

2. **"What's the team's current tech stack for data analysis and reporting? Are there tools you're hoping to adopt or expand?"**
   - Practical question
   - Shows you're thinking about integration

3. **"Can you describe a recent data project that had significant impact on member institutions? What made it successful?"**
   - Demonstrates interest in impact
   - Gives you insight into what success looks like

4. **"How does WSCUC balance transparency in reporting with protecting institutional privacy or handling sensitive data?"**
   - Shows awareness of ethical considerations
   - Relevant to higher ed context

5. **"What are the biggest data challenges WSCUC faces in the next 2-3 years?"**
   - Forward-looking
   - Shows you're thinking strategically

---

## Part 5: Final Preparation Checklist

### Before the Interview
- [ ] Review WSCUC's website and recent publications
- [ ] Prepare your IPEDS dashboard demo (5-minute walkthrough)
- [ ] Have printed copies of your resume, cover letter, and portfolio
- [ ] Research recent higher ed trends (enrollment decline, college affordability)
- [ ] Prepare 2-3 questions for each interviewer

### During the Interview
- [ ] Take notes on questions and their concerns
- [ ] Reference your IPEDS project naturally (don't over-sell)
- [ ] Listen carefully and tailor answers to their priorities
- [ ] Ask for clarification if a question is unclear
- [ ] Express genuine interest in WSCUC's mission

### After the Interview
- [ ] Send thank-you email within 24 hours
- [ ] Reference specific discussion points from the interview
- [ ] Reiterate key strengths aligned with their needs
- [ ] Provide your GitHub link to the IPEDS project

---

## Key Talking Points to Memorize

1. **"I prioritize transparency in methodology—stakeholders need to trust the data."**
2. **"IPEDS data is powerful but has limitations, especially for transfer students and part-time learners."**
3. **"I build reproducible pipelines so analyses can be updated annually without starting from scratch."**
4. **"My approach is: validate at every stage, document everything, and communicate limitations clearly."**
5. **"I'm excited about WSCUC's mission because data should empower institutions, not just measure them."**

---

## The "Why WSCUC?" Answer

**Practice this until it's natural:**

"I'm drawn to WSCUC because it sits at the intersection of three things I care about: **data integrity, student success, and institutional improvement**. Accreditation is fundamentally about helping institutions serve students better, and data plays a critical role in that. I'm motivated by work where accuracy matters, where methodology is scrutinized, and where analyses directly inform high-stakes decisions. WSCUC's commitment to evidence-based accreditation and continuous improvement aligns perfectly with my professional values—and after building my IPEDS dashboard, I'm even more convinced that this is where I want to contribute."

---

**You are ready. Walk in confident, grounded, and prepared.**

*This is your job. Go get it.*

*Last Updated: December 18, 2025*
