"""Consistency checks on Supplementary Tables S6 and S7 that need no generator, plus the
searches behind the README's "not reproduced" statements. Prints numbered observations."""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
S6 = list(csv.DictReader(open(HERE / "supplementary_table_s6.csv", encoding="utf-8")))
S7 = list(csv.DictReader(open(HERE / "supplementary_table_s7.csv", encoding="utf-8")))


def col(rows, c):
    return np.array([float(r[c]) for r in rows])


def ms(x):
    return f"{x.mean():.2f} ± {x.std(ddof=1):.2f} (n = {len(x)})"


print("1. Table 2 / Supplementary Table S3 (\"Measured value (Mean ± SD)\") against the tables' own values")
pairs = [
    ("Nuclei count, OSCC", "4,706 ± 77.60", col(S6, "OSCC_Nuclear_Count"), "S6 OSCC_Nuclear_Count"),
    ("Nuclei count, NO", "14.30 ± 14.57", col(S6, "NO_Nuclear_Count"), "S6 NO_Nuclear_Count"),
    ("Total MFI, OSCC", "34.14 ± 27.03", col(S6, "OSCC_Mean_Fluorescence_Intensity_MFI"), "S6 OSCC MFI"),
    ("Total MFI, NO", "3.18 ± 3.91", col(S6, "NO_Mean_Fluorescence_Intensity_MFI"), "S6 NO MFI"),
    ("N-MFI, OSCC", "71.39 ± 9.42", col(S7, "OSCC_CEdG_Expression_level"), "S7 OSCC CEdG_Expression_level"),
    ("N-MFI, NO", "10.52 ± 1.60", col(S7, "NO_CEdG_Expression_level"), "S7 NO CEdG_Expression_level"),
    ("H-score, OSCC", "26.51", col(S6, "OSCC_H_Score"), "S6 OSCC_H_Score"),
    ("H-score, NO", "9.78", col(S6, "NO_H_Score"), "S6 NO_H_Score"),
]
for name, printed, x, src in pairs:
    print(f"   {name:20s} printed {printed:15s} {src}: {ms(x)}")
print(f"   (S6 NO_H_Score and NO_Nuclear_Count swapped: H-score NO {ms(col(S6, 'NO_Nuclear_Count'))}, "
      f"nuclei count NO {ms(col(S6, 'NO_H_Score'))})")

print("\n2. The S7 generator's centre is Table 2's OSCC N-MFI mean")
x = col(S7, "OSCC_CEdG_Expression_level")
print(f"   normal(71.39, 8, 21) reproduces S7; Table 2 prints N-MFI 71.39 ± 9.42; the column itself is {ms(x)}")
print(f"   first 20 rows only: {ms(x[:20])}")

print("\n3. Numbers of rows against the stated n")
print(f"   S6: {len(S6)} rows per group; S7: {len(S7)} rows per group; Methods: 20 cases and 20 matched normal "
      f"biopsies; Fig. 6 and 7 captions and Table S3 footnote: n = 6 per group")

print("\n4. S6's NO MFI column is S7's NO CEdG_Expression_level column")
a = [r["NO_Mean_Fluorescence_Intensity_MFI"] for r in S6]
b = [r["NO_CEdG_Expression_level"] for r in S7]
same = sum(p == q for p, q in zip(a, b))
print(f"   {same} of {len(a)} S6 rows equal S7 rows 1-{len(a)} as printed; S7 has one more row: {b[len(a):]}")
print("   The OSCC columns differ: S6 OSCC MFI is 27.9-39.1, S7 OSCC CEdG_Expression_level is "
      f"{x.min():.1f}-{x.max():.1f}")

print("\n5. Table 2's N/C-MFI equals the ratio of its own N-MFI and C-MFI means")
print(f"   OSCC 71.39 / 21.28 = {71.39 / 21.28:.3f} (printed 3.36 ± 0.79); "
      f"NO 10.52 / 3.06 = {10.52 / 3.06:.3f} (printed 3.44 ± 0.92)")

print("\n6. Two-tailed Student's t-tests, OSCC vs NO, on S6 (Fig. 6 caption: p = 0.0001 for each)")
for lab, o, n in [("Nuclear count", "OSCC_Nuclear_Count", "NO_Nuclear_Count"),
                  ("MFI", "OSCC_Mean_Fluorescence_Intensity_MFI", "NO_Mean_Fluorescence_Intensity_MFI"),
                  ("H-score", "OSCC_H_Score", "NO_H_Score"),
                  ("H-score (NO column as plotted in Fig. 6)", "OSCC_H_Score", "NO_Nuclear_Count")]:
    t = stats.ttest_ind(col(S6, o), col(S6, n))
    print(f"   {lab}: t = {t.statistic:.2f}, p = {t.pvalue:.2e}")
