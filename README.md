<div align="center">

<h1>Healthcare Admissions & Revenue Analytics</h1>

<p><strong>Hospital Admissions Audit · Non-Parametric Statistical Testing · 5-Page Power BI Executive Report</strong></p>

<p>
  <img src="https://img.shields.io/badge/Power%20BI-PBIX%20%2B%20DAX-A81228?style=for-the-badge&logo=powerbi&logoColor=white" alt="Power BI" />
  <img src="https://img.shields.io/badge/Python-3.14-13233F?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Pandas-ETL%20Pipeline-13233F?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/SciPy-BH--FDR%20Audit-13233F?style=for-the-badge&logo=scipy&logoColor=white" alt="SciPy" />
  <a href="https://github.com/mazen3499/healthcare-admissions-analytics/actions/workflows/notebook-ci.yml"><img src="https://github.com/mazen3499/healthcare-admissions-analytics/actions/workflows/notebook-ci.yml/badge.svg" alt="Notebook CI" /></a>
  <a href="https://mazen3499.github.io/healthcare-admissions-analytics/"><img src="https://img.shields.io/badge/Live%20Report-GitHub%20Pages-A81228?style=for-the-badge&logo=github&logoColor=white" alt="Live interactive report" /></a>
</p>

<table>
  <tr>
    <td align="center" width="20%">
      <h3>49,904</h3>
      <sub><strong>Validated Admissions</strong><br/>27.3 stays / day</sub>
    </td>
    <td align="center" width="20%">
      <h3>$1.28B</h3>
      <sub><strong>Gross Billing</strong><br/>$1,277.83M verified</sub>
    </td>
    <td align="center" width="20%">
      <h3>$1,651.98</h3>
      <sub><strong>Weighted Daily Cost</strong><br/>Ratio-of-sums / day</sub>
    </td>
    <td align="center" width="20%">
      <h3>15.5 Days</h3>
      <sub><strong>Avg Length of Stay</strong><br/>773,516 patient days</sub>
    </td>
    <td align="center" width="20%">
      <h3>59 Months</h3>
      <sub><strong>Complete Run Rate</strong><br/>Jun 2019 - Apr 2024</sub>
    </td>
  </tr>
</table>

<br/>

<img src="assets/overview.png" alt="Healthcare Admissions Power BI Executive Overview" width="100%" />

<p>
  <a href="https://mazen3499.github.io/healthcare-admissions-analytics/"><strong>Live interactive report</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="docs/data_dictionary.md"><strong>Data dictionary</strong></a>
</p>

</div>

---

## Project Overview

An independent portfolio project: self-initiated, not a course assignment or a client brief.

This project audits five years of hospital inpatient admission records (`May 2019 - May 2024`) covering patient demographics, six medical conditions, five insurance payers, admission urgency, length of stay, and episode billing.

The work pairs a deterministic Python data-cleaning and hypothesis-testing pipeline with a 5-page Power BI executive report built to track billing concentration, daily cost intensity, payer mix, and longitudinal volume stability without silent data inflation.

