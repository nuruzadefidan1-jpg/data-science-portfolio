# Merging DataFrames

## Project Overview
Join tables with a documented key and verify row counts after a merge.

**Notebook:** [Run the notebook](notebook.ipynb)

## Objective
Demonstrate a one-to-one merge by splitting fields from the same source table.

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
| `reset_index()` | Moves the row index into a column; here it creates a local demonstration key, not an identifier from the dataset. |
| `merge()` | Combines tables by key; choose inner/left/right based on which records must be retained. |
| `validate=` | Checks expected key cardinality and can catch accidental many-to-many row multiplication. |

## Key Findings

The executed notebook reported:

```text
Rows before merge=45,211; rows after validated merge=45,211; unique demonstration keys=45,211.
record_id is an index created for this exercise, not a real customer identifier.
```

## Conclusion
Demonstrate a one-to-one merge by splitting fields from the same source table. The analysis is descriptive and should not be treated as evidence of causation or as a current operational metric.

## Dataset Source
Moro, S., Rita, P., & Cortez, P. (2014). Bank Marketing [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306.

- Source page: [https://archive.ics.uci.edu/dataset/222/bank+marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing)
- Data loader: `UCI Machine Learning Repository via ucimlrepo dataset ID 222`
- License: CC BY 4.0; cite UCI and Moro, Rita, and Cortez (2014).
