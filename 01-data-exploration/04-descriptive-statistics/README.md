# Descriptive Statistics

## Project Overview
Use count, mean, standard deviation, quartiles, and grouped summaries carefully.

**Notebook:** [Run the notebook](notebook.ipynb)

## Objective
Summarize real measurements and compare distributions across cultivar classes.

## Dataset Description
**Wine (chemical analysis)** — Chemical measurements of wines from three cultivars in the same Italian region, with cultivar class labels.

- **Why it fits:** This public dataset includes real observations and the fields needed to practice the project method.
- **Source dimensions:** 178 rows × 14 columns
- **Columns documented:** 14
- **License:** CC BY 4.0; cite UCI and Aeberhard & Forina (1992).
- **Loading procedure:** UCI Machine Learning Repository via ucimlrepo dataset ID 109; the notebook retrieves it at run time and does not commit a copy.
- **Original source:** [https://archive.ics.uci.edu/dataset/109/wine](https://archive.ics.uci.edu/dataset/109/wine)

| Column | Meaning |
|---|---|
| `alcohol` | Alcohol content. |
| `malic_acid` | Malic acid concentration. |
| `ash` | Ash measurement. |
| `alcalinity_of_ash` | Alcalinity of ash measurement. |
| `magnesium` | Magnesium measurement. |
| `total_phenols` | Total phenols concentration. |
| `flavanoids` | Flavanoid concentration. |
| `nonflavanoid_phenols` | Nonflavanoid phenols concentration. |
| `proanthocyanins` | Proanthocyanins concentration. |
| `color_intensity` | Color intensity measurement. |
| `hue` | Hue measurement. |
| `od280/od315_of_diluted_wines` | OD280/OD315 ratio of diluted wine. |
| `proline` | Proline measurement. |
| `class` | Cultivar class label (1, 2, or 3). |

## Tools and Libraries
Python, Jupyter Notebook, pandas, NumPy, Matplotlib, Seaborn, and ucimlrepo. See the repository-level `requirements.txt`.

## Step-by-Step Methodology
1. Retrieve the public source data and print the observed shape and schema.
2. Review the selected fields and state the analysis question.
3. Apply the project technique while preserving the source or making a separate copy.
4. Create and save a labeled chart in [`outputs/analysis.png`](outputs/analysis.png).
5. Print findings from the loaded data and interpret them within the limits of the sample.

## Important Python Functions

| Function or method | What it does and when it is useful |
|---|---|
| `df.describe()` | Computes numerical summaries; use it to understand scale and spread, but remember mean and standard deviation react to outliers. |
| `groupby()` | Splits rows by a label before calculation; use it to compare subgroups with the same measure. |
| `agg()` | Calculates multiple summaries together; its output has hierarchical column labels. |

## Key Findings

The executed notebook reported:

```text
Mean alcohol measurement by class: {1: 13.74, 2: 12.28, 3: 13.15}
Alcohol overall mean=13.00, median=13.05.
```

## Conclusion
Summarize real measurements and compare distributions across cultivar classes. The analysis is descriptive and should not be treated as evidence of causation or as a current operational metric.

## Dataset Source
Aeberhard, S., & Forina, M. (1992). Wine [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5PC7J.

- Source page: [https://archive.ics.uci.edu/dataset/109/wine](https://archive.ics.uci.edu/dataset/109/wine)
- Data loader: `UCI Machine Learning Repository via ucimlrepo dataset ID 109`
- License: CC BY 4.0; cite UCI and Aeberhard & Forina (1992).
