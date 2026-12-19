# Data Science Portfolio

A practical, continuously growing portfolio of small Data Science exercises. Each project uses public data, explains its methods in plain English, and includes a runnable notebook with analysis, a chart, findings, and a conclusion.

> This portfolio documents learning projects. It does not claim professional employment, certificates, or achievements.

## About This Portfolio

The projects build core skills in data exploration, cleaning, manipulation, visualization, NumPy, statistics, and business analysis. Each exercise has its own folder so it can be studied and run independently. Notebooks retrieve public data at run time; dataset files are not bundled.

## Technical Skills

- **Python:** readable scripts, functions, data structures, and notebook workflows
- **Pandas:** inspection, missing values, duplicates, filtering, sorting, grouping, aggregation, joins, and transformation
- **NumPy:** arrays, vectors, matrices, indexing, reshaping, and statistics
- **Visualization:** Matplotlib and Seaborn charts with labels and interpretations
- **Analysis:** exploratory data analysis, descriptive statistics, and business question framing
- **Communication:** dataset provenance, limitations, findings, and reproducible steps

## Tools and Libraries

Python 3.10+, Jupyter, pandas, NumPy, Matplotlib, Seaborn, and ucimlrepo. Setup: `python -m pip install -r requirements.txt`. Open a project's notebook and run all cells from top to bottom. Internet access is required to retrieve the linked public datasets. Run `python scripts/validate_portfolio.py` to check the project structure, chart files, Markdown sections, and notebook Python syntax.

## Project Categories

### 01 Data Exploration
- [Dataset Inspection with Pandas](01-data-exploration/01-dataset-inspection/README.md) — Load a real dataset, inspect rows, columns, metadata, and preview records.
- [Understanding Data Types](01-data-exploration/02-understanding-data-types/README.md) — Distinguish numeric measurements, categories, text, and missing values.
- [Dataset Shape and Dimensions](01-data-exploration/03-dataset-dimensions/README.md) — Read DataFrame dimensions and connect them to NumPy array dimensions.
- [Descriptive Statistics](01-data-exploration/04-descriptive-statistics/README.md) — Use count, mean, standard deviation, quartiles, and grouped summaries carefully.
- [Unique Values and Value Counts](01-data-exploration/05-unique-values-analysis/README.md) — Inspect categories, levels, and their frequencies.

### 02 Data Cleaning
- [Missing Values Detection](02-data-cleaning/01-missing-values/README.md) — Measure missingness by column and row before deciding what to do.
- [Handling Missing Values](02-data-cleaning/02-handling-missing-values/README.md) — Compare median, mean, and mode imputation while preserving a raw copy.
- [Duplicate Detection](02-data-cleaning/03-duplicate-detection/README.md) — Identify exact duplicate rows and remove them only after an explicit decision.
- [Outlier Detection with IQR](02-data-cleaning/05-outlier-detection/README.md) — Calculate IQR fences and inspect potential outliers without automatic deletion.
- [Data Type Correction](02-data-cleaning/04-data-type-correction/README.md) — Use schema checks and categorical conversion when labels have a known finite set.

### 03 Data Manipulation
- [Data Filtering with Conditions](03-data-manipulation/01-data-filtering/README.md) — Build row filters with AND/OR logic and explain inclusive conditions.
- [Sorting and Selecting Data](03-data-manipulation/02-data-sorting/README.md) — Select columns, sort rows, and interpret the resulting subset.
- [GroupBy and Aggregation](03-data-manipulation/04-groupby-aggregation/README.md) — Group business observations and calculate counts and subscription rates.
- [Data Transformation](03-data-manipulation/05-data-transformation/README.md) — Create documented features and derive rates from raw fields.
- [Merging DataFrames](03-data-manipulation/06-merging-dataframes/README.md) — Join tables with a documented key and verify row counts after a merge.

### 04 Data Visualization
- [Matplotlib Charts: Bar, Line, Histogram, Box Plot, and Pie Chart](04-data-visualization/01-matplotlib-charts/README.md) — Build several labeled Matplotlib charts and choose chart forms that fit categorical, time-ordered, and numeric data.
- [Seaborn Charts: Scatter, Distribution, Box Plot, and Correlation Heatmap](04-data-visualization/02-seaborn-charts/README.md) — Use Seaborn to compare numeric relationships, group distributions, and a correlation matrix.

### 05 NumPy and Statistics
- [NumPy Arrays, Vectors, and Matrices](05-numpy-and-statistics/01-numpy-arrays/README.md) — Create arrays from real numeric observations and inspect dimensionality and shape.
- [Statistical Analysis: Mean, Median, and Standard Deviation](05-numpy-and-statistics/05-statistical-analysis/README.md) — Calculate center and spread and compare statistics across groups.

### 06 Real-World Data Analysis
- [Bank Marketing Exploratory Data Analysis](06-real-world-data-analysis/01-banking-data-exploration/README.md) — Translate a business question into descriptive rates and clear visual summaries.

## Dataset Sources

