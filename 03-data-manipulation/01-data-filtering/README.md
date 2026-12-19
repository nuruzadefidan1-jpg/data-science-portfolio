# Data Filtering with Conditions

## Project Overview
Build row filters with AND/OR logic and explain inclusive conditions.

**Notebook:** [Run the notebook](notebook.ipynb)

## Objective
Answer a focused question about older clients and campaign outcomes without changing the source.

## Dataset Description
**Bank Marketing (bank-full variant)** — Direct phone marketing campaign records from a Portuguese bank; the target indicates term-deposit subscription.

- **Why it fits:** This public dataset includes real observations and the fields needed to practice the project method.
- **Source dimensions:** 45,211 rows × 17 columns
- **Columns documented:** 17
- **License:** CC BY 4.0; cite UCI and Moro, Rita, and Cortez (2014).
- **Loading procedure:** UCI Machine Learning Repository via ucimlrepo dataset ID 222; the notebook retrieves it at run time and does not commit a copy.
- **Original source:** [https://archive.ics.uci.edu/dataset/222/bank+marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing)

| Column | Meaning |
|---|---|
| `age` | Client age in years. |
| `job` | Recorded job category. |
| `marital` | Recorded marital status. |
| `education` | Recorded education category. |
| `default` | Whether credit in default was recorded. |
| `balance` | Average yearly balance in euros. |
| `housing` | Whether the client has a housing loan. |
| `loan` | Whether the client has a personal loan. |
| `contact` | Contact communication type. |
| `day_of_week` | Day field supplied by the UCI API; check the source metadata before interpreting it as a calendar date. |
| `month` | Last contact month. |
| `duration` | Last contact duration in seconds. |
| `campaign` | Contacts during this campaign for this client. |
| `pdays` | Days since a previous campaign contact; 999 means no prior contact. |
| `previous` | Contacts before the current campaign. |
| `poutcome` | Outcome of the previous marketing campaign. |
| `y` | Target: whether a term deposit was subscribed (yes/no). |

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
| `loc[]` | Selects by labels and conditions; use it for readable filtering and selected columns. |
| `& and |` | Combine Boolean conditions as AND and OR; wrap each comparison in parentheses because of operator precedence. |
| `median()` | Provides a data-derived threshold; document whether equality is included. |

## Key Findings

The executed notebook reported:

```text
Rows aged 60+: 1,784; among them, subscribed=yes: 600.
Rows matching the OR filter: 24,652.
These are historical records and the filters do not imply causation.
```

## Conclusion
Answer a focused question about older clients and campaign outcomes without changing the source. The analysis is descriptive and should not be treated as evidence of causation or as a current operational metric.

## Dataset Source
Moro, S., Rita, P., & Cortez, P. (2014). Bank Marketing [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306.

- Source page: [https://archive.ics.uci.edu/dataset/222/bank+marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing)
- Data loader: `UCI Machine Learning Repository via ucimlrepo dataset ID 222`
- License: CC BY 4.0; cite UCI and Moro, Rita, and Cortez (2014).
