<div align="center">

<h1>Healthcare Admissions Analytics</h1>

<p>Auditing 55,500 synthetic hospital admission records (2019-2024), resolving data quality defects into 49,904 validated stays ($1.28B billed), testing clinical and payer cost drivers, and building a 5-page Power BI executive report.</p>

<p>
  <img src="https://img.shields.io/badge/Python-13233F?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Pandas-13233F?style=flat-square&logo=pandas&logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/SciPy-13233F?style=flat-square&logo=scipy&logoColor=white" alt="SciPy" />
  <img src="https://img.shields.io/badge/Power%20BI-A81228?style=flat-square&logo=powerbi&logoColor=white" alt="Power BI" />
</p>

<img src="assets/overview.png" alt="Healthcare Admissions Executive Overview" width="100%" />

</div>

## Overview & Data Source

This project analyzes five years of inpatient hospital admissions (`May 2019 - May 2024`) across patient demographics, 6 medical conditions, 5 insurance providers, admission urgency, length of stay, and episode billing. Python handles data validation and non-parametric hypothesis testing; Power BI delivers the five-page executive reporting layer.

- **Dataset:** [Healthcare Dataset on Kaggle](https://www.kaggle.com/datasets/prasad22/healthcare-dataset) by **Prasad Patil** (`prasad22`) - public synthetic healthcare admissions dataset (`healthcare_dataset.csv`, `55,500` raw rows x `15` columns).
- **Validated Extract:** `49,904` rows x `28` columns after removing `5,500` duplicate admissions (`534` exact + `4,966` age-drifted) and `96` non-positive billing rows (`<= $0`), plus fixing `44,604` text formatting defects across patient, physician, and hospital names.

## Key Metrics

| Metric | Value |
|---|---|
| Validated Admissions | `49,904` (`27.3 / day`) |
| Gross Billing | `$1,277.8M` (`$1,277,832,227.07`) |
| Avg / Median Bill | `$25,605.81` / `$25,593.88` |
| Patient Days / Avg LOS | `773,516` / `15.5 days` |
| Weighted Daily Cost | `$1,651.98 / day` (vs. `$3,391.53` unweighted mean) |
| Top-10% Cutoff (`P90`) | `$45,212.27` (`18.6%` of billing; Tier 4 = `43.0%`) |
| Commercial vs. Medicare | `79.9%` vs. `20.1%` \| Emergency: `32.8%` \| Abnormal Labs: `33.5%` |

## Key Findings

- **Duplicate & Negative-Bill Inflation:** Raw billing (`$1,417.4M`) was overstated by `$139.6M` from `5,500` repeat rows starting at index `50,000`, plus `96` negative/zero bills (`-$47.7K`).
- **Billing Is Independent of Stay Length:** Episode billing shows zero correlation with length of stay (`r = -0.005`, `p = 0.3146`), driving a **6.5x** drop in weighted daily cost from `$6,380/day` (`1-7d`) to `$982/day` (`22-30d`).
- **Unweighted Daily Averages Mislead by 2.05x:** Short stays heavily skew episode-level daily cost (`skew = 4.46`), making ratio-of-sums (`SUM(Billing) / SUM(LOS) = $1,651.98/day`) essential over simple averages (`$3,391.53/day`).
- **No Statistically Significant Pricing Bias:** `0 / 11` Kruskal-Wallis and Chi-Square tests survive Benjamini-Hochberg FDR correction (`min q = 0.5240`, `epsilon^2 <= 0.00006`, `Cramer's V <= 0.0117`), confirming uniform synthetic generation across conditions, payers, and admission types.
- **Stable 59-Month Run Rate:** Complete monthly volume (`691-911`, avg `832.3`) tracks monthly billing closely (`r = 0.929`, `p = 2.85e-26`), with high-cost decile share steady at `9.98%` (`+/-1 sigma: 8.9%-11.1%`).

## Report Pages

<details>
<summary>View Additional Power BI Pages (Segments, Cost &amp; Stay, Explorer, About)</summary>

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
      <sub><strong>Cost &amp; Stay</strong> - Quartile revenue bridge, 6.5x daily cost drop, and SPC decile chart</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/explorer.png" alt="Explorer Page" width="100%" />
      <br />
      <sub><strong>Explorer</strong> - Stay x bill tier heatmap, 18-cohort quadrant, and scenario sensitivity lab</sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/about.png" alt="About Page" width="100%" />
      <br />
      <sub><strong>About</strong> - Star schema reference, metric formulas, and statistical scope</sub>
    </td>
  </tr>
</table>

</details>

## Project Contents

| Path | Contents |
|---|---|
| [`notebooks/Healthcare_Data_Analysis.ipynb`](notebooks/Healthcare_Data_Analysis.ipynb) | Data audit, cleaning pipeline, statistical tests, and 13 standalone charts |
| [`powerbi/Healthcare.pbix`](powerbi/Healthcare.pbix) | 5-page Power BI executive report + [`healthcare_theme.json`](powerbi/healthcare_theme.json) |
| [`data/processed/healthcare_cleaned.csv`](data/processed/healthcare_cleaned.csv) | Validated analytical extract (`49,904 x 28`) |
| [`data/raw/healthcare_dataset.csv`](data/raw/healthcare_dataset.csv) | Original Kaggle source extract (`55,500 x 15`) |
| [`docs/index.html`](docs/index.html) | Standalone interactive HTML version of the analysis |

---

Built by **Mazen Walid**
