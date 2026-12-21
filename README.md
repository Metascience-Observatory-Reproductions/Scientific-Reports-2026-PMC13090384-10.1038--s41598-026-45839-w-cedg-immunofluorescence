# Reproducing data in "N²-(1-carboxyethyl)-2′-deoxyguanosine as a genotoxic glycation marker associated with chromatin architectural alterations in oral squamous cell carcinoma" with a random number generator

**Summary**

- All 81 OSCC values in Supplementary Tables S6 and S7 are reproduced exactly by NumPy's legacy generator with `np.random.seed(42)`. That is 20 H-scores, 20 mean fluorescence intensities and 20 nuclear counts in S6, plus 21 nuclear CEdG expression levels in S7.
- One program makes all four columns: `normal(71.39, 8, 21)` for S7 first, then normal draws with SD 3, 10 and 300 for the S6 MFI, H-score and nuclear-count columns, from later parts of the same stream.
- The supplement calls both tables "Raw Data (extracted from H&E image by image J)". The Methods say these metrics "were quantified using imageJ software". The paper does not say that any values were simulated.
- The centre of the S7 recipe, 71.39, is the OSCC nuclear MFI mean printed in Table 2 ("71.39 ± 9.42").
- Fig. 6 plots the S6 values, 20 per group: 26 of 26 box statistics that can be measured match S6. Its caption says n = 6 per group. Fig. 7 does not match S7.