t = stats.ttest_ind(col(S7, "OSCC_CEdG_Expression_level"), col(S7, "NO_CEdG_Expression_level"))
print(f"   S7 nuclear, OSCC vs NO: t = {t.statistic:.2f}, p = {t.pvalue:.2e}")

print("\n7. How tightly the printed digits fix each column's constants (value = a + b * z, b fixed)")
ev = np.random.RandomState(42).standard_normal(500)
rs = np.random.RandomState(42)
rs.random_sample(1)
od = rs.standard_normal(500)


def interval(pub, z, b, step, rule):
    lo, hi = (pub, pub + step) if rule == "floor" else (pub - step / 2, pub + step / 2)
    return (lo - b * z).max(), (hi - b * z).min()


for lab, c, z, b, step, rule in [
        ("S6 OSCC_H_Score, cut to 3 decimals", "OSCC_H_Score", ev[402:422], 10, 1e-3, "floor"),
        ("S6 OSCC_H_Score, rounded to 3 decimals", "OSCC_H_Score", ev[402:422], 10, 1e-3, "round"),
        ("S6 OSCC MFI, rounded to 5 decimals", "OSCC_Mean_Fluorescence_Intensity_MFI", od[360:380], 3, 1e-5, "round"),
        ("S6 OSCC_Nuclear_Count, rounded to 2 decimals", "OSCC_Nuclear_Count", od[420:440], 300, 1e-2, "round")]:
    lo, hi = interval(col(S6, c), z, b, step, rule)
    print(f"   {lab}: b = {b}, a in [{lo:.7f}, {hi:.7f}]")
lo, hi = interval(x, ev[:21], 8, 1e-8, "round")
print(f"   S7 OSCC, rounded to 8 decimals: b = 8, a in [{lo:.9f}, {hi:.9f}]")

print("\n8. Other columns: no seed-42 NumPy block found")
s4 = list(csv.DictReader(open(HERE / "screen" / "inputs" / "supplementary_table_s4.csv", encoding="utf-8")))[:20]
cands = {c: [r[c] for r in s4] for c in s4[0] if c != "row"}
cands.update({c: [r[c] for r in S6] for c in ("NO_H_Score", "NO_Mean_Fluorescence_Intensity_MFI", "NO_Nuclear_Count")})
streams = {"normal, even": np.random.RandomState(42).standard_normal(3000), "normal, odd": None,
           "uniform": np.random.RandomState(42).random_sample(3000)}
rs = np.random.RandomState(42)
rs.random_sample(1)
streams["normal, odd"] = rs.standard_normal(3000)
for c, v in cands.items():
    y = np.array(v, float)
    dec = max(len(s.split(".")[1]) if "." in s else 0 for s in v)
    best = None
    for nm, s in streams.items():
        win = np.lib.stride_tricks.sliding_window_view(s, 20)
        zc = win - win.mean(1, keepdims=True)
        bb = zc @ (y - y.mean()) / (zc ** 2).sum(1)
        resid = np.abs((y - y.mean()) - bb[:, None] * zc).max(1)
        k = int(resid.argmin())
        if best is None or resid[k] < best[0]:
            best = (resid[k], nm, k)
    print(f"   {c}: best a + b*draw fit over draws 0-2979 leaves {best[0]:.3g} "
          f"(half a printed step: {0.5 * 10 ** -dec:g}) at {best[1]} {best[2]}")
print("   rngdetect screen of the same columns (S4 rows 1-20 in four files, S6 NO columns): no hits; see screen/")

print("\n9. Fig. 6 and Fig. 7 against the tables (figure_comparison.csv, written by make_overlays.py)")
fc = list(csv.DictReader(open(HERE / "figure_comparison.csv", encoding="utf-8")))
for fig in ("Fig. 6", "Fig. 7"):
    for panel in dict.fromkeys(r["panel"] for r in fc if r["figure"] == fig):
        for g in dict.fromkeys(r["group"] for r in fc if r["figure"] == fig and r["panel"] == panel):
            rr = [r for r in fc if r["figure"] == fig and r["panel"] == panel and r["group"] == g]
            if rr[0]["agrees"] == "not readable":
                print(f"   {fig} {panel}, {g} ({rr[0]['file_column']}): too close to 0 to read")
                continue
            yes = sum(r["agrees"] == "yes" for r in rr)
            worst = max(rr, key=lambda r: abs(float(r["diff"])))
            print(f"   {fig} {panel}, {g} ({rr[0]['file_column']}): {yes} of {len(rr)} statistics agree "
                  f"(±{rr[0]['tolerance']}); largest difference {worst['statistic']} {worst['diff']}")
