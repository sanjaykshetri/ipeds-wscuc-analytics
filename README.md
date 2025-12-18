# IPEDS WSCUC Analytics Dashboard

**IPEDS Institutional Trends Dashboard: Enrollment, Completion, and Outcomes**

A professional-grade Power BI dashboard analyzing IPEDS data for WSCUC (WASC Senior College and University Commission) member institutions. Built with a clean data model, documented methodology, and reproducible ETL pipeline.

## 🎯 Project Overview

This project demonstrates institutional research best practices by analyzing enrollment trends, graduation rates, and completion outcomes for higher education institutions in the WSCUC accreditation region (primarily California, Hawaii, and Pacific territories).

**Key Metrics:**
- Total Enrollment (undergraduate + graduate)
- 150% Graduation Rate (completion within 6 years for 4-year institutions)
- Year-over-year trends and peer comparisons
- State and sector benchmarking

## 📊 Deliverables

1. **Power BI Dashboard** (`powerbi/IPEDS_Dashboard.pbix`)
   - National trends page
   - Peer comparison page
   - Methodology & limitations page

2. **Clean Data Model** (`data/processed/`)
   - Star schema optimized for Power BI
   - Fact tables: Enrollment, Graduation Rates
   - Dimensions: Institution, Year

3. **Methodology Documentation** (`docs/methodology.md`)
   - Data sources and definitions
   - ETL process and assumptions
   - Known limitations and cautions

4. **Reproducible Pipeline** (Jupyter notebooks)
   - Automated IPEDS data download
   - Data cleaning and transformation
   - Validation checks

## 🏗️ Data Model (Star Schema)

### Dimensions
- **DimInstitution**: `unitid`, `institution_name`, `state`, `sector`, `level`, `carnegie`, `control`
- **DimYear**: `year`

### Facts
- **FactEnrollment**: `unitid`, `year`, `enrollment_total`, `ug_enrollment`, `grad_enrollment`
- **FactGradRate**: `unitid`, `year`, `grad_rate_150`, `cohort_size`

### Relationships
```
DimInstitution (1) → (*) FactEnrollment (unitid)
DimInstitution (1) → (*) FactGradRate (unitid)
DimYear (1) → (*) FactEnrollment (year)
DimYear (1) → (*) FactGradRate (year)
```

## 🔄 Data Refresh Steps

### Prerequisites
```bash
# Install dependencies
pip install -r requirements.txt
```

### Step 1: Download IPEDS Data
```bash
# Run notebook 1 to download latest IPEDS data
jupyter notebook notebooks/01_download_ipeds.ipynb
```
Downloads from IPEDS Data Center:
- Fall Enrollment (EF)
- Graduation Rates (GR)
- Institutional Characteristics (IC/HD)

### Step 2: Clean & Transform
```bash
# Run notebook 2 to clean and transform data
jupyter notebook notebooks/02_clean_transform.ipynb
```
Outputs:
- `data/processed/DimInstitution.csv`
- `data/processed/DimYear.csv`
- `data/processed/FactEnrollment.csv`
- `data/processed/FactGradRate.csv`

### Step 3: Validate Data Quality
```bash
# Run notebook 3 to perform validation checks
jupyter notebook notebooks/03_validation_checks.ipynb
```
Checks for:
- Missing values
- Duplicate records
- Year-over-year consistency
- WSCUC institution coverage

### Step 4: Refresh Power BI
1. Open `powerbi/IPEDS_Dashboard.pbix`
2. Click **Home → Refresh**
3. Power Query automatically loads updated CSVs
4. Review data validation page for any issues

## 📋 Key Assumptions

1. **Scope**: WSCUC accreditation region (CA, HI, Pacific territories)
2. **Institution Types**: Both 2-year and 4-year institutions
3. **Time Period**: Last 10 years of available IPEDS data
4. **Graduation Rate**: 150% time (6 years for bachelor's, 3 years for associate's)
5. **Enrollment**: Fall headcount (total, not FTE)
6. **Exclusions**: Institutions with <50 students excluded from benchmarking
7. **Missing Data**: Shown as blank (not zero or imputed)

## 🎨 Dashboard Pages

### Page 1: National Trends
- KPI cards: Total Enrollment, Avg Grad Rate
- Line charts: Enrollment over time, Grad Rate trends
- Slicers: Year range, State, Sector, Level, Institution

### Page 2: Peer Comparison
- Top N enrollment by institution
- Top N graduation rates
- Scatter plot: Enrollment vs Grad Rate (colored by sector)
- Benchmark lines: State average, Sector average

### Page 3: Methodology & Notes
- Data source documentation
- Metric definitions
- Suppression rules
- Comparison cautions
- Known limitations

## 🔍 DAX Measures Included

- `Total Enrollment`
- `Avg Grad Rate (150%)`
- `Enrollment YoY %`
- `Grad Rate YoY Δ`
- `State Avg Enrollment`
- `Sector Avg Grad Rate`

## 📁 Project Structure

```
ipeds-wscuc-analytics/
├─ data/
│  ├─ raw/              # Downloaded IPEDS CSVs (gitignored)
│  └─ processed/        # Cleaned star schema tables
├─ notebooks/
│  ├─ 01_download_ipeds.ipynb
│  ├─ 02_clean_transform.ipynb
│  └─ 03_validation_checks.ipynb
├─ powerbi/
│  └─ IPEDS_Dashboard.pbix
├─ docs/
│  └─ methodology.md
├─ requirements.txt
└─ README.md
```

## 🛠️ Technologies

- **Python**: pandas, requests, openpyxl
- **Power BI**: Desktop (data modeling, DAX, visualizations)
- **IPEDS Data Center**: Primary data source
- **Jupyter**: Reproducible data pipeline

## 📚 Data Sources

- **IPEDS**: National Center for Education Statistics
  - https://nces.ed.gov/ipeds/datacenter/
- **WSCUC**: Institution list
  - https://www.wscuc.org/institutions
- **Carnegie Classification**: Institution categorization

## ✅ Quality Assurance

All data undergoes:
1. Source validation against IPEDS documentation
2. Consistency checks across years
3. Outlier detection and review
4. Peer review of methodology
5. Documentation of exclusions and assumptions

## 📞 Contact

**Sanjay Kumar Chhetri**  
Senior Data Manager & Quantitative Analyst  
Higher Education Analytics | Power BI | SPSS | Python | Institutional Research

---

*Built to demonstrate institutional research best practices for WSCUC and higher education analytics roles.*  
*Last Updated: December 18, 2025*