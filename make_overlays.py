"""Compare the box plots of Fig. 6 and Fig. 7 with Supplementary Tables S6 and S7.

Both figures are raster images in the article PDF (sources/10.1038--s41598-026-45839-w.pdf,
page 7). The box edges, medians and whisker ends were measured on the embedded images in pixel
rows; the axis calibration uses two labelled ticks per panel, named below. The same statistics
are recomputed from the transcribed tables (quartiles by linear interpolation, whiskers at the
last value within 1.5 IQR of the box, as matplotlib, seaborn and plotly draw them).

Writes
  figure_comparison.csv               one row per panel, group and statistic
  overlays/figure_6_replot.png        the file's boxes next to the boxes measured from Fig. 6
  overlays/figure_7_replot.png        the same for Fig. 7 (no published pixels: CC BY-NC-ND)
  sources/overlays_local/*.png        the published panels with the file's statistics drawn on
                                      top; kept locally only (licence: no derivatives)
"""

import csv
import textwrap
from pathlib import Path

import fitz  # PyMuPDF
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.1038--s41598-026-45839-w.pdf"

S6 = list(csv.DictReader(open(HERE / "supplementary_table_s6.csv", encoding="utf-8")))
S7 = list(csv.DictReader(open(HERE / "supplementary_table_s7.csv", encoding="utf-8")))
REPRODUCED = {(r["table"], r["column"]) for r in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8"))}

STATS = ["whisker_high", "q3", "median", "q1", "whisker_low"]

# ---- Fig. 6 (embedded image 1117 x 732 px on PDF page 7) ----------------------------------
# Calibration: the y of two labelled gridlines per panel (pixel row of the line's centre).
#   Nuclear count: gridline "1000" at y = 595.5, gridline "7000" at y = 165.5
#   Mean fluorescence intensity: "10" at y = 574.5, "40" at y = 239.5
#   H-score: "10" at y = 612.5, "60" at y = 207.0
# Measured rows: whisker cap, box top, median line, box bottom, whisker cap (pixel centres).
FIG6 = {
    "size": (1117, 732),
    "panels": [
        {"panel": "Nuclear count", "ticks": ((1000, 595.5), (7000, 165.5)), "x": {"NO": 147, "OSCC": 294},
         "groups": {
             "OSCC": {"column": ("S6", "OSCC_Nuclear_Count"),
                      "measured": [243.0, 260.0, 272.0, 278.5, 307.0], "outliers": [318.5]},
             "NO": {"column": ("S6", "NO_H_Score"), "measured": None, "outliers": []},
         }},
        {"panel": "Mean fluorescence intensity", "ticks": ((10, 574.5), (40, 239.5)), "x": {"NO": 501, "OSCC": 657},
         "groups": {
             "OSCC": {"column": ("S6", "OSCC_Mean_Fluorescence_Intensity_MFI"),
                      "measured": [249.5, 277.0, 294.0, 316.0, 373.5], "outliers": []},
             "NO": {"column": ("S6", "NO_Mean_Fluorescence_Intensity_MFI"),
                    "measured": [608.5, 635.5, 657.0, 663.5, 672.5], "outliers": []},
         }},
        {"panel": "H-score", "ticks": ((10, 612.5), (60, 207.0)), "x": {"NO": 879, "OSCC": 1034},
         "groups": {
             "OSCC": {"column": ("S6", "OSCC_H_Score"),
                      "measured": [252.5, 352.0, 410.0, 437.5, 544.0], "outliers": []},
             "NO": {"column": ("S6", "NO_Nuclear_Count"),
                    "measured": [612.5, 632.0, 644.5, 655.0, 676.0], "outliers": []},
         }},
    ],
    "tolerance_px": 1.5,
}

# ---- Fig. 7 (embedded image 2003 x 862 px on PDF page 7) ----------------------------------
# Calibration: plotly tick labels are centred on their ticks; the y of the label centres.
#   (a) OSCC: label "100" centred at y = 310.5, label "0" at y = 739.0
#   (b) NO:   label "15" centred at y = 345.0, label "0" at y = 713.0
# Only the "Nuclear" violin has values in Table S7; the cytoplasmic values are not published.
FIG7 = {
    "size": (2003, 862),
    "panels": [
        {"panel": "7a OSCC nuclear", "ticks": ((0, 739.0), (100, 310.5)), "x": {"Nuclear": 314},
         "groups": {"Nuclear": {"column": ("S7", "OSCC_CEdG_Expression_level"),
                                "measured": [371.5, 422.5, 442.0, 466.5, 501.5], "outliers": []}}},
        {"panel": "7b NO nuclear", "ticks": ((0, 713.0), (15, 345.0)), "x": {"Nuclear": 1334},
         "groups": {"Nuclear": {"column": ("S7", "NO_CEdG_Expression_level"),
                                "measured": [418.5, 535.5, 602.0, 660.5, 683.5], "outliers": []}}},
    ],
    "tolerance_px": 2.0,
}


def cal(ticks):
    (v1, y1), (v2, y2) = ticks
    per_px = (v2 - v1) / (y1 - y2)
    return (lambda y: v1 + (y1 - y) * per_px), (lambda v: y1 - (v - v1) / per_px), abs(per_px)


def box_stats(values):
    v = np.array(values, float)
    q1, med, q3 = np.percentile(v, [25, 50, 75])
    iqr = q3 - q1
    lo = v[v >= q1 - 1.5 * iqr].min()
    hi = v[v <= q3 + 1.5 * iqr].max()
    return [hi, q3, med, q1, lo], sorted(v[(v < lo) | (v > hi)].tolist())


def column(table, col):
    rows = S6 if table == "S6" else S7
    return [float(r[col]) for r in rows]


def embedded_image(size):
    doc = fitz.open(PDF)
    for img in doc[6].get_images():
        if (img[2], img[3]) == size:
            pix = fitz.Pixmap(doc, img[0])
            if pix.n > 3:
                pix = fitz.Pixmap(fitz.csRGB, pix)
            return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)
    raise SystemExit(f"image {size} not found on page 7")


