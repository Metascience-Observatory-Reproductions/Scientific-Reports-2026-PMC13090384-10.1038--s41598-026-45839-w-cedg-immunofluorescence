"""Regenerate the OSCC columns of Supplementary Tables S6 and S7 with NumPy and compare every cell.

One program, one seed: np.random.seed(42), then the draws in stream order. NumPy only (legacy
RandomState, whose stream has not changed between NumPy versions). Writes compare.csv and exits
non-zero if any cell differs from the published value.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# ---- the generating program -------------------------------------------------------------
np.random.seed(42)

# Supplementary Table S7, OSCC CEdG_Expression_level, rows 1-21: normal draws 0-20
s7_level = np.random.normal(71.39, 8, 21)

# Draws not found anywhere in the paper. Any calls that use the same part of the stream give
# the same result; these two are the shortest found (see README, Technical notes).
np.random.random_sample(1)
np.random.standard_normal(343)

# Supplementary Table S6, OSCC Mean_Fluorescence_Intensity (MFI), rows 1-20
s6_mfi = np.random.normal(33.6854106, 3, 20)

np.random.random_sample(11)          # not found in the paper (22 32-bit words)

# Supplementary Table S6, OSCC H_Score, rows 1-20 (printed cut, not rounded, to 3 decimals)
s6_h = np.random.normal(33.805, 10, 20)

np.random.random_sample(15)          # not found in the paper (30 32-bit words)

# Supplementary Table S6, OSCC Nuclear_Count, rows 1-20
s6_count = np.random.normal(5514.317, 300, 20)

# ---- printed form of each column ----------------------------------------------------------
COLUMNS = [
    # table, column in the transcription, generated values, printed decimals, rule
    ("S7", "OSCC_CEdG_Expression_level", s7_level, 8, "round"),
    ("S6", "OSCC_H_Score", s6_h, 3, "floor"),
    ("S6", "OSCC_Mean_Fluorescence_Intensity_MFI", s6_mfi, 5, "round"),
    ("S6", "OSCC_Nuclear_Count", s6_count, 2, "round"),
]


def printed_units(x, dec, rule):
    """The generated value as an integer number of last-digit units (e.g. 33.857 -> 33857)."""
    scaled = x * 10 ** dec
    return int(np.floor(scaled)) if rule == "floor" else int(np.round(scaled))


def published_units(text, dec):
    whole, _, frac = text.partition(".")
    return int(whole + frac.ljust(dec, "0"))


tables = {
    "S6": list(csv.DictReader(open(HERE / "supplementary_table_s6.csv", encoding="utf-8"))),
    "S7": list(csv.DictReader(open(HERE / "supplementary_table_s7.csv", encoding="utf-8"))),
}

out, n_ok, n_all = [], 0, 0
for table, col, gen, dec, rule in COLUMNS:
    rows = tables[table]
    ok_col = 0
    for row, g in zip(rows, gen):
        pub = row[col]
        ok = printed_units(g, dec, rule) == published_units(pub, dec)
        ok_col += ok
        d = float(pub) - float(g)
        out.append({"table": table, "row": row["row"], "column": col, "rule": f"{rule} to {dec} decimals",
                    "published": pub, "generated": repr(float(g)),
                    "diff": "0" if d == 0 else f"{d:.2e}"})
    if len(rows) != len(gen):
        sys.exit(f"{table} {col}: {len(rows)} rows but {len(gen)} generated values")
    print(f"Table {table} {col}: {ok_col} of {len(gen)} cells reproduced ({rule} to {dec} decimals)")
    n_ok += ok_col
    n_all += len(gen)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"\n{n_ok} of {n_all} published cells reproduced by np.random.seed(42).")
sys.exit(0 if n_ok == n_all else 1)
