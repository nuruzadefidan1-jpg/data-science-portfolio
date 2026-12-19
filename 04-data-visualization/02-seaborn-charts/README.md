# Seaborn Charts: Scatter, Distribution, Box Plot, and Correlation Heatmap

## Project Overview
Use Seaborn to compare numeric relationships, group distributions, and a correlation matrix.

**Notebook:** [Run the notebook](notebook.ipynb)

## Objective
Create a compact chart gallery that compares penguin measurements while making group structure and chart limits visible.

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
| `sns.scatterplot()` | Shows paired measurements and can color points by category. |
| `sns.histplot()` | Displays distributions by group; density normalization supports shape comparison when group sizes differ. |
| `sns.boxplot()` | Compares medians and quartiles by category; points beyond whiskers need context. |
| `DataFrame.corr()` | Calculates pairwise numeric correlation; it does not imply cause. |
| `sns.heatmap()` | Maps a numeric matrix to color and annotations; the legend scale should be labeled. |

## Key Findings

The executed notebook reported:

```text
Complete records for the plotted fields: 342; overall flipper-length/body-mass Pearson correlation=0.87.
The species-colored panels help reveal group structure; correlation is descriptive, not causal.
```

## Conclusion
Create a compact chart gallery that compares penguin measurements while making group structure and chart limits visible. The analysis is descriptive and should not be treated as evidence of causation or as a current operational metric.

## Dataset Source
Gorman, K. B., Williams, T. D., & Fraser, W. R. (2014). Ecological sexual dimorphism and environmental variability within a community of Antarctic penguins. PLOS ONE, 9(3), e90081. https://doi.org/10.1371/journal.pone.0090081

- Source page: [https://allisonhorst.github.io/palmerpenguins/](https://allisonhorst.github.io/palmerpenguins/)
- Data loader: `https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv`
- License: CC0 1.0 (data); attribution is still encouraged.
