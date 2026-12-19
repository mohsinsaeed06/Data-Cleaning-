# Data Cleaning Practice

The repository contains cleaning notebooks and raw datasets for cafe sales, financial transactions, hotel bookings, orders and FIFA 21 players. The reports folder contains notes on data-cleaning libraries.

## Inspect a dataset before cleaning

Run the read-only CSV audit from the repository root (Python 3.10+; standard library only):

```sh
python csv_audit.py "Finanicial Transactions Cleaning/dirty_financial_transactions.csv"
python csv_audit.py "Cafe Data Cleaning/dirty_cafe_sales.csv"
```

The JSON report counts data records, columns, malformed records, exact duplicate rows beyond the first occurrence and missing values by column. Missing markers are matched case-insensitively after trimming whitespace. Malformed rows are counted separately, not included in the other counts. A repeated missing marker counts as a missing cell each time it appears. The audit does not correct values or overwrite the source file.

Run the checks with `python -m unittest discover -s tests -v`.

## Notebook setup

Open each notebook from its own dataset folder so the relative CSV paths work. Use a local Python environment and install the packages imported by the notebook (such as pandas, numpy, matplotlib, seaborn, scikit-learn and missingno as needed); do not use the checked-in Windows virtual environment on other machines.
