<div align="center">

<h1>Healthcare Admissions &amp; Revenue Economics</h1>

<p>End-to-end data quality pipeline, non-parametric statistical audit, and executive Power BI platform analyzing 49,904 validated hospital admissions ($1.28B gross billing, 2019â€“2024).</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.13-13233F?style=flat-square&logo=python&logoColor=white" alt="Python 3.13" />
  <img src="https://img.shields.io/badge/Pandas-Data%20Pipeline-13233F?style=flat-square&logo=pandas&logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/SciPy-Statistical%20Audit-13233F?style=flat-square&logo=scipy&logoColor=white" alt="SciPy" />
  <img src="https://img.shields.io/badge/Power%20BI-Executive%20Report-A81228?style=flat-square&logo=powerbi&logoColor=white" alt="Power BI" />
  <img src="https://img.shields.io/badge/Data%20Quality-100%25%20Pass-A81228?style=flat-square" alt="Data Quality: 100% Pass" />
  <img src="https://img.shields.io/badge/Inference-BH%20FDR--Adjusted-13233F?style=flat-square" alt="FDR-Adjusted Inference" />
</p>

![Healthcare Admissions Executive Overview](assets/overview.png)

*Power BI Executive Overview monitoring admissions volume, gross billing, ratio-of-sums daily cost, average length of stay, clinical condition/urgency/payer mixes, and filter-reactive statistical diagnostics across five report pages (`Overview`, `Segments`, `Cost and Stay`, `Explorer`, `About`).*

</div>

---

## Executive KPI Snapshot

| Metric | Verified Production Value | Analytical Scope & Governance Note |
|---|---|---|
| **Validated Admissions** | **49,904** (`27.3 / day`) | Across `59` complete months (`Jun 2019 â€“ Apr 2024`) plus boundary months |
| **Gross Billed Revenue** | **$1,277.8M** (`$1,277,832,227.07`) | Rounded to 2 decimal places (`%.2f`), strictly positive (`min $9.24`) |
| **Average / Median Bill** | **$25,605.81** / **$25,593.88** | 95% CI: `$25,481.36 â€“ $25,730.25` |
| **Patient Days / Avg LOS** | **773,516 days** / **15.5 days** | 95% CI: `15.42 â€“ 15.58 days` (`1â€“30 days` bounded stay) |
| **Weighted Daily Cost (Ratio-of-Sums)** | **$1,651.98 / day** | System total billed / total patient days (vs. unweighted mean `$3,391.53 / day`) |
| **High-Cost Concentration** | **Top 10%: 18.6%** (`$238.2M`) | `P90 >= $45,212.27`; Tier 4 (`> $37.9K`) captures **43.0%** (`$549.3M`) |
| **Payer & Clinical Mix** | **Commercial 79.9%** / **Medicare 20.1%** | Emergency `32.8%` | Abnormal Test Results `33.5%` |

---

## System Architecture & Pipeline

```mermaid
flowchart LR
    A["Raw CSV (55,500 x 15)"] --> B["Entity & Regex Cleansing (44,604 Anomalies -> 0 Defects)"]
    B --> C["Deduplication (-5,500 Repeats) & Billing Gate (-96 <= $0)"]
    C --> D["Feature Engineering (49,904 x 28 Contract)"]
    D --> E["Statistical Inference Engine (KS, Kruskal-Wallis, Chi-Square, BH-FDR)"]
    D --> F["Power BI Semantic Model & Report (powerbi/Healthcare.pbix)"]
    D --> G["Interactive HTML Report (docs/index.html)"]
```

---

## Key Analytical & Statistical Findings

