# Quick Reference Card - IPEDS WSCUC Analytics

## 📋 Project at a Glance

**Purpose**: Interview-winning Power BI dashboard for WSCUC Senior Data Manager position  
**Scope**: WSCUC institutions (CA, HI, Pacific territories), 10 years of IPEDS data  
**Key Metrics**: Enrollment trends, 150% graduation rates, peer comparisons  
**Estimated Time**: 7-13 hours total over 3-5 days

---

## 🗂️ File Structure

```
ipeds-wscuc-analytics/
├── 📄 README.md              # Main project documentation
├── 📄 PROJECT_SUMMARY.md     # Executive summary & execution plan
├── 📄 CHECKLIST.md           # Detailed progress tracker
├── 📄 verify_setup.py        # Environment verification script
├── 📄 requirements.txt       # Python dependencies
│
├── 📁 data/
│   ├── raw/                  # Downloaded IPEDS CSVs (gitignored)
│   └── processed/            # Star schema tables (4 CSV files)
│
├── 📁 notebooks/
│   ├── config.py             # Project configuration
│   ├── 01_download_ipeds.ipynb    # Data acquisition
│   ├── 02_clean_transform.ipynb   # ETL pipeline ⭐ START HERE
│   └── 03_validation_checks.ipynb # Data quality checks
│
├── 📁 powerbi/
│   └── IPEDS_Dashboard.pbix       # Power BI file (to create)
│
└── 📁 docs/
    ├── methodology.md             # Research methodology
    ├── powerbi_implementation.md  # DAX measures & setup
    ├── QUICKSTART.md             # 30-min setup guide ⭐
    ├── interview_prep.md         # Q&A preparation ⭐
    └── cover_letter_template.md  # WSCUC cover letter
```

---

## ⚡ Quick Commands

```bash
# Verify setup
python3 verify_setup.py

# Install dependencies
pip install -r requirements.txt

# Start Jupyter
jupyter notebook

# Run specific notebook
jupyter notebook notebooks/02_clean_transform.ipynb

# View project tree
tree -L 2 -I '__pycache__|.git'
```

---

## 🎯 Critical Files (Must Know)

| File | What It Does | Read This... |
|------|--------------|--------------|
| **PROJECT_SUMMARY.md** | Master execution plan | Before starting work |
| **CHECKLIST.md** | Progress tracker | While building project |
| **docs/QUICKSTART.md** | 30-min setup guide | To get started fast |
| **docs/methodology.md** | Full methodology | Before interview |
| **docs/interview_prep.md** | 40+ Q&A scenarios | Before interview |
| **docs/powerbi_implementation.md** | All DAX measures | While building dashboard |
| **notebooks/config.py** | WSCUC states, years, settings | When customizing scope |

---

## 📊 Data Model (Star Schema)

```
Dimensions:
  DimInstitution → unitid, name, state, sector, level
  DimYear → year

Facts:
  FactEnrollment → unitid, year, enrollment_total
  FactGradRate → unitid, year, grad_rate_150, cohort_size

Relationships:
  DimInstitution (1) → (∞) FactEnrollment
  DimInstitution (1) → (∞) FactGradRate
  DimYear (1) → (∞) FactEnrollment
  DimYear (1) → (∞) FactGradRate
```

---

## 🔢 Essential DAX Measures

```dax
Total Enrollment = SUM(FactEnrollment[enrollment_total])

Avg Grad Rate (150%) = AVERAGE(FactGradRate[grad_rate_150])

Enrollment YoY % = 
VAR CurrentYear = MAX(DimYear[year])
VAR PrevYear = CurrentYear - 1
VAR CurrentVal = CALCULATE([Total Enrollment], DimYear[year] = CurrentYear)
VAR PrevVal = CALCULATE([Total Enrollment], DimYear[year] = PrevYear)
RETURN DIVIDE(CurrentVal - PrevVal, PrevVal, BLANK())

State Avg Enrollment = 
CALCULATE([Total Enrollment], ALLEXCEPT(DimInstitution, DimInstitution[state]))
```

*See docs/powerbi_implementation.md for 10 more measures*

---

## 🎨 Dashboard Pages

### Page 1: National Trends
- KPI cards: Total Enrollment, Avg Grad Rate
- Line charts: Enrollment & Grad Rate over time
- Slicers: Year, State, Sector, Institution

