# Unique Values and Value Counts

## Project Overview
Inspect categories, levels, and their frequencies.

**Notebook:** [Run the notebook](notebook.ipynb)

## Objective
Find the category levels in each label field and understand how frequent they are.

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
| `nunique()` | Counts distinct values; by default it excludes missing values. |
| `value_counts()` | Counts each value from most to least common; set dropna=False to display missing values too. |
| `rename_axis()` | Names the output index so a displayed frequency table is easier to read. |

## Key Findings

The executed notebook reported:

```text
Unique category counts: {'species': 3, 'island': 3, 'sex': 2}
Species record counts: {'Adelie': 152, 'Gentoo': 124, 'Chinstrap': 68}
```

## Conclusion
Find the category levels in each label field and understand how frequent they are. The analysis is descriptive and should not be treated as evidence of causation or as a current operational metric.

## Dataset Source
Gorman, K. B., Williams, T. D., & Fraser, W. R. (2014). Ecological sexual dimorphism and environmental variability within a community of Antarctic penguins. PLOS ONE, 9(3), e90081. https://doi.org/10.1371/journal.pone.0090081

- Source page: [https://allisonhorst.github.io/palmerpenguins/](https://allisonhorst.github.io/palmerpenguins/)
- Data loader: `https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv`
- License: CC0 1.0 (data); attribution is still encouraged.