- **Data Quality & Lineage Integrity:** Removed `5,500` repeat admissions (`534` exact duplicates + `4,966` Age-drifted records starting at row index `50,000`, `-$139,647,465.28`), excluded `96` unique non-positive billing episodes (`-$47,650.40`, establishing a `$9.24` minimum valid bill), and resolved `44,604` regex-detected text anomalies across `Name` (`2,178`), `Doctor` (`2,305`), and `Hospital` (`40,121`) down to `0` defects.
- **Cost-Stay Independence & 6.5x Daily Intensity Drop:** Total episode billing is statistically independent of stay duration (Pearson `r = -0.005`, `p = 0.3146`; Spearman `rho = -0.004`). Because fixed-band episode charges spread across longer stays, weighted daily cost compresses **6.5x** from `$6,380.42/day` (`1â€“7 days`, avg `4.03d`) to `$981.75/day` (`22â€“30 days`, avg `26.03d`).
- **Ratio-of-Sums Metric Governance:** Computing daily cost as an unweighted episode mean (`$3,391.53/day`) overstates true system daily intensity (`$1,651.98/day`) by **2.05x**. Extreme right-skew (`skewness = 4.46`, `excess kurtosis = 24.26`, `P99 = $34,539.95/d`) in short-stay episodes makes ratio-of-sums aggregation mandatory in both Python and DAX.
- **Null-Hypothesis Audit (Synthetic/Uniform Diagnosis):** Across `11` non-parametric Kruskal-Wallis (`epsilon^2 <= 0.00006`) and Chi-Square (CramÃ©r's `V <= 0.01169`) hypothesis tests adjusted with Benjamini-Hochberg FDR control, **0 / 11** tests reach significance (`min q = 0.5240`). Combined with Kolmogorov-Smirnov uniformity diagnostics (`kurtosis ~ -1.20`), the audit confirms uniform episode generation rather than clinical or payer pricing bias.
- **59-Month Longitudinal Stability:** Across the `59` complete calendar months (`Jun 2019 â€“ Apr 2024`), monthly admissions (`832.3` average, range `691â€“911`) track gross monthly billing tightly (`$21.31M` average, `r = 0.929`, `p = 2.85e-26`). Monthly High-Cost Decile share remains stationary around `9.98%` (`+/-1 sigma`: `8.9%â€“11.1%`, `18/59` months outside 1-sigma bounds).

---

## Data Lineage & Reconciliation

| Stage | Rows | Billing ($) | Rows Removed | Billing Delta ($) |
|---|---:|---:|---:|---:|
| Raw file | 55,500 | $1,417,432,041.95 | 0 | $0.00 |
| Repeat admissions removed | 50,000 | $1,277,784,576.67 | 5,500 | -$139,647,465.28 |
| Non-positive billing removed | 49,904 | $1,277,832,227.07 | 96 | +$47,650.40 |

---

## Power BI Executive Report (`powerbi/Healthcare.pbix`)

The companion Power BI workbook (`powerbi/Healthcare.pbix`) consumes the contract-verified `data/processed/healthcare_cleaned.csv` extract and translates the statistical audit into a five-page interactive analytical application (`Overview`, `Segments`, `Cost and Stay`, `Explorer`, `About`):

- **Visual System & Theme Governance:** Styled in Midnight Navy (`#13233F`) and Clinical Crimson (`#A81228`) with a custom JSON theme (`powerbi/healthcare_theme.json`) and IBCS-aligned sorting across ranked categorical views.
- **Metric & Filter Architecture:** Enforces ratio-of-sums DAX aggregation for Weighted Daily Cost (`DIVIDE(SUM('Billing Amount'), SUM('Length of Stay'))`), supports dynamic cross-filtering across payer, clinical condition, urgency, and stay bands, and embeds live filter-reactive diagnostics in the Executive Signal Brief.

---

## Technical Appendix

<details>
<summary><strong>Repository Structure</strong></summary>

```text
CO 2/
â”œâ”€â”€ assets/
â”‚   â””â”€â”€ dashboard-overview.png       # Power BI Executive Overview screenshot
â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ raw/
â”‚   â”‚   â””â”€â”€ healthcare_dataset.csv   # Unmodified source extract (55,500 x 15)
â”‚   â””â”€â”€ processed/
â”‚       â””â”€â”€ healthcare_cleaned.csv   # Contract-verified analytical dataset (49,904 x 28)
â”œâ”€â”€ docs/
â”‚   â””â”€â”€ index.html                   # Standalone interactive HTML report (GitHub Pages ready)
â”œâ”€â”€ notebooks/
â”‚   â”œâ”€â”€ Healthcare_Data_Analysis.ipynb  # Portable pipeline, statistical audit & 13 visuals
â”‚   â””â”€â”€ notebook_theme.py            # Matplotlib dark theme, chart builders & HTML exporter
â”œâ”€â”€ powerbi/
â”‚   â”œâ”€â”€ Healthcare.pbix              # 5-page Power BI executive workbook
â”‚   â””â”€â”€ healthcare_theme.json        # Power BI JSON visual theme
â”œâ”€â”€ .gitignore
â”œâ”€â”€ requirements.txt
â””â”€â”€ README.md
```

</details>

<details>
<summary><strong>Data Schema &amp; Feature Dictionary (28 Columns)</strong></summary>

### Primary Key (1)
| Column | Type | Definition |
|---|---|---|
| `Admission ID` | `string` | Chronological primary key (`ADM-00001` to `ADM-49904`) sorted stably by `Date of Admission` |

### Source Columns (15)
| Column | Type | Cleansing / Validation Rule |
|---|---|---|
| `Name` | `string` | Stripped leading honorifics (`Mr./Mrs./Ms./Miss/Dr.`) and trailing credentials (`MD/DDS/DVM/PhD`), Title Case normalized |
| `Age` | `int64` | Verified within `18â€“85` (`0` out-of-range records) |
| `Gender` | `string` | `Female` / `Male` |
| `Blood Type` | `string` | 8 standard ABO/Rh blood types |
| `Medical Condition` | `string` | 6 conditions (`Arthritis`, `Asthma`, `Cancer`, `Diabetes`, `Hypertension`, `Obesity`) |
| `Date of Admission` | `date` (`YYYY-MM-DD`) | Chronological span `2019-05-08` to `2024-05-07` |
| `Doctor` | `string` | Stripped honorifics/credentials; normalized whitespace (`0` regex defects) |
| `Hospital` | `string` | Removed embedded commas, dangling `and`, prefixed legal suffixes, and scrambled `Sons` tokens (`0` defects) |
| `Insurance Provider` | `string` | `Aetna`, `Blue Cross`, `Cigna`, `Medicare`, `UnitedHealthcare` |
| `Billing Amount` | `float64` (`%.2f`) | Rounded to 2 decimals; strictly `> $0.00` (`$9.24 â€“ $52,764.28`) |
| `Room Number` | `int64` | Assigned inpatient room identifier |
| `Admission Type` | `string` | `Elective`, `Emergency`, `Urgent` |
| `Discharge Date` | `date` (`YYYY-MM-DD`) | Verified `Discharge Date > Date of Admission` |
| `Medication` | `string` | `Aspirin`, `Ibuprofen`, `Lipitor`, `Paracetamol`, `Penicillin` |
| `Test Results` | `string` | `Abnormal`, `Inconclusive`, `Normal` |

### Engineered Columns (12)
| Column | Type | Definition |
|---|---|---|
| `Admission Year` | `int32` | Calendar year extracted from `Date of Admission` |
| `Admission Month` | `int32` | Calendar month number (`1â€“12`) |
| `Admission Month Start` | `date` (`YYYY-MM-DD`) | First day of admission month for monthly time-series joins |
| `Day of Week` | `category` | Ordered weekday (`Monday` through `Sunday`) |
| `Day Type` | `string` | `Weekday` vs. `Weekend` (`Saturday`/`Sunday`) |
| `Length of Stay` | `int64` | `(Discharge Date - Date of Admission).days` (`1â€“30 days`) |
| `LOS Band` | `category` | `1-7 days`, `8-14 days`, `15-21 days`, `22-30 days` |
| `Billing per Day` | `float64` (`%.2f`) | Episode-level `round(Billing Amount / Length of Stay, 2)` |
| `Billing Tier` | `category` | Quartile tiers: `Tier 1 (under $13.3K)`, `Tier 2 ($13.3K to $25.6K)`, `Tier 3 ($25.6K to $37.9K)`, `Tier 4 (over $37.9K)` |
| `High Cost Flag` | `int64` | Binary indicator (`1` if `Billing Amount >= $45,212.27` P90 cutoff, else `0`) |
| `Age Group` | `category` | `Young Adult (18-35)`, `Adult (36-50)`, `Middle-Aged (51-65)`, `Senior (66+)` |
| `Payer Type` | `string` | `Government` (`Medicare`) vs. `Commercial` (all 4 private insurers) |

</details>

<details>
<summary><strong>Full Statistical Inference &amp; BH-FDR Results (11 Tests)</strong></summary>

| Family | Test | Stat | Effect Size | Spread (%) | p-value | BH FDR q | Reject (q &lt; 0.05) |
|---|---|---:|---:|---:|---:|---:|:---:|
| Kruskal-Wallis | `Billing Amount ~ Medical Condition` | 8.154 | 0.00006 | 2.16 | 0.1480 | 0.5240 | False |
| Kruskal-Wallis | `Billing Amount ~ Insurance Provider` | 1.656 | -0.00005 | 0.89 | 0.7987 | 0.8224 | False |
| Kruskal-Wallis | `Billing Amount ~ Admission Type` | 0.508 | -0.00003 | 0.37 | 0.7757 | 0.8224 | False |
| Kruskal-Wallis | `Length of Stay ~ Medical Condition` | 4.920 | -0.00000 | 1.65 | 0.4257 | 0.8224 | False |
| Kruskal-Wallis | `Length of Stay ~ Insurance Provider` | 2.453 | -0.00003 | 1.17 | 0.6531 | 0.8224 | False |
| Kruskal-Wallis | `Length of Stay ~ Admission Type` | 4.591 | 0.00005 | 1.30 | 0.1007 | 0.5240 | False |
| Chi-Square | `Medical Condition x Medication` | 19.669 | 0.00993 | â€” | 0.4788 | 0.8224 | False |
| Chi-Square | `Insurance Provider x Test Results` | 6.862 | 0.00829 | â€” | 0.5515 | 0.8224 | False |
| Chi-Square | `Medical Condition x Admission Type` | 13.630 | 0.01169 | â€” | 0.1905 | 0.5240 | False |
| Chi-Square | `Insurance Provider x Admission Type` | 12.510 | 0.01120 | â€” | 0.1299 | 0.5240 | False |
| Chi-Square | `Day of Week x Admission Type` | 7.506 | 0.00867 | â€” | 0.8224 | 0.8224 | False |

*Effect size is epsilon-squared ($\epsilon^2$) for Kruskal-Wallis tests and CramÃ©r's $V$ for Chi-Square tests. Benjamini-Hochberg FDR adjustment applied across all 11 hypotheses (`scipy.stats.false_discovery_control`).*

</details>

---

## Quickstart & Reproducibility

```bash
# 1. Clone repository and enter project root
git clone <repository-url>
cd "CO 2"

# 2. Install pinned runtime dependencies
pip install -r requirements.txt

# 3. Re-execute the notebook cleanly from notebooks/ (regenerates data/processed/healthcare_cleaned.csv)
cd notebooks
jupyter nbconvert --to notebook --execute --inplace Healthcare_Data_Analysis.ipynb

# 4. Refresh the standalone HTML report (docs/index.html)
python -c "import notebook_theme as nt; nt.export_executive_html('Healthcare_Data_Analysis.ipynb', '../docs/index.html')"
```

- **Interactive Web Report:** Open `docs/index.html` in any browser (or serve `docs/` via GitHub Pages) for the full code-folded report, 13 high-DPI charts, and Dark/Light theme switcher.
- **Power BI Workbook:** Open `powerbi/Healthcare.pbix` in Power BI Desktop and point the CSV source parameter/path to `data/processed/healthcare_cleaned.csv` if refreshing locally.

---

**Mazen Walid** â€” Data Analyst & Business Intelligence Developer

