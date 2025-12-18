# IPEDS WSCUC Analytics Methodology

## Purpose

This document describes the complete methodology for the **IPEDS Institutional Trends Dashboard**, designed to support accreditation and institutional comparison for WSCUC (WASC Senior College and University Commission) member institutions. This dashboard emphasizes data accuracy, transparent assumptions, and clear communication of limitations.

---

## 1. Scope and Research Questions

### Geographic Scope
**WSCUC Accreditation Region:**
- California
- Hawaii  
- Pacific territories (Guam, American Samoa, etc.)

### Institution Types
- **2-year institutions** (community colleges, associate's-granting)
- **4-year institutions** (bachelor's and above)
- **All control types**: Public, Private nonprofit, Private for-profit

### Time Period
**Last 10 years** of available IPEDS data (currently 2013–2023, updated annually)

### Key Questions
1. How has enrollment changed over time for WSCUC institutions?
2. What are graduation rate trends by sector, state, and institution level?
3. How do individual institutions compare to peer averages?

---

## 2. Data Sources

### Primary Source: IPEDS (Integrated Postsecondary Education Data System)
- **Provider**: National Center for Education Statistics (NCES)
- **URL**: https://nces.ed.gov/ipeds/datacenter/

### Specific IPEDS Surveys Used

| Survey | Abbreviation | Variables Extracted |
|--------|--------------|---------------------|
| **Institutional Characteristics** | IC/HD | `unitid`, `institution_name`, `state`, `sector`, `level`, `control`, `carnegie`, `locale` |
| **Fall Enrollment** | EF | `unitid`, `year`, `enrollment_total`, `ug_enrollment`, `grad_enrollment` |
| **Graduation Rates (150% time)** | GR | `unitid`, `year`, `grad_rate_150`, `cohort_size` |

### Supplementary Source: WSCUC
- **URL**: https://www.wscuc.org/institutions
- Used to validate institution list and confirm accreditation status

---

## 3. Data Model (Star Schema)

The data is structured as a **star schema** optimized for Power BI:

### Dimension Tables

**DimInstitution**
| Column | Type | Description |
|--------|------|-------------|
| `unitid` | Integer | Primary key (IPEDS unit ID) |
| `institution_name` | String | Official institution name |
| `state` | String | State abbreviation (CA, HI, etc.) |
| `sector` | String | Public 2-year, Public 4-year, Private nonprofit 4-year, etc. |
| `level` | String | 2-year or 4-year |
| `control` | String | Public, Private nonprofit, Private for-profit |
| `carnegie` | String | Carnegie classification (optional) |

**DimYear**
| Column | Type | Description |
|--------|------|-------------|
| `year` | Integer | Calendar year (e.g., 2020) |

### Fact Tables

**FactEnrollment**
| Column | Type | Description |
|--------|------|-------------|
| `unitid` | Integer | Foreign key → DimInstitution |
| `year` | Integer | Foreign key → DimYear |
| `enrollment_total` | Integer | Total fall headcount enrollment |
| `ug_enrollment` | Integer | Undergraduate enrollment |
| `grad_enrollment` | Integer | Graduate enrollment |

**FactGradRate**
| Column | Type | Description |
|--------|------|-------------|
| `unitid` | Integer | Foreign key → DimInstitution |
| `year` | Integer | Foreign key → DimYear |
| `grad_rate_150` | Float | Graduation rate at 150% of normal time (%) |
| `cohort_size` | Integer | Size of the cohort tracked |

### Relationships
```
DimInstitution (unitid) ──1:Many──> FactEnrollment (unitid)
DimInstitution (unitid) ──1:Many──> FactGradRate (unitid)
DimYear (year) ──1:Many──> FactEnrollment (year)
DimYear (year) ──1:Many──> FactGradRate (year)
```

---

## 4. ETL Process

### Step 1: Data Download
**Method**: Automated Python script using IPEDS Data Center API (where available) or manual CSV download  
**Files**: Downloaded as CSV and stored in `data/raw/`

### Step 2: Data Cleaning
**Performed in**: `notebooks/02_clean_transform.ipynb`

| Cleaning Step | Action Taken |
|---------------|--------------|
| **Deduplication** | Remove duplicate `unitid`-`year` pairs |
| **Missing Values** | Left as `NULL` (not imputed or replaced with zero) |
| **Data Types** | `unitid` → integer, `year` → integer, `grad_rate_150` → float |
| **Outliers** | Flagged but retained (documented in notes) |
| **WSCUC Filter** | Subset to institutions in CA, HI, Pacific territories |

### Step 3: Data Transformation
**Long format**: Ensured all data is in long format (`unitid`, `year`, `value`)  
**Standardization**: 
- Enrollment is **fall headcount** (not FTE)
- Graduation rate is **150% of normal time** (6 years for bachelor's, 3 years for associate's)
- State names → abbreviations (California → CA)

### Step 4: Data Validation
**Performed in**: `notebooks/03_validation_checks.ipynb`

| Check | Threshold | Action if Failed |
|-------|-----------|------------------|
| Missing `unitid` or `year` | 0 allowed | Exclude row |
| Enrollment < 0 | 0 allowed | Flag as data error |
| Grad rate > 100% | 0 allowed | Flag as data error |
| Year-over-year change > 50% | Flag for review | Document as anomaly |
| Duplicate records | 0 allowed | Remove duplicates |

---

## 5. Key Metrics and Definitions

### Total Enrollment
**Definition**: Fall headcount enrollment (all students, all levels)  
**Source**: IPEDS Fall Enrollment survey  
**Notes**: 
- Includes undergraduate and graduate students
- Does NOT adjust for full-time equivalency (FTE)
- Excludes students enrolled exclusively in non-credit courses

### 150% Graduation Rate
**Definition**: Percentage of first-time, full-time students who complete their degree within 150% of normal time  
**Normal Time**: 
- 4 years for bachelor's degree → **6 years to complete**
- 2 years for associate's degree → **3 years to complete**

**Cohort**: First-time, full-time degree/certificate-seeking students  
**Source**: IPEDS Graduation Rates survey (GR)

**Important Limitations**:
- Does NOT track transfer students
- Only includes students who complete at the **same institution**
- Part-time students are excluded from the cohort

### Enrollment YoY % Change
**Formula**:  
$$\text{YoY \%} = \frac{\text{Enrollment}_{\text{current year}} - \text{Enrollment}_{\text{previous year}}}{\text{Enrollment}_{\text{previous year}}} \times 100$$

### Graduation Rate YoY Change (Percentage Points)
**Formula**:  
$$\text{YoY Δ} = \text{Grad Rate}_{\text{current year}} - \text{Grad Rate}_{\text{previous year}}$$

---

## 6. Suppression Rules

To protect student privacy and avoid misleading comparisons:

| Condition | Action |
|-----------|--------|
| Cohort size < 25 | Graduation rate suppressed (shown as blank) |
| Total enrollment < 50 | Excluded from peer benchmarking |
| Missing data | Displayed as blank (not zero) |

---

## 7. Benchmarking and Peer Comparison

### State Average
Calculated as the **mean** of all institutions within the same state.

### Sector Average
Calculated as the **mean** of all institutions within the same sector (e.g., Public 4-year, Private nonprofit 2-year).

### Cautions on Comparisons
1. **Mission Differences**: 2-year vs 4-year institutions serve different populations
2. **Transfer Students**: Not captured in IPEDS graduation rates
3. **Part-Time Students**: Excluded from 150% graduation rate cohorts
4. **Geographic Context**: Cost of living and demographics vary significantly by state
5. **Temporal Lag**: Graduation rates reflect students who started 6 years prior

---

## 8. Known Limitations

| Limitation | Impact | Mitigation |
|------------|--------|------------|
| **Missing Data** | Some institutions do not report all metrics | Clearly labeled as blank; not imputed |
| **Transfer Students Not Tracked** | Graduation rates undercount completions | Noted in dashboard; future expansion may include transfer-adjusted rates |
| **Part-Time Students Excluded** | 150% rate only applies to full-time cohorts | Use total enrollment as supplementary context |
| **Outcome Lag** | Graduation rates are backward-looking (6 years) | Combine with enrollment trends for fuller picture |
| **Regional Focus** | Only WSCUC institutions included | Intentional scope; national data available upon request |

---

## 9. Update Cadence

| Component | Update Frequency | Responsibility |
|-----------|------------------|----------------|
| **IPEDS Data Download** | Annually (October/November) | Data analyst |
| **Data Cleaning Pipeline** | As needed (when new data released) | Data analyst |
| **Power BI Dashboard** | Annually + ad-hoc for bug fixes | Data analyst |
| **Methodology Review** | Annually | Senior research staff |

---

## 10. Technical Notes

### Software & Tools
- **Python 3.11+** (pandas, NumPy, requests, openpyxl)
- **Power BI Desktop** (data modeling, DAX, visualizations)
- **Jupyter Notebooks** (reproducible ETL pipeline)

### File Formats
- **Raw Data**: CSV (from IPEDS)
- **Processed Data**: CSV (star schema tables)
- **Dashboard**: .pbix (Power BI)

### Version Control
All code and documentation tracked in GitHub:  
https://github.com/sanjaykshetri/ipeds-wscuc-analytics

---

## 11. References

1. **IPEDS Data Center**  
   https://nces.ed.gov/ipeds/datacenter/

2. **IPEDS Glossary**  
   https://nces.ed.gov/ipeds/glossary/

3. **WSCUC Institutions**  
   https://www.wscuc.org/institutions

4. **Carnegie Classification**  
   https://carnegieclassifications.acenet.edu/

5. **IPEDS Graduation Rate Methodology**  
   https://nces.ed.gov/ipeds/report-your-data/data-tip-sheet-graduation-rates

---

## 12. Contact

**Author**: Sanjay Kumar Chhetri  
**Role**: Senior Data Manager & Quantitative Analyst  
**Email**: [Your Email]  
**GitHub**: https://github.com/sanjaykshetri/ipeds-wscuc-analytics

For questions about this methodology or to request custom analyses, please reach out.

---

*This methodology prioritizes transparency, reproducibility, and clear communication of assumptions—core principles of institutional research excellence.*

**Last Updated**: December 18, 2025