def compare(fig_name, fig):
    out = []
    for p in fig["panels"]:
        to_v, _, per_px = cal(p["ticks"])
        for g, spec in p["groups"].items():
            vals = column(*spec["column"])
            file_stats, file_out = box_stats(vals)
            if spec["measured"] is None:
                out.append({"figure": fig_name, "panel": p["panel"], "group": g, "file_column": spec["column"][1],
                            "n_file": len(vals), "statistic": "all", "published_measured": "",
                            "file_value": "", "diff": "", "diff_px": "", "tolerance": "",
                            "agrees": "not readable"})
                continue
            for s, y, fv in zip(STATS, spec["measured"], file_stats):
                pv = to_v(y)
                d = pv - fv
                out.append({"figure": fig_name, "panel": p["panel"], "group": g, "file_column": spec["column"][1],
                            "n_file": len(vals), "statistic": s, "published_measured": f"{pv:.3f}",
                            "file_value": f"{fv:.3f}", "diff": f"{d:+.3f}", "diff_px": f"{d / per_px:+.1f}",
                            "tolerance": f"{fig['tolerance_px'] * per_px:.3f}",
                            "agrees": "yes" if abs(d / per_px) <= fig["tolerance_px"] else "no"})
            for k, y in enumerate(spec["outliers"]):
                pv = to_v(y)
                fv = file_out[k] if k < len(file_out) else float("nan")
                d = pv - fv
                out.append({"figure": fig_name, "panel": p["panel"], "group": g, "file_column": spec["column"][1],
                            "n_file": len(vals), "statistic": f"outlier_{k + 1}", "published_measured": f"{pv:.3f}",
                            "file_value": f"{fv:.3f}", "diff": f"{d:+.3f}", "diff_px": f"{d / per_px:+.1f}",
                            "tolerance": f"{fig['tolerance_px'] * per_px:.3f}",
                            "agrees": "yes" if abs(d / per_px) <= fig["tolerance_px"] else "no"})
    return out


def draw_box(ax, x, stats, w, color, ls="-", lw=1.4, fill=None):
    hi, q3, med, q1, lo = stats
    ax.add_patch(plt.Rectangle((x - w / 2, q1), w, q3 - q1, fill=fill is not None, facecolor=fill,
                               edgecolor=color, ls=ls, lw=lw))
    ax.plot([x - w / 2, x + w / 2], [med, med], color=color, ls=ls, lw=lw + 0.6)
    ax.plot([x, x], [q3, hi], color=color, ls=ls, lw=lw)
    ax.plot([x, x], [lo, q1], color=color, ls=ls, lw=lw)
    ax.plot([x - w / 4, x + w / 4], [hi, hi], color=color, ls=ls, lw=lw)
    ax.plot([x - w / 4, x + w / 4], [lo, lo], color=color, ls=ls, lw=lw)


