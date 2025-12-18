# Quick Start Guide

## IPEDS WSCUC Analytics Dashboard - 30-Minute Setup

This guide will get you from zero to a working prototype in 30 minutes.

---

## Prerequisites (5 minutes)

### 1. Install Python (if not already installed)
```bash
python --version  # Should be 3.8 or higher
```

### 2. Install Jupyter
```bash
pip install jupyter
```

### 3. Install Power BI Desktop
Download from: https://powerbi.microsoft.com/desktop/

---

## Setup (10 minutes)

### 1. Clone or Navigate to Project
```bash
cd /workspaces/ipeds-wscuc-analytics
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Verify Directory Structure
```bash
tree -L 2
```

Should see:
```
.
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── powerbi/
├── docs/
└── README.md
```

---

## Data Pipeline (15 minutes)

### Option A: Use Sample Data (Fast - 2 minutes)

For immediate testing without downloading full IPEDS data:

1. Open `notebooks/02_clean_transform.ipynb`
2. Look for the cell that says "SAMPLE DATA MODE"
3. Run that cell to generate synthetic data
4. Skip to "Power BI Setup" below

### Option B: Download Real IPEDS Data (15 minutes)

#### Step 1: Download from IPEDS Data Center

**Manual Download (Recommended for first time):**

1. Go to: https://nces.ed.gov/ipeds/datacenter/
2. Click "Compare Institutions"
3. Select:
   - **Years**: 2013-2023 (or last 10 available)
   - **Variables**:
     - Institutional Characteristics: `UNITID`, `INSTNM`, `STABBR`, `SECTOR`, `ICLEVEL`, `CONTROL`
     - Fall Enrollment: `EFYTOTLT` (total enrollment)
     - Graduation Rates: `GRTOTAR` (150% rate), `GRCOHRT` (cohort size)
   - **Institutions**: All institutions in CA, HI (use state filter)

4. Download as CSV
5. Save files to `data/raw/` with these names:
   - `HD_2023.csv` (Institutional Characteristics - most recent year)
   - `EF_2013-2023.csv` (Enrollment - all years)
   - `GR_2013-2023.csv` (Graduation Rates - all years)

**Alternative: Use Notebook (Automated)**
```bash
jupyter notebook notebooks/01_download_ipeds.ipynb
```
Follow the instructions in the notebook.

#### Step 2: Clean and Transform Data
```bash
jupyter notebook notebooks/02_clean_transform.ipynb
```

Run all cells. This will:
- Load raw IPEDS data
- Filter for WSCUC states (CA, HI, territories)
- Create star schema tables
- Save to `data/processed/`

Expected output files:
- `DimInstitution.csv`
- `DimYear.csv`
- `FactEnrollment.csv`
- `FactGradRate.csv`

#### Step 3: Validate Data
```bash
jupyter notebook notebooks/03_validation_checks.ipynb
```

Run all cells to check data quality.

---

## Power BI Setup (10 minutes)

### 1. Open Power BI Desktop

### 2. Load Data

**Get Data → Text/CSV → Select each file:**

1. `data/processed/DimInstitution.csv`
2. `data/processed/DimYear.csv`
3. `data/processed/FactEnrollment.csv`
4. `data/processed/FactGradRate.csv`

Click "Transform Data" to open Power Query Editor.

### 3. Configure Data Types (Power Query)

For each table, set these types:

**DimInstitution:**
- `unitid` → Whole Number
- All others → Text

**DimYear:**
- `year` → Whole Number

**FactEnrollment:**
- `unitid` → Whole Number
- `year` → Whole Number
- `enrollment_total` → Whole Number
- `ug_enrollment` → Whole Number
- `grad_enrollment` → Whole Number

**FactGradRate:**
- `unitid` → Whole Number
- `year` → Whole Number
- `grad_rate_150` → Decimal Number
- `cohort_size` → Whole Number

Click "Close & Apply"

### 4. Create Relationships (Model View)

Click **Model View** (left sidebar icon)

Create these relationships (drag from one table to another):

1. `DimInstitution[unitid]` → `FactEnrollment[unitid]`
2. `DimInstitution[unitid]` → `FactGradRate[unitid]`
3. `DimYear[year]` → `FactEnrollment[year]`
4. `DimYear[year]` → `FactGradRate[year]`

Ensure all are **One-to-Many (1:*)** and **Single direction**.

### 5. Create Basic DAX Measures

Click **Home → New Measure** and paste each:

```dax
Total Enrollment = SUM(FactEnrollment[enrollment_total])
```

```dax
Avg Grad Rate (150%) = AVERAGE(FactGradRate[grad_rate_150])
```

### 6. Build First Visual

**Report View:**

1. Add a **Line Chart**
2. X-axis: `DimYear[year]`
3. Y-axis: `[Total Enrollment]`
4. Legend: `DimInstitution[sector]`

5. Add a **Slicer** for `DimInstitution[state]`

### 7. Save
**File → Save As** → `powerbi/IPEDS_Dashboard.pbix`

---

## Quick Test (5 minutes)

### Verify Everything Works

1. **Check Total Enrollment**
   - Should show a number (e.g., 2.5M for California)
   - If blank → check relationships

2. **Test Slicer**
   - Select "CA" only
   - Line chart should update
   - If not → check relationships

3. **Check Grad Rate**
   - Should be between 0-100%
   - If >100% or negative → check data validation

4. **Test Year Filter**
   - Add year slicer
   - Select 2020-2023
   - Visuals should update

---

## Troubleshooting

### "No data found"
- Check that CSV files exist in `data/processed/`
- Verify file paths in Power Query
- Ensure data types are correct

### "Circular dependency detected"
- Delete all relationships
- Recreate one at a time
- Ensure bi-directional filtering is OFF

### "DAX measure returns BLANK()"
- Check that relationships are active
- Verify column names match exactly
- Use "View → Performance Analyzer" to debug

### "Python notebook won't run"
- Verify `requirements.txt` installed: `pip list | grep pandas`
- Check Python version: `python --version` (need 3.8+)
- Try running cells individually

---

## Next Steps

Once the basic dashboard works:

1. **Add More DAX Measures** (see `docs/powerbi_implementation.md`)
2. **Create Page 2: Peer Comparison**
3. **Add Page 3: Methodology Notes**
4. **Customize Visuals** (colors, fonts, tooltips)
5. **Export to PDF** for portfolio

---

## Pro Tips

### Speed Up Development
- Use **Performance Analyzer** to find slow visuals
- Limit data to 3 years while building
- Use **Bookmarks** to save page states

### Make It Interview-Ready
- Add your name to the title
- Include a "Last Updated" date
- Document assumptions on methodology page
- Export high-res screenshots for portfolio

### Common Interview Questions
- "How did you handle missing data?" → Show validation notebook
- "What tools did you use?" → Python + Power BI + IPEDS API
- "How long would a data refresh take?" → "About 15 minutes, fully automated"

---

## Resources

- **IPEDS Data Center**: https://nces.ed.gov/ipeds/datacenter/
- **Power BI Documentation**: https://docs.microsoft.com/power-bi/
- **DAX Guide**: https://dax.guide/
- **This Project's Methodology**: `docs/methodology.md`

---

**You now have a working prototype!**  
From here, refine visuals, add more metrics, and prepare your portfolio.

*Setup time: ~30 minutes | Full dashboard: 2-3 hours*  
*Last Updated: December 18, 2025*
