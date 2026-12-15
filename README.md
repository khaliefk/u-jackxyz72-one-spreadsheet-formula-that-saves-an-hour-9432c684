# One Spreadsheet Formula That Saves an Hour

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/khaliefk/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/khaliefk/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Bounty: https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684

Entry for the make.fun bounty "One Spreadsheet Formula That Saves an Hour".
The text gives one Excel 365 formula (LET + UNIQUE + TOCOL + VSTACK +
XLOOKUP + FILTER + SORTBY) that reconciles a ledger against a bank export
in both directions. Every ID from either side is looked up on both sides,
matched lines drop out, and only the breaks spill: missing from the bank,
bank-only lines, and amount differences, each with its signed difference,
sorted biggest break first. It includes a three-row example table with the
exact spill, a when-to-use line, and an error checklist covering text-vs-
numeric IDs, amounts stored as text, duplicate IDs, sign conventions, and
the row limit.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `/output`, or to `$MAKEFUN_OUTPUT_DIR` when that
environment variable is set.