> [!NOTE]
> **Data Source:** Public [Healthcare Dataset on Kaggle](https://www.kaggle.com/datasets/prasad22/healthcare-dataset) published by **Prasad Patil** (`prasad22`) — one of the most widely used public healthcare analytics datasets on Kaggle (`healthcare_dataset.csv`, `55,500` raw rows × `15` columns). The dataset is synthetic; statistical testing in this repository verifies its underlying distribution rather than assuming real-world pricing behavior.

---

## Analytical Questions Addressed

- How much of raw hospital billing (`$1.42B`) is distorted by duplicate records, age-drifted repeats, and non-positive invoices?
- Does total episode billing scale with length of stay, and how does daily cost intensity shift across stay bands?
- Do medical conditions, insurance payers, or admission urgency levels show statistically significant differences in billing or stay duration?
- Are monthly admission volumes and top-decile (`P90`) high-cost cases stable across the 59 complete calendar months?

---

## Data Pipeline & Reconciliation

```mermaid
flowchart LR
    A["Kaggle Raw CSV<br/>55,500 x 15<br/>$1,417.43M"] --> B["Regex & Entity Cleaning<br/>44,604 defects -> 0"]
    B --> C["Deduplication & Cost Gate<br/>-5,500 repeats | -96 <= $0"]
    C --> D["Validated Extract<br/>49,904 x 28<br/>$1,277.83M"]
    D --> E["Python Statistical Audit<br/>KS · KW · Chi2 · BH-FDR"]
    D --> F["Power BI Executive Report<br/>5 Pages · Custom JSON Theme"]
    D --> G["Interactive HTML Report<br/>docs/index.html"]

    style A fill:#13233F,stroke:#3B5B8A,color:#FFFFFF
    style B fill:#13233F,stroke:#3B5B8A,color:#FFFFFF
    style C fill:#13233F,stroke:#3B5B8A,color:#FFFFFF
    style D fill:#A81228,stroke:#E11D48,color:#FFFFFF
    style E fill:#0F1A2E,stroke:#38BDF8,color:#FFFFFF
    style F fill:#0F1A2E,stroke:#E11D48,color:#FFFFFF
    style G fill:#0F1A2E,stroke:#38BDF8,color:#FFFFFF
```

| Reconciliation Stage | Rows | Gross Billing | Rows Removed | Billing Impact |
|---|---:|---:|---:|---:|
| Raw Kaggle Extract (`healthcare_dataset.csv`) | 55,500 | $1,417,432,041.95 | — | — |
| Repeat Admissions Removed (`534` exact + `4,966` age-drifted) | 50,000 | $1,277,784,576.67 | -5,500 | -$139,647,465.28 |
| Non-Positive Billing Excluded (`<= $0.00`, min valid `$9.24`) | **49,904** | **$1,277,832,227.07** | -96 | +$47,650.40 |

---

## Key Findings

- **$139.65M Duplicate Inflation Removed:** Exactly `5,500` repeat rows appear starting at index `50,000` (`4,966` with drifted patient ages), inflating raw billing by `10.9%` alongside `96` negative/zero bills and `44,604` formatting defects across patient, doctor, and hospital names.
- **6.5x Daily Cost Compression Across Stay Bands:** Total billing shows no correlation with length of stay (`r = -0.005`, `p = 0.3146`). Because episode bills stay flat around `$25.6K`, weighted daily cost drops from `$6,380/day` (`1-7d`) to `$982/day` (`22-30d`).
- **2.05x Unweighted Average Distortion:** Simple episode averages (`$3,391.53/day`) more than double true system daily cost (`$1,651.98/day`) due to right-skew (`4.46`) on short stays, making ratio-of-sums DAX (`DIVIDE(SUM(Billing), SUM(LOS))`) mandatory.
- **Zero Pricing Bias Across Segments:** Across `11` Kruskal-Wallis (`epsilon^2 <= 0.0000632`) and Chi-Square (`Cramer's V <= 0.0117`) tests with Benjamini-Hochberg FDR adjustment, `0 / 11` are significant (`min q = 0.5240`), verifying uniform synthetic generation across all 6 conditions, 5 payers, and 3 urgency types.
- **59-Month Run-Rate Stability & Revenue Concentration:** Complete monthly volume averages `832.3` admissions (`691-911`) and tracks monthly billing closely (`r = 0.929`, `p = 2.85e-26`). Top-decile stays (`P90 >= $45,212.27`) hold steady at `9.98%` monthly share (`18.6%` of revenue), while Billing Tier 4 (`> $37.9K`) accounts for `43.0%` (`$549.3M`).

---

## Limitations & Entity Cardinality

The data is synthetic and uniformly generated, and its structure limits what this repository can claim. Each limit below is measurable in the cleaned dataset rather than assumed:

| Entity | Distinct values | Appearing exactly once | Share of admissions held by the top 10 |
|---|---:|---:|---:|
| Hospital | 36,958 | 89.3% | 1.14% |
| Doctor | 39,694 | 84.3% | 0.37% |

- **No entity-level benchmarking.** With `89.3%` of hospitals and `84.3%` of doctors appearing once across `49,904` admissions, the data supports population-level cost and stay analysis. It cannot rank hospitals or physicians, and no such ranking is claimed here.
- **No patient identifier.** Each row is one admission with no patient key, so readmissions, repeat episodes, and patient-level lifetime cost cannot be measured.
- **No cost-versus-charge split.** `Billing Amount` is a single episode figure with no payer reimbursement, allowed amount, or cost of care, which places margin and reimbursement analysis out of scope.

The distribution checks agree with this reading: `0 / 11` hypothesis tests are significant (`min q = 0.5240`), which is what uniform synthetic generation produces across conditions, payers, and admission types.

---

## Power BI Report Architecture

The workbook ([`powerbi/Healthcare.pbix`](powerbi/Healthcare.pbix)) is organized into five interactive pages styled with a custom Midnight Navy & Crimson theme ([`powerbi/healthcare_theme.json`](powerbi/healthcare_theme.json)):

| Page | Analytical Scope |
|---|---|
| **Overview** | Executive KPI strip, 59-month admission & billing trend, condition, urgency, and payer mix |
| **Segments** | IBCS-sorted scorecard, variance vs. portfolio mean, age demographics, and lab outcome splits |
| **Cost & Stay** | Quartile revenue contribution, 6.5x daily cost intensity curve, and SPC decile control chart |
| **Explorer** | Stay-band × billing-tier revenue heatmap, 18-cohort comparison quadrant, and sensitivity filters |
| **About** | Data model documentation, core DAX definitions, cleaning reconciliation, and analytical scope |

<details>
<summary><strong>Preview Additional Report Pages (Segments · Cost & Stay · Explorer · About)</strong></summary>

<br/>

<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/segments.png" alt="Segments Report Page" width="100%" />
      <br/>
      <strong>Segments</strong>
    </td>
    <td align="center" width="50%">
      <img src="assets/cost-and-stay.png" alt="Cost and Stay Report Page" width="100%" />
      <br/>
      <strong>Cost &amp; Stay</strong>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/explorer.png" alt="Explorer Report Page" width="100%" />
      <br/>
      <strong>Explorer</strong>
    </td>
    <td align="center" width="50%">
      <img src="assets/about.png" alt="About Report Page" width="100%" />
      <br/>
      <strong>About</strong>
    </td>
  </tr>
</table>

</details>

---

## Technology Stack

| Layer | Tools & Methods |
|---|---|
| **BI & Visualization** | Power BI Desktop, DAX (ratio-of-sums measures), Custom JSON Theme, IBCS-aligned sorting |
| **Data Engineering** | Python 3.13, Pandas, NumPy, Regex entity normalization, deterministic reconciliation checks |
| **Statistical Audit** | SciPy (`kstest`, `kruskal`, `chi2_contingency`, `false_discovery_control`), Matplotlib, Seaborn |
| **Reporting Assets** | Modular Jupyter Notebook (`notebooks/Healthcare_Data_Analysis.ipynb`) + standalone HTML export (`docs/index.html`) |

---

## Repository Structure

```text
healthcare-admissions-analytics/
├── assets/
│   ├── overview.png                      # Executive Overview dashboard preview
│   ├── segments.png                      # Segments page screenshot
│   ├── cost-and-stay.png                 # Cost & Stay page screenshot
│   ├── explorer.png                      # Explorer page screenshot
│   └── about.png                         # About & documentation page screenshot
├── data/
│   ├── raw/
│   │   └── healthcare_dataset.csv        # Original Kaggle dataset (55,500 x 15)
│   └── processed/
│       └── healthcare_cleaned.csv        # Validated analytical dataset (49,904 x 28)
├── docs/
│   ├── index.html                        # Standalone interactive HTML analysis report
│   └── data_dictionary.md                # All 28 columns with derivation rules
├── notebooks/
│   ├── Healthcare_Data_Analysis.ipynb    # Audit, cleaning pipeline, statistical tests & 13 charts
│   └── notebook_theme.py                 # Visual styling module & HTML exporter
├── powerbi/
│   ├── Healthcare.pbix                   # 5-page Power BI executive workbook
│   └── healthcare_theme.json             # Custom Midnight Navy & Crimson theme
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Author

**Mazen Walid** · Data Analyst & Business Intelligence Developer

- GitHub: [mazen3499](https://github.com/mazen3499)
- LinkedIn: [mazen-walid](https://www.linkedin.com/in/mazen-walid)
