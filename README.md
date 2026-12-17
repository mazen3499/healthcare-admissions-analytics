<p align="center"><img src="assets/hero-header.svg" alt="Healthcare Admissions Analytics KPI Header" width="100%" /></p>

<p align="center"><img src="assets/overview.png" alt="Power BI Executive Overview" width="100%" /></p>

> [!NOTE]
> **Data Source:** Public [Healthcare Dataset on Kaggle](https://www.kaggle.com/datasets/prasad22/healthcare-dataset) by **Prasad Patil** (`prasad22`) - one of Kaggle's most widely referenced synthetic healthcare datasets (`healthcare_dataset.csv`, `55,500 x 15`). Cleaned to `49,904 x 28` after removing `5,500` repeat admissions (`534` exact, `4,966` age-drifted), `96` non-positive bills (`<= $0`), and `44,604` regex text defects.

## Pipeline Architecture

<p align="center"><img src="assets/pipeline.svg" alt="Data Pipeline Architecture" width="100%" /></p>

## Key Findings

- **Revenue Reconciliation:** Deduplicating `5,500` rows from index `50,000+` (`-$139.65M`) and `96` non-positive bills (`-$47.65K`) reconciled gross billing from `$1,417.43M` to `$1,277.83M`.
- **6.5x Daily Cost Compression:** Episode billing is independent of stay length (`r = -0.005`, `p = 0.3146`), compressing weighted daily cost from `$6,380/day` (`1-7d`) to `$982/day` (`22-30d`).
- **2.05x Mean Distortion:** Unweighted daily cost (`$3,391.53/day`) overstates system daily intensity (`$1,651.98/day`) due to right-skew (`4.46`), requiring ratio-of-sums DAX (`DIVIDE(SUM(Billing), SUM(LOS))`).
- **Uniform Synthetic Structure:** `0 / 11` Kruskal-Wallis and Chi-Square tests pass BH-FDR adjustment (`min q = 0.5240`, `epsilon^2 <= 0.00006`, `Cramer's V <= 0.0117`) across conditions, payers, and admission urgency.
- **Longitudinal Stability:** Monthly volume (`832.3` avg, `691-911`) tracks billing tightly (`r = 0.929`, `p = 2.85e-26`), with P90 high-cost share (`>=$45,212.27`) steady at `9.98%` and Tier 4 capturing `43.0%` (`$549.3M`).

## Report Views

- **Overview:** Six KPI cards, 59-month trend, condition, urgency, and payer mix.
- **Segments:** IBCS scorecard, variance vs. mean, demographics, and lab outcomes.
- **Cost & Stay:** Quartile revenue bridge, 6.5x daily cost curve, and SPC decile chart.
- **Explorer:** Stay x billing tier heatmap, 18-cohort quadrant, and sensitivity lab.
- **About:** Star schema notes, DAX formulas, cleaning counts, and scope limits.

<details>
<summary>View Additional Report Pages (4 Screens)</summary>

<br />

<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/segments.png" alt="Segments Page" width="100%" />
      <br />
      <sub><strong>Segments</strong> - IBCS scorecard, variance vs. mean, demographics, and lab outcomes</sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/cost-and-stay.png" alt="Cost and Stay Page" width="100%" />
      <br />
      <sub><strong>Cost &amp; Stay</strong> - Quartile revenue bridge, 6.5x daily cost curve, and SPC decile chart</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/explorer.png" alt="Explorer Page" width="100%" />
      <br />
      <sub><strong>Explorer</strong> - Stay x billing tier heatmap, 18-cohort quadrant, and sensitivity lab</sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/about.png" alt="About Page" width="100%" />
      <br />
      <sub><strong>About</strong> - Star schema notes, DAX formulas, cleaning counts, and scope limits</sub>
    </td>
  </tr>
</table>

</details>

## Stack & Files

| Layer | Files | Contents |
|---|---|---|
| Power BI | [`powerbi/Healthcare.pbix`](powerbi/Healthcare.pbix), [`powerbi/healthcare_theme.json`](powerbi/healthcare_theme.json) | 5-page executive report and custom JSON theme |
| Python | [`notebooks/Healthcare_Data_Analysis.ipynb`](notebooks/Healthcare_Data_Analysis.ipynb), [`notebooks/notebook_theme.py`](notebooks/notebook_theme.py) | Data audit, cleaning, 11 BH-FDR tests, and 13 charts |
| Processed Data | [`data/processed/healthcare_cleaned.csv`](data/processed/healthcare_cleaned.csv) | Validated analytical extract (`49,904 x 28`) |
| Raw Data | [`data/raw/healthcare_dataset.csv`](data/raw/healthcare_dataset.csv) | Original Kaggle source file (`55,500 x 15`) |
| Web Report | [`docs/index.html`](docs/index.html) | Standalone interactive HTML version of the notebook |

---

Mazen Walid | Data Analyst & BI Developer
