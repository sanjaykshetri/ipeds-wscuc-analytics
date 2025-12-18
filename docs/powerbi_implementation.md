# Power BI Implementation Guide

## DAX Measures for IPEDS Dashboard

### Basic Measures

#### 1. Total Enrollment
```dax
Total Enrollment = SUM(FactEnrollment[enrollment_total])
```

#### 2. Average Graduation Rate (150%)
```dax
Avg Grad Rate (150%) = AVERAGE(FactGradRate[grad_rate_150])
```

#### 3. Total Institutions
```dax
Total Institutions = DISTINCTCOUNT(DimInstitution[unitid])
```

#### 4. Average Cohort Size
```dax
Avg Cohort Size = AVERAGE(FactGradRate[cohort_size])
```

---

### Year-over-Year Measures

#### 5. Enrollment YoY % Change
```dax
Enrollment YoY % = 
VAR CurrentYear = MAX(DimYear[year])
VAR PrevYear = CurrentYear - 1
VAR CurrentVal = CALCULATE([Total Enrollment], DimYear[year] = CurrentYear)
VAR PrevVal = CALCULATE([Total Enrollment], DimYear[year] = PrevYear)
RETURN 
    DIVIDE(CurrentVal - PrevVal, PrevVal, BLANK())
```

#### 6. Grad Rate YoY Δ (Percentage Points)
```dax
Grad Rate YoY Δ = 
VAR CurrentYear = MAX(DimYear[year])
VAR PrevYear = CurrentYear - 1
VAR CurrentVal = CALCULATE([Avg Grad Rate (150%)], DimYear[year] = CurrentYear)
VAR PrevVal = CALCULATE([Avg Grad Rate (150%)], DimYear[year] = PrevYear)
RETURN 
    CurrentVal - PrevVal
```

---

### Benchmarking Measures

#### 7. State Average Enrollment
```dax
State Avg Enrollment = 
CALCULATE(
    [Total Enrollment],
    ALLEXCEPT(DimInstitution, DimInstitution[state])
)
```

#### 8. Sector Average Enrollment
```dax
Sector Avg Enrollment = 
CALCULATE(
    [Total Enrollment],
    ALLEXCEPT(DimInstitution, DimInstitution[sector])
)
```

#### 9. State Average Grad Rate
```dax
State Avg Grad Rate = 
CALCULATE(
    [Avg Grad Rate (150%)],
    ALLEXCEPT(DimInstitution, DimInstitution[state])
)
```

#### 10. Sector Average Grad Rate
```dax
Sector Avg Grad Rate = 
CALCULATE(
    [Avg Grad Rate (150%)],
    ALLEXCEPT(DimInstitution, DimInstitution[sector])
)
```

---

### Advanced Measures

#### 11. Enrollment vs State Avg (Difference)
```dax
Enrollment vs State Avg = 
[Total Enrollment] - [State Avg Enrollment]
```

#### 12. Grad Rate vs Sector Avg (Difference)
```dax
Grad Rate vs Sector Avg = 
[Avg Grad Rate (150%)] - [Sector Avg Grad Rate]
```

#### 13. Enrollment Rank by State
```dax
Enrollment Rank (State) = 
RANKX(
    ALLSELECTED(DimInstitution[institution_name]),
    [Total Enrollment],
    ,
    DESC,
    DENSE
)
```

#### 14. Grad Rate Percentile
```dax
Grad Rate Percentile = 
VAR CurrentValue = [Avg Grad Rate (150%)]
VAR AllValues = 
    CALCULATETABLE(
        VALUES(DimInstitution[unitid]),
        ALLSELECTED(DimInstitution)
    )
VAR CountBelow = 
    COUNTROWS(
        FILTER(
            AllValues,
            CALCULATE([Avg Grad Rate (150%)]) < CurrentValue
        )
    )
VAR TotalCount = COUNTROWS(AllValues)
RETURN 
    DIVIDE(CountBelow, TotalCount, BLANK())
```

---

## Power Query Transformations

### 1. Load DimInstitution
```m
let
    Source = Csv.Document(File.Contents("C:\path\to\data\processed\DimInstitution.csv"),[Delimiter=",", Columns=8, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders,{
        {"unitid", Int64.Type}, 
        {"institution_name", type text}, 
        {"state", type text}, 
        {"sector", type text}, 
        {"level", type text}, 
        {"control", type text}, 
        {"carnegie", type text}
    })
in
    ChangedType
```

### 2. Load FactEnrollment
```m
let
    Source = Csv.Document(File.Contents("C:\path\to\data\processed\FactEnrollment.csv"),[Delimiter=",", Columns=5, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders,{
        {"unitid", Int64.Type}, 
        {"year", Int64.Type}, 
        {"enrollment_total", Int64.Type}, 
        {"ug_enrollment", Int64.Type}, 
        {"grad_enrollment", Int64.Type}
    }),
    RemovedNulls = Table.SelectRows(ChangedType, each [unitid] <> null and [year] <> null)
in
    RemovedNulls
```

### 3. Load FactGradRate
```m
let
    Source = Csv.Document(File.Contents("C:\path\to\data\processed\FactGradRate.csv"),[Delimiter=",", Columns=4, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders,{
        {"unitid", Int64.Type}, 
        {"year", Int64.Type}, 
        {"grad_rate_150", type number}, 
        {"cohort_size", Int64.Type}
    }),
    RemovedNulls = Table.SelectRows(ChangedType, each [unitid] <> null and [year] <> null)
in
    RemovedNulls
```

