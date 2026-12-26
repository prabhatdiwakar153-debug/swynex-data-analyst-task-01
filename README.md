# Task 01 – Clean Transaction Records

**Internship:** Data Analyst Internship – Swynex Technologies  
**Project:** Project-Based Learning, Curriculum V2 / Task 01  
**Prepared by:** Prabhat Diwaker

## What I worked on

For this task, I cleaned the sample retail transaction file supplied with the assignment. The file is a fictional practice dataset. I checked the records for exact duplicates, invalid dates and missing unit prices, then prepared a separate clean CSV and a quality log.

I kept the original CSV unchanged so that the cleaning work can be checked against the input.

## Files included

- `retail-sales-raw.csv` – original input file supplied for the task.
- `data-dictionary.xlsx` – descriptions of the eight fields.
- `validation-template.csv` – original validation template.
- `clean-retail-sales.csv` – cleaned records accepted for use.
- `quarantined-records.csv` – distinct records held out because of an invalid date and/or missing unit price. The reason is shown in the last column.
- `quality-log.csv` – counts and checks from the cleaning process.
- `completed-validation-template.csv` – results for the three required validation cases.
- `clean_records.py` – Python script used to repeat the cleaning steps.

## Steps I followed

1. I opened the raw CSV and checked that it had the eight fields listed in the data dictionary.
2. I checked for exact duplicate rows. I kept the first copy and removed only the repeated copies. I did not remove rows just because their values or amounts looked similar.
3. I checked the `date` field using the `YYYY-MM-DD` format. Rows that did not parse correctly were put in the quarantine file rather than being given a guessed date.
4. I checked `unit_price`. Rows with a missing value were also quarantined.
5. I removed leading and trailing spaces from `category`. I did not change category spelling or capitalisation, because the guide asks for trimming and does not give a standard category mapping.
6. For accepted records, I calculated `sales_amount` as `quantity × unit_price` when `returned` is `0`. For returned records, I set `sales_amount` to `0` so they are not counted as sales.
7. I compared the row counts and recorded the validation results.

## Results

The original file contained **525 rows**. I found **25 exact duplicate rows** and removed the extra copies, leaving **500 distinct rows**.

After duplicate removal, **10 rows** had invalid dates and **8 rows** had a missing `unit_price`. One row had both problems, so the number of unique rows quarantined was **17**, not 18. The clean output therefore contains **483 rows**.

The 483 accepted rows include **444 non-returned records** and **39 returned records**. Sales amounts are calculated for the non-returned records; returned records have a sales amount of zero.

## Validation

I completed the three cases in `completed-validation-template.csv`:

- **T01 – Normal input:** checked the row counts from the supplied dataset.
- **T02 – Missing input:** checked that a missing file produces a clear error instead of an empty output.
- **T03 – Constraint violation:** used a small test fixture containing a valid row, an invalid date and a missing price. The invalid rows were flagged for quarantine.

The evidence descriptions are recorded in the validation file. No screenshots have been added or claimed.

## Assumptions and limitations

- An exact duplicate means every field in the row matches another row. Only extra exact copies were removed.
- Dates were accepted only when they matched `YYYY-MM-DD`. I did not guess or repair invalid dates.
- A row was quarantined if its date was invalid, its `unit_price` was missing, or both.
- Category values were trimmed but not renamed or converted to a common capitalisation.
- Returned records were retained in the clean file, but their `sales_amount` was set to zero.
- This is a fictional practice dataset, not real customer or company transaction data.
- The assignment does not provide a rule for correcting invalid dates or filling missing prices, so those values were not invented.

## How to run the script

Use Python with `pandas` and `numpy` installed. Keep the input CSV and `clean_records.py` in the same folder, then run:

```bash
python clean_records.py retail-sales-raw.csv
```

The script creates the clean CSV, quarantine file and quality log in the current folder. It does not overwrite the original input.