Public datasets were selected from the Palmer Penguins project and the UCI Machine Learning Repository. Each project README records the purpose, dimensions, column meanings, license, source URL, and loading procedure. No private customer records or credentials are included.

| Dataset | Source dimensions | Original source | License |
|---|---|---|---|
| Palmer Penguins (simplified table) | 344 rows × 7 columns | [https://allisonhorst.github.io/palmerpenguins/](https://allisonhorst.github.io/palmerpenguins/) | CC0 1.0 (data); attribution is still encouraged. |
| Bank Marketing (bank-full variant) | 45,211 rows × 17 columns | [https://archive.ics.uci.edu/dataset/222/bank+marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing) | CC BY 4.0; cite UCI and Moro, Rita, and Cortez (2014). |
| Wine (chemical analysis) | 178 rows × 14 columns | [https://archive.ics.uci.edu/dataset/109/wine](https://archive.ics.uci.edu/dataset/109/wine) | CC BY 4.0; cite UCI and Aeberhard & Forina (1992). |

Sampling: no rows are sampled in these projects. The notebooks load the listed public tables or, for UCI data, retrieve them through `ucimlrepo`. The full source dimensions are stated above; notebook output reports the dimensions observed at run time.

## Learning Roadmap

1. Inspect a dataset before making decisions.
2. Treat missingness, duplicates, and unusual values with evidence and context.
3. Transform and summarize data to answer clear questions.
4. Select charts that match the data and explain what they reveal.
5. Use arrays and statistics to understand numerical representations.
6. Apply the same habits to a historical banking business dataset without making causal claims.

## Project Completion Tracker

| Project | Notebook and guide | Status |
|---|---|---|
| Dataset Inspection with Pandas | [Dataset Inspection with Pandas](01-data-exploration/01-dataset-inspection/README.md) | Complete |
| Understanding Data Types | [Understanding Data Types](01-data-exploration/02-understanding-data-types/README.md) | Complete |
| Dataset Shape and Dimensions | [Dataset Shape and Dimensions](01-data-exploration/03-dataset-dimensions/README.md) | Complete |
| Descriptive Statistics | [Descriptive Statistics](01-data-exploration/04-descriptive-statistics/README.md) | Complete |
| Unique Values and Value Counts | [Unique Values and Value Counts](01-data-exploration/05-unique-values-analysis/README.md) | Complete |
| Missing Values Detection | [Missing Values Detection](02-data-cleaning/01-missing-values/README.md) | Complete |
| Handling Missing Values | [Handling Missing Values](02-data-cleaning/02-handling-missing-values/README.md) | Complete |
| Duplicate Detection | [Duplicate Detection](02-data-cleaning/03-duplicate-detection/README.md) | Complete |
| Outlier Detection with IQR | [Outlier Detection with IQR](02-data-cleaning/05-outlier-detection/README.md) | Complete |
| Data Type Correction | [Data Type Correction](02-data-cleaning/04-data-type-correction/README.md) | Complete |
| Data Filtering with Conditions | [Data Filtering with Conditions](03-data-manipulation/01-data-filtering/README.md) | Complete |
| Sorting and Selecting Data | [Sorting and Selecting Data](03-data-manipulation/02-data-sorting/README.md) | Complete |
| GroupBy and Aggregation | [GroupBy and Aggregation](03-data-manipulation/04-groupby-aggregation/README.md) | Complete |
| Data Transformation | [Data Transformation](03-data-manipulation/05-data-transformation/README.md) | Complete |
| Merging DataFrames | [Merging DataFrames](03-data-manipulation/06-merging-dataframes/README.md) | Complete |
| Matplotlib Charts: Bar, Line, Histogram, Box Plot, and Pie Chart | [Matplotlib Charts: Bar, Line, Histogram, Box Plot, and Pie Chart](04-data-visualization/01-matplotlib-charts/README.md) | Complete |
| Seaborn Charts: Scatter, Distribution, Box Plot, and Correlation Heatmap | [Seaborn Charts: Scatter, Distribution, Box Plot, and Correlation Heatmap](04-data-visualization/02-seaborn-charts/README.md) | Complete |
| NumPy Arrays, Vectors, and Matrices | [NumPy Arrays, Vectors, and Matrices](05-numpy-and-statistics/01-numpy-arrays/README.md) | Complete |
| Statistical Analysis: Mean, Median, and Standard Deviation | [Statistical Analysis: Mean, Median, and Standard Deviation](05-numpy-and-statistics/05-statistical-analysis/README.md) | Complete |
| Bank Marketing Exploratory Data Analysis | [Bank Marketing Exploratory Data Analysis](06-real-world-data-analysis/01-banking-data-exploration/README.md) | Complete |

All 20 listed notebooks are included. The chart in each project's `outputs/` folder is generated when its notebook runs.

## Contact

- GitHub: [@nuruzadefidan1-jpg](https://github.com/nuruzadefidan1-jpg)
- Contact details: add a preferred professional contact method when ready.