### Page 2: Peer Comparison
- Bar charts: Top 20 by enrollment & grad rate
- Scatter plot: Enrollment vs Grad Rate (colored by sector)
- Benchmark lines

### Page 3: Methodology & Notes
- Data sources
- Metric definitions  
- Known limitations
- Comparison cautions

---

## 📝 Interview Key Messages

**When asked about this project:**

1. **Methodological Rigor**  
   "I built a star schema with documented assumptions and limitations—critical for institutional research."

2. **WSCUC Relevance**  
   "I focused on WSCUC institutions to understand the regional context and included peer benchmarking."

3. **Reproducibility**  
   "The entire pipeline is automated and version-controlled, so it can be refreshed annually."

4. **Stakeholder Focus**  
   "I designed a methodology page because transparency builds trust with member institutions."

**Why WSCUC?**  
"I'm drawn to WSCUC because it combines data integrity, student success, and institutional improvement. Accreditation is fundamentally about helping institutions serve students better, and data plays a critical role in that."

---

## 🚀 3-Day Execution Plan

### Day 1 (2-3 hours)
- [ ] Read PROJECT_SUMMARY.md
- [ ] Download/generate IPEDS data
- [ ] Run notebooks 02 & 03
- [ ] Verify 4 CSV files created

### Day 2 (2-3 hours)
- [ ] Load data into Power BI
- [ ] Create relationships
- [ ] Build 5 DAX measures
- [ ] Create Page 1 (National Trends)

### Day 3 (2-3 hours)
- [ ] Build Pages 2 & 3
- [ ] Polish visuals
- [ ] Export to PDF
- [ ] Update resume & write cover letter

**Result**: Submittable application with portfolio piece

---

## 🎓 WSCUC Job Requirements Alignment

| Requirement | How This Project Demonstrates It |
|-------------|----------------------------------|
| **SPSS/SAS experience** | Resume highlights, interview prep ready |
| **Higher ed data** | IPEDS expertise, WSCUC-specific scope |
| **Power BI** | Full dashboard with star schema & DAX |
| **Statistical analysis** | Longitudinal trends, peer benchmarking |
| **Documentation** | Comprehensive methodology & assumptions |
| **Communication** | Methodology page for non-technical users |
| **Remote work** | GitHub, reproducible pipeline, self-directed |

---

## ⚠️ Common Pitfalls to Avoid

1. ❌ **Over-engineering** → Keep it clean and documented
2. ❌ **Skipping methodology** → Document assumptions explicitly
3. ❌ **Ignoring limitations** → Acknowledge IPEDS grad rate gaps
4. ❌ **Complex DAX without explanation** → Know every measure cold
5. ❌ **Ugly visuals** → Professional formatting matters

---

## ✅ Project Readiness Checklist

Before calling it "done":

- [ ] Notebooks run without errors
- [ ] Power BI loads and slicers work
- [ ] Can explain project in 2 minutes
- [ ] Can demo dashboard in 5 minutes
- [ ] Methodology document is clear
- [ ] GitHub repository is public
- [ ] Resume mentions this project
- [ ] Cover letter is customized

---

## 📚 Essential Resources

**IPEDS**  
https://nces.ed.gov/ipeds/datacenter/

**WSCUC**  
https://www.wscuc.org/institutions

**Power BI Docs**  
https://docs.microsoft.com/power-bi/

**DAX Guide**  
https://dax.guide/

**This Project**  
https://github.com/sanjaykshetri/ipeds-wscuc-analytics

---

## 💪 Confidence Boosters

1. ✅ **You've done the work** - You have a working prototype
2. ✅ **You understand the context** - WSCUC-specific, mission-aligned
3. ✅ **You've documented everything** - Shows collaboration skills
4. ✅ **You're thinking like a researcher** - Methodology matters
5. ✅ **You belong here** - Your background is exactly what they need

---

## 🎯 Next Action

**Right Now:** Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)  
**Then:** Follow [QUICKSTART.md](docs/QUICKSTART.md) to build your dashboard  
**Finally:** Use [CHECKLIST.md](CHECKLIST.md) to track progress

---

**"This person can do the job on day 1."**  
*That's the message. Now go prove it.*

---

*Created: December 18, 2025*  
*Purpose: Land the WSCUC interview*  
*Timeline: 3-5 days (7-13 hours)*

🚀 **Let's go!**
