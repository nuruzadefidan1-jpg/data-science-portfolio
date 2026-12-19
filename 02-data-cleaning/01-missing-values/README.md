# Missing Values Detection

## Project Overview
Measure missingness by column and row before deciding what to do.

**Notebook:** [Run the notebook](notebook.ipynb)

## Objective
Locate missing observations and describe their share without deleting anything.

## Dataset Description
**Palmer Penguins (simplified table)** — Field measurements for three penguin species collected in the Palmer Archipelago, Antarctica.

- **Why it fits:** This public dataset includes real observations and the fields needed to practice the project method.
- **Source dimensions:** 344 rows × 7 columns
- **Columns documented:** 7
- **License:** CC0 1.0 (data); attribution is still encouraged.
- **Loading procedure:** https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv; the notebook retrieves it at run time and does not commit a copy.
- **Original source:** [https://allisonhorst.github.io/palmerpenguins/](https://allisonhorst.github.io/palmerpenguins/)

| Column | Meaning |
|---|---|
| `species` | Penguin species: Adelie, Chinstrap, or Gentoo. |
| `island` | Palmer Archipelago island where the penguin was observed. |
| `bill_length_mm` | Bill (culmen) length in millimeters. |
| `bill_depth_mm` | Bill (culmen) depth in millimeters. |
| `flipper_length_mm` | Flipper length in millimeters. |
| `body_mass_g` | Body mass in grams. |
| `sex` | Recorded sex; some observations are missing. |

## Tools and Libraries
Python, Jupyter Notebook, pandas, NumPy, Matplotlib, Seaborn. See the repository-level `requirements.txt`.

## Step-by-Step Methodology
1. Retrieve the public source data and print the observed shape and schema.
2. Review the selected fields and state the analysis question.
3. Apply the project technique while preserving the source or making a separate copy.
4. Create and save a labeled chart in [`outputs/analysis.png`](outputs/analysis.png).
5. Print findings from the loaded data and interpret them within the limits of the sample.

## Important Python Functions

| Function or method | What it does and when it is useful |
|---|---|
| `df.isnull()` | Creates a Boolean mask where True means missing; use it before choosing a treatment. |
| `df.isnull().sum()` | Counts missing cells in each column because True adds as 1; row or table totals need an axis or a second sum. |
| `mean() on a Boolean mask` | Returns the share of True values; multiplying by 100 produces a percent. |

## Key Findings

The executed notebook reported:

```text
Total missing cells: 19; columns with missing cells: 5.
Missing cells by column: {'bill_length_mm': 2, 'bill_depth_mm': 2, 'flipper_length_mm': 2, 'body_mass_g': 2, 'sex': 11}
Detection alone does not justify dropping rows or columns.
```

## Conclusion
Locate missing observations and describe their share without deleting anything. The analysis is descriptive and should not be treated as evidence of causation or as a current operational metric.

## Dataset Source
Gorman, K. B., Williams, T. D., & Fraser, W. R. (2014). Ecological sexual dimorphism and environmental variability within a community of Antarctic penguins. PLOS ONE, 9(3), e90081. https://doi.org/10.1371/journal.pone.0090081

- Source page: [https://allisonhorst.github.io/palmerpenguins/](https://allisonhorst.github.io/palmerpenguins/)
- Data loader: `https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv`
- License: CC0 1.0 (data); attribution is still encouraged.