**Paper.** Khan G., Waraich R. S., Khan H., Ahmed R. Z. "N²-(1-carboxyethyl)-2′-deoxyguanosine as a
genotoxic glycation marker associated with chromatin architectural alterations in oral squamous cell
carcinoma." *Scientific Reports* 2026; 16: 12715.
[doi:10.1038/s41598-026-45839-w](https://doi.org/10.1038/s41598-026-45839-w) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13090384).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the paper's Supplementary Information PDF,
   `41598_2026_45839_MOESM1_ESM.pdf`. It is linked under "Supplementary Information" on
   [the article page](https://doi.org/10.1038/s41598-026-45839-w) and on
   [Europe PMC](https://europepmc.org/article/PMC/PMC13090384).
   - **Page 6, Supplementary Table S6:** the three OSCC columns `H_Score`,
     `Mean_Fluorescence_Intensity (MFI)` and `Nuclear_Count`, rows 1–20.
   - **Page 7, Supplementary Table S7:** the OSCC column `CEdG_Expression_level`, rows 1–21.
   - `supplementary_table_s6.csv` and `supplementary_table_s7.csv` in this repository transcribe
     both tables in full, with both groups and all rows.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Scientific-Reports-2026-PMC13090384-10.1038--s41598-026-45839-w-cedg-immunofluorescence.git
   cd Scientific-Reports-2026-PMC13090384-10.1038--s41598-026-45839-w-cedg-immunofluorescence
   ```
3. **Install.** You need Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` generator, whose stream has not changed between
   NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Table S7 OSCC_CEdG_Expression_level: 21 of 21 cells reproduced (round to 8 decimals)
   Table S6 OSCC_H_Score: 20 of 20 cells reproduced (floor to 3 decimals)
   Table S6 OSCC_Mean_Fluorescence_Intensity_MFI: 20 of 20 cells reproduced (round to 5 decimals)
   Table S6 OSCC_Nuclear_Count: 20 of 20 cells reproduced (round to 2 decimals)

   81 of 81 published cells reproduced by np.random.seed(42).
   ```
   A successful run ends with `81 of 81 ...` and exits with status 0. It writes `compare.csv`,
   which has the published value, the generated value and the difference for every cell.
5. **Check it by hand, without this repository's code.** Paste this into a Python session:
   ```python
   import numpy as np
   np.random.seed(42)
   s7 = np.random.normal(71.39, 8, 21)
   print(np.round(s7[:3], 8))
   np.random.random_sample(1); np.random.standard_normal(343)
   mfi = np.random.normal(33.6854106, 3, 20)
   print(np.round(mfi[:3], 5))
   ```
   It prints `[75.36371322 70.28388559 76.5715083 ]` and `[37.28665 39.13367 33.35261]`.

   | printed value | published cell |
   |---|---|
   | 75.36371322 | Table S7, OSCC `CEdG_Expression_level`, row 1 |
   | 70.28388559 | Table S7, OSCC `CEdG_Expression_level`, row 2 |
   | 76.5715083 | Table S7, OSCC `CEdG_Expression_level`, row 3 |
   | 37.28665 | Table S6, OSCC `Mean_Fluorescence_Intensity (MFI)`, row 1 |
   | 39.13367 | Table S6, OSCC `Mean_Fluorescence_Intensity (MFI)`, row 2 |

## Tables S6 and S7

Supplementary Table S6 is captioned "Immunofluorescence CEdG quantification Raw Data (extracted from
H&E image by image J)". It has an OSCC and an NO (normal oral tissue) block, each with
`H_Score`, `Mean_Fluorescence_Intensity (MFI)` and `Nuclear_Count`, and 20 rows.
Supplementary Table S7 is captioned "Immunofluorescence CEdG expression distribution (nuclear vs
cytoplasm) Raw Data (extracted from H&E image by image J)". It has 21 rows per group of
`CEdG_Expression_level`, with every row labelled `Nuclear`.

What the paper says about these measurements:

- Methods (immunofluorescence): "nuclear and cytoplasmic metrics such as nuclei count, mean fluorescence intensity (MFI), nuclear MFI (N-MFI), cytoplasmic MFI (C-MFI), the nuclear-to-cytoplasmic MFI ratio (N/C-MFI), coefficient of variation (CV), and H-score were quantified using imageJ software".
- Methods (study design): "A total of 20 oral cancer cases and 20 matched normal tissue biopsies were collected using purposive sampling."
- Statistical analysis: "Statistical analysis and data presentation were performed using Python 3.x (NumPy, matplotlib, and the SciPy stats module)."
- Data availability: "Data are available in supplementary information files."

Searches of the article for "simulat", "random", "synthetic", "seed", "hypothetic", "illustrat" and
"example" find no statement that any values were simulated. The only use of "random" is "10
randomly selected fields" in the segmentation check.

## Finding

```python
import numpy as np

np.random.seed(42)

# Supplementary Table S7, OSCC CEdG_Expression_level, rows 1-21 (printed to 8 decimals)
s7_cedg_level = np.random.normal(71.39, 8, 21)

# Draws that appear nowhere in the paper (any calls that use the same part of the stream work)
np.random.random_sample(1)
np.random.standard_normal(343)

# Supplementary Table S6, OSCC Mean_Fluorescence_Intensity (MFI), rows 1-20 (5 decimals)
s6_mfi = np.round(np.random.normal(33.6854106, 3, 20), 5)

# Draws that appear nowhere in the paper
np.random.random_sample(11)

# Supplementary Table S6, OSCC H_Score, rows 1-20 (cut, not rounded, to 3 decimals)
s6_h_score = np.floor(np.random.normal(33.805, 10, 20) * 1000) / 1000

# Draws that appear nowhere in the paper
np.random.random_sample(15)

# Supplementary Table S6, OSCC Nuclear_Count, rows 1-20 (2 decimals)
s6_nuclear_count = np.round(np.random.normal(5514.317, 300, 20), 2)

print("S7 OSCC CEdG_Expression_level:", np.round(s7_cedg_level, 8).tolist())
print("S6 OSCC H_Score:", s6_h_score.tolist())
print("S6 OSCC MFI:", s6_mfi.tolist())
print("S6 OSCC Nuclear_Count:", s6_nuclear_count.tolist())
```

- **Distributions.** Every column is a normal sample:
  - S7: mean 71.39, SD 8.
  - S6 MFI: mean 33.6854106, SD 3.
  - S6 H-score: mean 33.805, SD 10.
  - S6 nuclear count: mean 5514.317, SD 300.

  The S7 centre is exact. The S6 centres are not round numbers. The printed digits only fix
  each centre to a narrow interval (for MFI, 33.6854104 to 33.6854108; observation 7), and the
  values above are points inside those intervals.
- **Printing.** S7 and the S6 MFI and nuclear count are rounded. The S6 H-scores are cut to 3
  decimals (`floor`). Rounding works too, but only with centre 33.8044 instead of 33.805.
  Trailing zeros are dropped in the PDF (`26.32`, `5368.3`, `76.5715083`).
- **Stream order.** S7 uses normal draws 0–20 of the seed-42 stream. The S6 columns come
  later, in the order MFI, H-score, nuclear count, not in their table order. The stretches in
  between match nothing in the paper (see *Technical notes*).
- **No derived columns.** No other column of S6 or S7 is reproduced. The NO columns, and the
  nuclear morphometry raw data in Table S4, match no seed-42 block (observation 8; `screen/`).
- The paper does not say that any of these values were simulated.

To run the program and check it, see *How to reproduce*.

## Published vs generated values

Supplementary Table S6, OSCC, first and last rows (generated values printed as in the table):

<table>
<tr><th rowspan="2">Row</th><th colspan="2">OSCC H_Score</th><th colspan="2">OSCC Mean_Fluorescence_Intensity (MFI)</th><th colspan="2">OSCC Nuclear_Count</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>33.857</td><td>33.857</td><td>37.28665</td><td>37.28665</td><td>5574.36</td><td>5574.36</td></tr>
<tr><td>2</td><td>34.274</td><td>34.274</td><td>39.13367</td><td>39.13367</td><td>4863.06</td><td>4863.06</td></tr>
<tr><td>3</td><td>29.304</td><td>29.304</td><td>33.35261</td><td>33.35261</td><td>5368.3</td><td>5368.30</td></tr>
<tr><td>19</td><td>54.412</td><td>54.412</td><td>33.46458</td><td>33.46458</td><td>5738.53</td><td>5738.53</td></tr>
<tr><td>20</td><td>51.358</td><td>51.358</td><td>32.83875</td><td>32.83875</td><td>5427.11</td><td>5427.11</td></tr>
</table>

Supplementary Table S7, OSCC `CEdG_Expression_level`:

| Row | published | generated |
|---|---|---|
| 1 | 75.36371322 | 75.36371322 |
| 2 | 70.28388559 | 70.28388559 |
| 3 | 76.5715083 | 76.57150830 |
| 20 | 60.09157039 | 60.09157039 |
| 21 | 83.11519015 | 83.11519015 |

`compare.csv` lists all 81 cells, with the exact generated value of each.

## Figures 6 and 7 compared with Tables S6 and S7

Fig. 6 ("Profiling CEdG expression levels across cancerous and normal biopsies") shows box plots of
nuclear count, MFI and H-score for NO and OSCC. The caption refers to Table 2 and Supplementary
Table S3. Fig. 7 shows violin plots of the nuclear and cytoplasmic CEdG distribution, with panel a
for OSCC and panel b for NO. Both figures are raster images. Each box's quartiles, median and
whisker ends were measured in pixels, calibrated on two labelled ticks per panel, and compared
with the same statistics recomputed from the tables (`make_overlays.py`, `figure_comparison.csv`).

| Panel | Group | Table column | Box statistics that agree | Tolerance (±1.5 px / ±2 px) | Largest difference |
|---|---|---|---|---|---|
| Fig. 6 nuclear count | OSCC | S6 OSCC_Nuclear_Count | 6 of 6 (with the outlier) | ±20.9 | Q1 +10.8 |
| Fig. 6 nuclear count | NO | S6 NO_H_Score | not readable (≈ 0 on a 0–7000 axis) | | |
| Fig. 6 MFI | OSCC | S6 OSCC MFI | 5 of 5 | ±0.13 | lower whisker +0.05 |
| Fig. 6 MFI | NO | S6 NO MFI | 5 of 5 | ±0.13 | upper whisker −0.05 |
| Fig. 6 H-score | OSCC | S6 OSCC_H_Score | 5 of 5 | ±0.19 | Q1 −0.03 |
| Fig. 6 H-score | NO | S6 **NO_Nuclear_Count** | 5 of 5 | ±0.19 | median −0.10 |
| Fig. 7a nuclear | OSCC | S7 OSCC CEdG_Expression_level | 1 of 5 | ±0.47 | Q1 −3.30 |
| Fig. 7b nuclear | NO | S7 NO CEdG_Expression_level | 1 of 5 | ±0.08 | upper whisker +4.77 |

- **Fig. 6 plots Table S6: all 20 rows per group.** The OSCC boxes agree with the three
  reproduced columns to within one pixel, including the nuclear-count outlier at 4863. The caption
  states "n = 6 per group".
- **Fig. 6's NO H-score box is S6's `NO_Nuclear_Count` column (2.2–10).** It is not the
  `NO_H_Score` column (10–30). On the nuclear-count panel the NO box lies at about 0, so it
  cannot show which column it plots.
- **Fig. 7 does not plot Table S7.**
  - Panel a's nuclear box has Q1 63.6 and Q3 73.9, with whiskers to 55.4 and 85.8. S7's OSCC
    column gives Q1 66.9 and Q3 75.7, and its largest value is 84.0.
  - Panel b's whisker reaches 12.0, and the panel shows no separate outliers. S7's NO column
    has no value between 9.86 and 12, and its 9.0 and 9.86 fall outside the 1.5 IQR whisker
    range.
  - Only the medians are close in panel a, and only the lower whisker in panel b.

## Figure overlays

The article is licensed CC BY-NC-ND 4.0, so no published pixels are reproduced here. The images
below draw the boxes recomputed from the tables (red: a column reproduced by seed 42; blue: another
column), each next to the box measured from the published panel (black, dashed).
`make_overlays.py` also draws the tables' statistics on the published panels, but it saves those
images under `sources/` for local checking only.

![Fig. 6: boxes recomputed from Table S6 next to the boxes measured from the published figure](overlays/figure_6_replot.png)

Fig. 6 of Khan et al. 2026 (CC BY-NC-ND 4.0), replotted: box statistics measured from the figure, beside the Table S6 values.

![Fig. 7: boxes recomputed from Table S7 next to the boxes measured from the published figure](overlays/figure_7_replot.png)

Fig. 7 of Khan et al. 2026 (CC BY-NC-ND 4.0), replotted: box statistics measured from the figure, beside the Table S7 values.

## Supporting observations (`python checks.py`)

1. **Table 2 and Table S3 do not summarise the S6/S7 values.** These tables print the
   "Measured value (Mean ± SD)":

   | Measure | printed | from the table column |
   |---|---|---|
   | OSCC nuclei count | 4,706 ± 77.60 | 5495.54 ± 282.63 (S6, n = 20) |
   | OSCC H-score | 26.51 | 36.45 ± 9.79 |
   | NO H-score | 9.78 | 20.35 (`NO_H_Score`) or 6.04 (`NO_Nuclear_Count`) |
   | OSCC total MFI | 34.14 ± 27.03 | 34.19 ± 3.26 |
   | NO N-MFI | 10.52 ± 1.60 | 3.68 ± 2.56 (S7) |

   The Results also give the OSCC H-score as 26.51.
2. **The S7 recipe's centre is Table 2's mean.** `normal(71.39, 8, 21)` reproduces S7, and
   Table 2 prints the OSCC N-MFI as "71.39 ± 9.42". The S7 column itself averages 70.64 ± 8.01.
3. **Row counts.** S6 has 20 rows per group and S7 has 21. The Methods describe 20 cases and 20
   matched normal biopsies. The captions of Figs. 6 and 7 and the footnote of Table S3 say
   n = 6 per group.
4. **One NO column appears in both tables.** S6's NO MFI column equals S7's NO
   `CEdG_Expression_level`, rows 1–20 (20 of 20 cells). S7 adds a 21st value, 7.23. In the
   OSCC block the two tables differ: S6's MFI runs 27.9–39.1 and S7's level 56.1–84.0.
5. **Table 2's N/C-MFI is the ratio of its own means.** 71.39 / 21.28 = 3.355 (printed 3.36)
   and 10.52 / 3.06 = 3.438 (printed 3.44).
6. **t-tests.** A two-tailed Student's t-test of S6 OSCC against NO gives these p-values:
   - nuclear count 2.6 × 10⁻⁴⁵;
   - MFI 8.5 × 10⁻³⁰;
   - H-score 3.9 × 10⁻⁷ with `NO_H_Score`, or 4.4 × 10⁻¹⁶ with the column Fig. 6 plots.

   The Fig. 6 caption gives "p = 0.0001" for all three.
7. **Constants.** With the SD fixed, the printed digits limit each centre to an interval:
   - S7: [71.389999999, 71.390000000];
   - MFI: [33.6854104, 33.6854108];
   - H-score: [33.80487, 33.80503] if cut, or [33.80437, 33.80453] if rounded;
   - nuclear count: [5514.3161, 5514.3184].
8. **Other columns.** No `a + b × draw` fit over seed-42 draws 0–2979 (normal even, normal odd
   and uniform) comes within half a printed step of any Table S4 column or any S6 NO column. The
   `rngdetect screen` of the same columns also found nothing (`screen/`). The S4 and NO values
   are printed with 0–2 decimals, which makes such matches weak evidence either way.
9. **Figures.** Fig. 6 agrees with S6, and Fig. 7 does not agree with S7 (see the table above).

## Not explained

- **The non-round S6 centres** (33.6854106, 33.805, 5514.317). They could have been computed
  from some other quantity. Nothing in the paper equals them.
- **The stream gaps.** Between S7 and the S6 MFI column, one uniform and 343 normal draws match
  nothing in the paper. The gaps of 11 and 15 uniforms (22 and 30 32-bit words) between the S6
  columns are also unmatched. The calls in the program are the shortest found, not the only
  possible ones: `randint`, `choice` or other normal draws in the same places would fit too.
- **The NO columns of S6 and S7, and Table S4.** None is reproduced. They look like ratios and
  hand-entered values (2.44706, 1.33333, 9.85714).
- **The data behind Fig. 7 and the cytoplasmic values.** C-MFI appears only as a mean in
  Table 2.
- **The summaries.** It is not known what data Table 2's nuclei count, total-MFI SDs and H-scores
  were computed from.

## Open checks

- The acknowledgements say the antibody was "specially provided for the PhD research project of
  Gulnaz Khan". A thesis may hold an earlier version of these tables; none was searched for.
- The NO box on the Fig. 6 nuclear-count panel could not be read, because of its scale.

## Technical notes

- NumPy's legacy `normal` uses the polar method: each pair of normals takes two uniforms, and
  each rejection takes two more. The kit's `numpy_legacy:normal:odd` streams start with one
  `random_sample` draw, so their pairs are shifted by one uniform.
- In the single program, S7 takes uniforms 0–25 (with the 22nd normal cached). The S6 MFI
  column starts at uniform 483, the H-score at 528 and the nuclear count at 569.
- The screen's kit reports 132 claimed values in 8 blocks. Several of those blocks overlap the
  same cells (for example F1B4 is rows 1–14 of F1B2), and the 81 distinct cells are the ones
  counted here.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41598_2026_45839_MOESM1_ESM.pdf [page 6], | `np.random.seed(42)`, then `np.random.normal(33.805, 10, 422)` | — | 402–421 | 20 of 20 |
| F1B2 | 41598_2026_45839_MOESM1_ESM.pdf [page 6], | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(33.6854103, 3.0000005, 380)` | — | 360–379 | 20 of 20 |
| F1B3 | 41598_2026_45839_MOESM1_ESM.pdf [page 6], | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(5514.317, 300, 440)` | — | 420–439 | 20 of 20 |
| F1B4 | 41598_2026_45839_MOESM1_ESM.pdf [page 6], | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(33.6854103, 3.0000005, 374)` | — | 360–373 | 14 of 14 |
| F1B5 | 41598_2026_45839_MOESM1_ESM.pdf [page 6], | `np.random.seed(42)`, then `np.random.normal(33.805, 10, 415)` | — | 402–414 | 13 of 13 |
| F1B6 | 41598_2026_45839_MOESM1_ESM.pdf [page 6], | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(5514.318, 300, 440)` | — | 429–439 | 11 of 11 |
| F2B1 | 41598_2026_45839_MOESM1_ESM.pdf [page 7], | `np.random.seed(42)`, then `np.random.normal(71.39, 8, 21)` | — | 0–20 | 21 of 21 |
| F2B2 | 41598_2026_45839_MOESM1_ESM.pdf [page 7], | `np.random.seed(42)`, then `np.random.normal(71.39, 8, 18)` | — | 5–17 | 13 of 13 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `supplementary_table_s6.csv` | Supplementary Table S6, both groups, 20 rows, transcribed from the supplementary PDF |
| `supplementary_table_s7.csv` | Supplementary Table S7, both groups, 21 rows |
| `replay.py` | regenerates the 81 OSCC cells from seed 42 and compares them; writes `compare.csv` |
| `compare.csv` | published, generated and diff for every reproduced cell |
| `checks.py` | summaries, t-tests, constant intervals, searches of the other columns |
| `make_overlays.py` | measures Fig. 6 and Fig. 7 box plots against the tables; writes `figure_comparison.csv` and `overlays/` |
| `figure_comparison.csv` | one row per panel, group and box statistic |
| `overlays/figure_6_replot.png`, `overlays/figure_7_replot.png` | the comparison images |
| `screen/` | `rngdetect screen` inputs (Table S4, S6 NO columns) and their outputs |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python make_overlays.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated.** None in the article.
