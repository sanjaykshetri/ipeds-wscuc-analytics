# IPEDS WSCUC Analytics - Project Checklist

## Progress Tracker

Use this checklist to track your progress from setup to submission.

---

## Phase 1: Project Setup ✅

- [x] Project structure created
- [x] README.md completed
- [x] Documentation files created
- [x] Python dependencies installed
- [x] Verification script passes

**Status**: COMPLETE  
**Time Spent**: ~30 minutes  
**Date Completed**: December 18, 2025

---

## Phase 2: Data Acquisition ⏳

### Option A: Sample Data (Fast)
- [ ] Open `notebooks/02_clean_transform.ipynb`
- [ ] Run sample data generation cells
- [ ] Verify output files created in `data/processed/`

**OR**

### Option B: Real IPEDS Data (Recommended)
- [ ] Visit IPEDS Data Center: https://nces.ed.gov/ipeds/datacenter/
- [ ] Download Institutional Characteristics (HD) - latest year
- [ ] Download Fall Enrollment (EF) - last 10 years
- [ ] Download Graduation Rates (GR) - last 10 years
- [ ] Filter for CA, HI, Pacific territories
- [ ] Save files to `data/raw/` directory
- [ ] Document file names and dates in a note

**Target**: 1-2 hours  
**Date Started**: ___________  
**Date Completed**: ___________

---

## Phase 3: Data Pipeline ⏳

### Notebook 1: Download (if using automated method)
- [ ] Open `notebooks/01_download_ipeds.ipynb`
- [ ] Configure IPEDS URLs (if needed)
- [ ] Run all cells
- [ ] Verify downloads in `data/raw/`

### Notebook 2: Clean & Transform
- [ ] Open `notebooks/02_clean_transform.ipynb`
- [ ] Review configuration in `config.py`
- [ ] Run all cells
- [ ] Verify outputs:
  - [ ] `DimInstitution.csv` created
  - [ ] `DimYear.csv` created
  - [ ] `FactEnrollment.csv` created
  - [ ] `FactGradRate.csv` created
- [ ] Check file sizes (should not be empty)

### Notebook 3: Validation
- [ ] Open `notebooks/03_validation_checks.ipynb`
- [ ] Run all cells
- [ ] Review validation report
- [ ] Document any data quality issues found

**Target**: 1 hour  
**Date Started**: ___________  
**Date Completed**: ___________

---

## Phase 4: Power BI Dashboard ⏳

### Setup
- [ ] Open Power BI Desktop
- [ ] Create new blank report
- [ ] Save as `powerbi/IPEDS_Dashboard.pbix`

### Data Loading
- [ ] Get Data → Text/CSV
- [ ] Load `DimInstitution.csv`
- [ ] Load `DimYear.csv`
- [ ] Load `FactEnrollment.csv`
- [ ] Load `FactGradRate.csv`
- [ ] Configure data types in Power Query
- [ ] Close & Apply

### Data Modeling
- [ ] Switch to Model View
- [ ] Create relationship: `DimInstitution[unitid]` → `FactEnrollment[unitid]`
- [ ] Create relationship: `DimInstitution[unitid]` → `FactGradRate[unitid]`
- [ ] Create relationship: `DimYear[year]` → `FactEnrollment[year]`
- [ ] Create relationship: `DimYear[year]` → `FactGradRate[year]`
- [ ] Verify all relationships are 1:Many, Single direction

### DAX Measures (Basic)
- [ ] Create: `Total Enrollment`
- [ ] Create: `Avg Grad Rate (150%)`
- [ ] Test both measures (should show values, not blank)

### DAX Measures (Advanced)
- [ ] Create: `Enrollment YoY %`
- [ ] Create: `Grad Rate YoY Δ`
- [ ] Create: `State Avg Enrollment`
- [ ] Create: `Sector Avg Grad Rate`

### Page 1: National Trends
- [ ] Add KPI card: Total Enrollment
- [ ] Add KPI card: Avg Grad Rate (150%)
- [ ] Add line chart: Enrollment over time
- [ ] Add line chart: Grad Rate over time
- [ ] Add slicer: Year (range slider)
- [ ] Add slicer: State (dropdown)
- [ ] Add slicer: Sector (list)
- [ ] Test: Verify slicers filter all visuals

