# Data Cleaning and Preprocessing Using Python
## Data Analyst Internship — Task 1

This project uses the uploaded Marketing Campaign dataset.

### Files
- `original_marketing_campaign.csv` — untouched copy of the uploaded source.
- `raw_data_with_mistakes.csv` — separate practice copy with documented intentional data-quality issues.
- `cleaned_data.csv` — cleaned output.
- `cleaned_data_without_data.csv` — final output with missing values handled.
- `cleaning_script.py` — reproducible pandas cleaning script.
- `data_quality_profile.csv` — original per-column quality profile.
- `CHANGES_SUMMARY.md` — cleaning log and notes.
- `screenshots/` — visual evidence and previews.

### Dataset overview
- Original rows: 2240
- Original columns: 29
- Missing values: 24
- Exact duplicate rows: 0

### Run the script
Install dependencies:
```bash
pip install pandas numpy
```
Run from this folder:
```bash
python cleaning_script.py
```

### Important
The original upload already has 24 missing Income values, but no exact duplicate rows. The practice raw file adds three duplicates and a few controlled formatting issues for demonstration. The untouched original is included separately.
