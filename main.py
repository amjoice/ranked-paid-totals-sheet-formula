"""Writes the entry text for the make.fun spreadsheet-formula bounty."""

import os

ENTRY = """Ranked Paid Totals, No Pivot Table (Sheets)

Paste in E2:
=QUERY(A2:C,"select A, sum(C) where B='Paid' and A is not null group by A order by sum(C) desc label A 'Customer', sum(C) 'Paid total'",0)

Example (A Customer|B Status|C $):
Ana|Paid|120
Ben|Paid|80
Ana|Pending|50
Ana|Paid|30
Ben|Paid|20
Cia|Paid|200
Result (E2:F5):
Customer|Paid total
Cia|200
Ana|150
Ben|100

When to use: month-end, turning thousands of raw order rows into ranked paid totals per customer; one spill replaces a pivot table, filtering unpaid rows and sorting, and picks up new rows itself.

Error checklist:
- #REF!: spill blocked; clear cells below/right of E2.
- Total too low: amounts pasted as text ("$120") are dropped silently; test =ISNUMBER(C2), reformat as numbers.
- Header in output: data starts row 2; keep A2:C with final 0 (A1:C needs 1).
- Customer missing: status must be exactly Paid; "Paid " (trailing space) never matches. Use a dropdown or TRIM B.
- Blank rows: A is not null excludes them; keep it.
"""


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
