# Data Dictionary

Field-level reference for [`data/processed/healthcare_cleaned.csv`](../data/processed/healthcare_cleaned.csv): **49,904 rows × 28 columns**, one row per inpatient admission.

The file is produced by [`notebooks/Healthcare_Data_Analysis.ipynb`](../notebooks/Healthcare_Data_Analysis.ipynb). Sections 4 and 5 clean the source extract and add the derived fields; section 11 exports the file and re-reads it to verify the schema, the totals, and a round-trip comparison against the in-memory frame.

## Contents

- 1 key column (`Admission ID`)
- 15 source columns, carried from the Kaggle extract with the cleaning rules below applied
- 12 derived columns, computed from the source fields

## Provenance and reconciliation

| Stage | Rows | Billing total | Rows removed |
|---|---:|---:|---:|
| Raw Kaggle extract (`data/raw/healthcare_dataset.csv`) | 55,500 | $1,417,432,041.95 | — |
| Repeat admissions removed | 50,000 | $1,277,784,576.67 | -5,500 |
| Non-positive billing excluded | **49,904** | **$1,277,832,227.07** | -96 |

The raw extract contains no null values. The cleaned file contains no null values either, and `Billing Amount` is strictly positive in every row.

## Key

| Column | Type | Origin | Definition |
|---|---|---|---|
| `Admission ID` | string | Derived | `ADM-00001` to `ADM-49904`. Assigned after a stable sort on `Date of Admission`, so the identifier runs in chronological order and is unique per row. |

## Source columns

Carried from the Kaggle extract. Where a field is cleaned, the rule is stated in the next section.

| Column | Type | Domain in the cleaned file |
|---|---|---|
| `Name` | string | 39,619 distinct patient names |
| `Age` | integer | 18 to 85 |
| `Gender` | string | `Female`, `Male` |
| `Blood Type` | string | `A+`, `A-`, `AB+`, `AB-`, `B+`, `B-`, `O+`, `O-` |
| `Medical Condition` | string | `Arthritis`, `Asthma`, `Cancer`, `Diabetes`, `Hypertension`, `Obesity` |
| `Date of Admission` | date | 2019-05-08 to 2024-05-07 |
| `Doctor` | string | 39,694 distinct physician names |
| `Hospital` | string | 36,958 distinct hospital names |
| `Insurance Provider` | string | `Aetna`, `Blue Cross`, `Cigna`, `Medicare`, `UnitedHealthcare` |
| `Billing Amount` | float | 9.24 to 52,764.28; sum 1,277,832,227.07; mean 25,605.81; median 25,593.88 |
| `Room Number` | integer | 101 to 500 |
| `Admission Type` | string | `Elective`, `Emergency`, `Urgent` |
| `Discharge Date` | date | 2019-05-09 to 2024-06-06 |
| `Medication` | string | `Aspirin`, `Ibuprofen`, `Lipitor`, `Paracetamol`, `Penicillin` |
| `Test Results` | string | `Abnormal`, `Inconclusive`, `Normal` |

## Derived columns

Computed from the source fields in notebook sections 5.1 to 5.6.

| Column | Type | Derivation |
|---|---|---|
| `Admission Year` | integer | `Date of Admission` year. 2019 to 2024. |
| `Admission Month` | integer | `Date of Admission` month number, 1 to 12. |
| `Admission Month Start` | date | `Date of Admission` truncated to the first day of its month. Used as the grouping key for the 59-month series. |
| `Day of Week` | string | `Date of Admission` day name, held as an ordered category from Monday to Sunday. |
| `Day Type` | string | `Weekend` when `Day of Week` is Saturday or Sunday, otherwise `Weekday`. 35,648 weekday and 14,256 weekend admissions. |
| `Length of Stay` | integer | `Discharge Date` minus `Date of Admission` in whole days. 1 to 30; total 773,516 patient days. |
| `LOS Band` | string | `Length of Stay` cut on edges `[0, 7, 14, 21, 30]` into `1-7 days`, `8-14 days`, `15-21 days`, `22-30 days`. |
| `Billing per Day` | float | `Billing Amount / Length of Stay`, rounded to 2 decimals. 0.95 to 52,211.85. |
| `Billing Tier` | string | `Billing Amount` cut on its own quartiles `[0, q25, q50, q75, inf]` where q25 = 13,297.33, q50 = 25,593.88, q75 = 37,874.63. Labels: `Tier 1 (under $13.3K)`, `Tier 2 ($13.3K to $25.6K)`, `Tier 3 ($25.6K to $37.9K)`, `Tier 4 (over $37.9K)`. Exactly 12,476 rows per tier. |
| `High Cost Flag` | integer | `1` when `Billing Amount >= P90` (45,212.27), otherwise `0`. 4,991 rows are flagged, 10.0% of the file. |
| `Age Group` | string | `Age` cut on edges `[0, 35, 50, 65, 120]` into `Young Adult (18-35)`, `Adult (36-50)`, `Middle-Aged (51-65)`, `Senior (66+)`. |
| `Payer Type` | string | `Government` when `Insurance Provider` is `Medicare`, otherwise `Commercial`. 39,866 commercial and 10,038 government admissions. |

## Cleaning rules applied to source fields

| Field | Rule |
|---|---|
| `Billing Amount` | Rounded to 2 decimals. Rows at or below zero are excluded, which removed 96 unique records carrying -$47,650.40 in net negative billing. |
| `Name`, `Doctor` | Honorifics (`Mr`, `Mrs`, `Ms`, `Miss`, `Dr`) and credentials (`MD`, `DDS`, `DVM`, `PhD`) stripped, then title-cased. `Mc` names and trailing roman numerals are recased (`McDonald`, `II`, `III`, `IV`). |
| `Hospital` | Commas removed, dangling `and` trimmed, legal suffixes (`LLC`, `Ltd`, `Inc`, `PLC`, `Group`) moved to the end, and `X and Sons` normalised to that form. |
| All rows | Exact duplicates removed first (534), then records matching on every column except `Age` (4,966 age-drifted repeats), for 5,500 removed in total. `Age` is excluded from the key because the repeat block was generated with drifted ages. |

## Known limits

`Hospital` and `Doctor` are almost unique per admission: 89.3% of hospitals and 84.3% of doctors appear exactly once, so the file supports population-level analysis and not entity-level benchmarking. There is no patient identifier, so readmissions cannot be measured, and `Billing Amount` is a single figure per episode with no charge-versus-cost split.
