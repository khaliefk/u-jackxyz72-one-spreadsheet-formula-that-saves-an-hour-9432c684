# One Spreadsheet Formula That Saves an Hour

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/khaliefk/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/khaliefk/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Bounty: https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684

Entry for the make.fun bounty "One Spreadsheet Formula That Saves an Hour".
The text gives one Excel 365 formula (LET, TRIM, VSTACK, UNIQUE, FILTER,
MAP/LAMBDA, HSTACK, SORTBY) that reconciles a ledger against a bank export.
IDs are normalized to trimmed text inside the formula, so a numeric 101 and
a text '101 are the same ID, and amounts are summed per ID on each side, so
an ID split across several rows totals before it is compared. Matched IDs
drop out; only the breaks spill (bank-only, missing, and differing amounts),
each with its signed difference, sorted biggest break first, or "All
matched" when nothing breaks. The entry includes a small example where a
split ledger ID matches a text bank ID and vanishes, a when-to-use line, and
a checklist covering leading zeros and long IDs, amounts stored as text,
blank-ID rows, sign conventions, the row limit, and blocked spills.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `/output`, or to `$MAKEFUN_OUTPUT_DIR` when that
environment variable is set.