### 4. Load DimYear
```m
let
    Source = Csv.Document(File.Contents("C:\path\to\data\processed\DimYear.csv"),[Delimiter=",", Columns=1, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders,{{"year", Int64.Type}})
in
    ChangedType
```

---

## Relationship Setup

### Create Relationships in Model View

1. **DimInstitution → FactEnrollment**
   - From: `DimInstitution[unitid]`
   - To: `FactEnrollment[unitid]`
   - Cardinality: One-to-Many (1:*)
   - Cross-filter direction: Single

2. **DimInstitution → FactGradRate**
   - From: `DimInstitution[unitid]`
   - To: `FactGradRate[unitid]`
   - Cardinality: One-to-Many (1:*)
   - Cross-filter direction: Single

3. **DimYear → FactEnrollment**
   - From: `DimYear[year]`
   - To: `FactEnrollment[year]`
   - Cardinality: One-to-Many (1:*)
   - Cross-filter direction: Single

4. **DimYear → FactGradRate**
   - From: `DimYear[year]`
   - To: `FactGradRate[year]`
   - Cardinality: One-to-Many (1:*)
   - Cross-filter direction: Single

---

## Dashboard Page Layouts

### Page 1: National Trends

**KPI Cards (Top Row)**
- Total Enrollment
- Avg Grad Rate (150%)
- Total Institutions
- Enrollment YoY %

**Visualizations**
1. **Line Chart: Enrollment Over Time**
   - X-axis: `DimYear[year]`
   - Y-axis: `[Total Enrollment]`
   - Legend: `DimInstitution[sector]` (optional)

2. **Line Chart: Graduation Rate Over Time**
   - X-axis: `DimYear[year]`
   - Y-axis: `[Avg Grad Rate (150%)]`
   - Legend: `DimInstitution[level]` (optional)

3. **Slicers (Right Panel)**
   - Year (range slider)
   - State (dropdown)
   - Sector (list)
   - Level (list)
   - Institution (dropdown with search)

---

### Page 2: Peer Comparison

**Visualizations**
1. **Bar Chart: Top 20 Institutions by Enrollment**
   - Y-axis: `DimInstitution[institution_name]`
   - X-axis: `[Total Enrollment]`
   - Sort: Descending by enrollment
   - Top N filter: 20

2. **Bar Chart: Top 20 Institutions by Grad Rate**
   - Y-axis: `DimInstitution[institution_name]`
   - X-axis: `[Avg Grad Rate (150%)]`
   - Sort: Descending by grad rate
   - Top N filter: 20

3. **Scatter Plot: Enrollment vs Grad Rate**
   - X-axis: `[Total Enrollment]`
   - Y-axis: `[Avg Grad Rate (150%)]`
   - Legend/Color: `DimInstitution[sector]`
   - Size: `[Avg Cohort Size]` (optional)
   - Tooltips: Institution name, state

4. **Reference Lines**
   - Add constant line for `[State Avg Enrollment]`
   - Add constant line for `[Sector Avg Grad Rate]`

---

### Page 3: Methodology & Notes

**Text Boxes**
1. **Data Sources**
   - IPEDS Data Center
   - WSCUC institution list
   - Years included

2. **Metric Definitions**
   - Total Enrollment (fall headcount)
   - 150% Graduation Rate (definition and cohort)
   - Year-over-year calculations

3. **Important Limitations**
   - Transfer students not tracked
   - Part-time students excluded from grad rates
   - Cohort size suppression rules
   - Missing data handling

4. **Comparison Cautions**
   - Mission differences (2-year vs 4-year)
   - Geographic context
   - Temporal lag in graduation rates

---

## Color Palette (WSCUC Theme)

Use these colors for consistency:

| Element | Hex Code | Usage |
|---------|----------|-------|
| Primary Blue | `#003B5C` | Headers, main titles |
| Secondary Blue | `#0066A1` | Charts, primary data |
| Accent Orange | `#F26522` | Highlights, callouts |
| Light Gray | `#E0E0E0` | Backgrounds, borders |
| Dark Gray | `#4D4D4D` | Text, labels |
| Success Green | `#5FA55A` | Positive trends |
| Warning Red | `#C1272D` | Negative trends, flags |

---

## Formatting Standards

### Number Formats
- Enrollment: `#,##0` (no decimals)
- Graduation Rate: `0.0%` (one decimal)
- YoY Change: `+0.0%;-0.0%` (show sign)
- Percentile: `0%` (no decimals)

### Tooltips
Always include:
- Institution name
- State
- Year
- Primary metric value
- Comparison to benchmark

---

## Testing Checklist

Before finalizing the dashboard:

- [ ] All relationships are active and correct
- [ ] DAX measures return expected values
- [ ] Slicers filter all visuals correctly
- [ ] Year range slider works properly
- [ ] Top N filters display correct institutions
- [ ] Scatter plot tooltip shows all relevant info
- [ ] Methodology page is readable and complete
- [ ] Color scheme is consistent across pages
- [ ] Number formats are correct
- [ ] Dashboard loads in < 5 seconds
- [ ] Exported to PDF successfully

---

*This guide provides complete implementation details for the IPEDS WSCUC Dashboard in Power BI.*  
*Last Updated: December 18, 2025*