def replot(fig_name, fig, rows, title):
    n = len(fig["panels"])
    f, axes = plt.subplots(1, n, figsize=(3.6 * n, 4.6))
    axes = np.atleast_1d(axes)
    for ax, p in zip(axes, fig["panels"]):
        to_v, _, _ = cal(p["ticks"])
        for i, (g, spec) in enumerate(p["groups"].items()):
            vals = column(*spec["column"])
            st, outl = box_stats(vals)
            reproduced = spec["column"] in REPRODUCED
            col = "#d62728" if reproduced else "#1f77b4"
            draw_box(ax, i - 0.17, st, 0.28, col, fill=col + "33")
            ax.plot([i - 0.17] * len(outl), outl, "o", mfc="none", mec=col, ms=5)
            if spec["measured"]:
                pst = [to_v(y) for y in spec["measured"]]
                draw_box(ax, i + 0.17, pst, 0.28, "black", ls="--", lw=1.2)
                ax.plot([i + 0.17] * len(spec["outliers"]), [to_v(y) for y in spec["outliers"]], "o",
                        mfc="none", mec="black", ms=5)
            else:
                ax.text(i + 0.17, st[0], "not readable\nin the figure", ha="center", va="bottom", fontsize=7)
        ax.set_xticks(range(len(p["groups"])))
        ax.set_xticklabels([g + "\n" + "\n".join(textwrap.wrap(
            f"{p['groups'][g]['column'][0]} {p['groups'][g]['column'][1]}".replace("_", " "), 20))
            for g in p["groups"]], fontsize=6.5)
        ax.set_xlim(-0.6, len(p["groups"]) - 0.4)
        ax.set_title(p["panel"], fontsize=9)
        ax.grid(axis="y", color="0.9")
        ax.set_ylim(bottom=min(0, ax.get_ylim()[0]))
    handles = [plt.Rectangle((0, 0), 1, 1, fc="#d6272833", ec="#d62728", label="file column reproduced by seed 42"),
               plt.Rectangle((0, 0), 1, 1, fc="#1f77b433", ec="#1f77b4", label="other file column"),
               plt.Rectangle((0, 0), 1, 1, fc="none", ec="black", ls="--", label="box measured from the published figure")]
    f.legend(handles=handles, loc="lower center", ncol=3, fontsize=7, frameon=False)
    agree = [r for r in rows if r["agrees"] in ("yes", "no")]
    n_yes = sum(r["agrees"] == "yes" for r in agree)
    f.suptitle(f"{title}: {n_yes} of {len(agree)} measured box statistics equal the file's "
               f"(within {fig['tolerance_px']:g} px)", fontsize=9.5)
    f.tight_layout(rect=(0, 0.06, 1, 0.95))
    (HERE / "overlays").mkdir(exist_ok=True)
    f.savefig(HERE / "overlays" / f"{fig_name}_replot.png", dpi=150)
    plt.close(f)


def local_overlay(fig_name, fig, title):
    img = embedded_image(fig["size"])
    h, w = img.shape[:2]
    f, axes = plt.subplots(1, 2, figsize=(2 * w / 150, h / 150 + 0.5))
    for ax in axes:
        ax.imshow(img)
        ax.axis("off")
    axes[0].set_title("published", fontsize=9)
    axes[1].set_title(f"with the {title} values' box statistics drawn on top", fontsize=9)
    for p in fig["panels"]:
        _, to_y, _ = cal(p["ticks"])
        for g, spec in p["groups"].items():
            st, outl = box_stats(column(*spec["column"]))
            col = "red" if spec["column"] in REPRODUCED else "blue"
            x = p["x"][g]
            for k, v in enumerate(st):
                axes[1].plot([x - 30, x + 30], [to_y(v)] * 2, color=col, lw=1.6 if k in (1, 2, 3) else 1.0)
            axes[1].plot([x] * len(outl), [to_y(v) for v in outl], "x", color=col, ms=5)
    f.tight_layout()
    d = HERE / "sources" / "overlays_local"
    d.mkdir(parents=True, exist_ok=True)
    f.savefig(d / f"{fig_name}_overlay.png", dpi=150)
    plt.close(f)


rows = compare("Fig. 6", FIG6) + compare("Fig. 7", FIG7)
with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as fh:
    wr = csv.DictWriter(fh, list(rows[0]))
    wr.writeheader()
    wr.writerows(rows)
replot("figure_6", FIG6, [r for r in rows if r["figure"] == "Fig. 6"], "Fig. 6 vs Supplementary Table S6")
replot("figure_7", FIG7, [r for r in rows if r["figure"] == "Fig. 7"], "Fig. 7 (nuclear) vs Supplementary Table S7")
if PDF.exists():
    local_overlay("figure_6", FIG6, "Table S6")
    local_overlay("figure_7", FIG7, "Table S7")
for fig in ("Fig. 6", "Fig. 7"):
    sel = [r for r in rows if r["figure"] == fig and r["agrees"] in ("yes", "no")]
    print(f"{fig}: {sum(r['agrees'] == 'yes' for r in sel)} of {len(sel)} measured box statistics "
          f"equal the file's within tolerance")