### Page 2: Peer Comparison (Optional but recommended)
- [ ] Add bar chart: Top 20 institutions by enrollment
- [ ] Add bar chart: Top 20 institutions by grad rate
- [ ] Add scatter plot: Enrollment vs Grad Rate
- [ ] Color scatter plot by sector
- [ ] Add reference lines for averages

### Page 3: Methodology & Notes
- [ ] Add text box: Data Sources
- [ ] Add text box: Metric Definitions
- [ ] Add text box: Known Limitations
- [ ] Add text box: Comparison Cautions
- [ ] Format for readability

### Formatting & Polish
- [ ] Apply consistent color scheme
- [ ] Format numbers (enrollment: #,##0; grad rate: 0.0%)
- [ ] Add titles to all visuals
- [ ] Configure tooltips
- [ ] Add your name/title to header
- [ ] Add "Last Updated" date

### Testing
- [ ] Test all slicers
- [ ] Verify measures calculate correctly
- [ ] Check for errors or blank visuals
- [ ] Export to PDF (File → Export → PDF)
- [ ] Take screenshots for portfolio

**Target**: 2-3 hours (MVP), 4-5 hours (full)  
**Date Started**: ___________  
**Date Completed**: ___________

---

## Phase 5: Application Materials ⏳

### Resume
- [ ] Add "IPEDS WSCUC Analytics Dashboard" to Projects section
- [ ] Highlight: Python, Power BI, SPSS, Institutional Research
- [ ] Quantify: "Analyzed 10 years of data for 500+ institutions"
- [ ] Update skills section to emphasize SPSS, SAS, Power BI
- [ ] Proofread 3 times
- [ ] Export to PDF

### Cover Letter
- [ ] Use template from `docs/cover_letter_template.md`
- [ ] Add your contact information
- [ ] Customize for specific WSCUC posting (if available)
- [ ] Reference your IPEDS dashboard project
- [ ] Proofread 3 times
- [ ] Have someone else review
- [ ] Export to PDF
- [ ] Name file: `Chhetri_Sanjay_CoverLetter_WSCUC.pdf`

### Portfolio
- [ ] Export Power BI dashboard to PDF
- [ ] Create 1-page project summary with screenshots
- [ ] Include link to GitHub repo
- [ ] Optional: Create LinkedIn post about project

### GitHub Repository
- [ ] Commit all files
- [ ] Write clear commit messages
- [ ] Push to GitHub
- [ ] Make repository public
- [ ] Add topics/tags: `power-bi`, `ipeds`, `higher-education`, `python`
- [ ] Verify README displays correctly
- [ ] Test: Clone repo fresh and verify notebooks run

**Target**: 1-2 hours  
**Date Started**: ___________  
**Date Completed**: ___________

---

## Phase 6: Interview Preparation ⏳

### Study Materials
- [ ] Read `docs/interview_prep.md` thoroughly
- [ ] Review `docs/methodology.md` (know your methodology cold)
- [ ] Study `docs/powerbi_implementation.md` (understand every DAX measure)
- [ ] Research WSCUC website and recent publications

### Practice Questions
- [ ] Practice Q1-Q7 (Core Competency) out loud
- [ ] Practice Q8-Q10 (Behavioral - STAR method)
- [ ] Practice Q11-Q12 (Scenario-based)
- [ ] Record yourself answering 3 questions, review

### Dashboard Demo
- [ ] Prepare 5-minute walkthrough
- [ ] Practice demo 3 times
- [ ] Time yourself (stay under 5 minutes)
- [ ] Prepare 1-2 "interesting insights" from the data

### Questions for Them
- [ ] Prepare 5 thoughtful questions to ask interviewer
- [ ] Research: recent WSCUC initiatives or challenges
- [ ] Prepare follow-up questions based on job posting

### Final Prep
- [ ] Print resume, cover letter, portfolio (3 copies)
- [ ] Test technology if virtual interview
- [ ] Prepare clean, professional background
- [ ] Choose professional outfit
- [ ] Get good sleep night before

**Target**: 3-4 hours  
**Date Started**: ___________  
**Date Completed**: ___________

---

## Phase 7: Submission & Follow-Up ⏳

### Application Submission
- [ ] Submit application via WSCUC portal/email
- [ ] Include: Resume, Cover Letter, Portfolio link (optional)
- [ ] Save confirmation email/screenshot
- [ ] Note submission date: ___________

### Post-Submission
- [ ] Add application to tracking spreadsheet
- [ ] Set reminder to follow up (7-10 days)
- [ ] Connect with WSCUC staff on LinkedIn (optional)
- [ ] Continue refining dashboard based on feedback

### Interview Scheduled
- [ ] Confirm date, time, format (virtual/in-person)
- [ ] Research interviewers on LinkedIn
- [ ] Re-read job posting and notes
- [ ] Review interview prep guide day before
- [ ] Send calendar invite to yourself with prep checklist

### Post-Interview
- [ ] Send thank-you email within 24 hours
- [ ] Reference specific discussion points
- [ ] Reiterate key strengths
- [ ] Provide GitHub link if not already shared
- [ ] Note any follow-up items promised

**Target**: Ongoing  
**Submission Date**: ___________  
**Interview Date**: ___________

---

## Success Metrics

### Project Completion
- [ ] All notebooks run without errors
- [ ] Power BI dashboard fully functional
- [ ] All documentation complete
- [ ] GitHub repository public and polished
- [ ] Application materials submitted

### Interview Readiness
- [ ] Can explain project in 2 minutes
- [ ] Can demo dashboard in 5 minutes
- [ ] Can answer "Why WSCUC?" confidently
- [ ] Can explain every DAX measure in dashboard
- [ ] Have 5 thoughtful questions prepared

### Portfolio Quality
- [ ] Dashboard looks professional (not cluttered)
- [ ] Methodology page is clear and thorough
- [ ] GitHub README is informative
- [ ] No spelling/grammar errors anywhere
- [ ] Project demonstrates end-to-end skills

---

## Notes & Reflections

### Challenges Encountered
_(Document any issues you solved - great interview material!)_

- Issue: ___________________________________________
  Solution: _________________________________________

- Issue: ___________________________________________
  Solution: _________________________________________

### Insights from Data
_(Note interesting findings to discuss in interview)_

1. _________________________________________________
2. _________________________________________________
3. _________________________________________________

### Questions to Research
_(Things you want to learn more about)_

- [ ] ________________________________________________
- [ ] ________________________________________________
- [ ] ________________________________________________

---

## Timeline Summary

| Phase | Estimated Time | Actual Time | Status |
|-------|---------------|-------------|--------|
| 1. Setup | 30 min | ✅ Complete | ✅ |
| 2. Data Acquisition | 1-2 hours | | ⏳ |
| 3. Data Pipeline | 1 hour | | ⏳ |
| 4. Power BI Dashboard | 2-5 hours | | ⏳ |
| 5. Application Materials | 1-2 hours | | ⏳ |
| 6. Interview Prep | 3-4 hours | | ⏳ |
| 7. Submission | Ongoing | | ⏳ |
| **TOTAL** | **9-15 hours** | | |

---

## Final Checklist (Before Submission)

- [ ] Run `verify_setup.py` - all checks pass
- [ ] All notebooks execute without errors
- [ ] Power BI dashboard opens and refreshes successfully
- [ ] Resume mentions this project
- [ ] Cover letter is customized and proofread
- [ ] GitHub repository is public
- [ ] No sensitive information in public files
- [ ] Portfolio screenshots look professional
- [ ] Can explain project confidently in 2-5 minutes
- [ ] Ready to answer "Why WSCUC?" question

---

**Status**: 
- ✅ = Complete
- ⏳ = In Progress  
- ⏸️ = Paused
- ❌ = Blocked/Issue

**Current Phase**: Setup Complete → Ready for Data Acquisition

**Next Action**: Choose data acquisition method (Option A or B) and begin Phase 2

---

*You've got the structure. Now execute step by step. You've got this! 🚀*

*Last Updated: December 18, 2025*
