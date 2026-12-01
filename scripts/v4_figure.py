"""Draw the V4 test summary figure from saved run summaries (post-test reporting only).

Reads the single locked V4 test pass in `<results>/runs/` (exactly one run per command, as in v4_decide) and plots
values already reported in docs/06_results.md: paired E - A and C - A error differences at 20 and 60 minutes, 60-minute
coverage of model E's 80% and 90% boxes, and detection at 20 minutes for the V4-H4 deviations at home. It fits and
recomputes nothing.

    uv run python scripts/v4_figure.py results/v4 results/v4/figures/v4_summary_test.png
    uv run python scripts/v4_figure.py results/v4 results/v4/figures/v4_summary_test_print.png --size 7.5 6.8

The second form draws the same figure on a smaller canvas, so its text stays legible at A4 page width.
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from v4_decide import load  # noqa: E402

REGIONS = [("West coast (home)", None), ("Oslofjord", "oslofjord"), ("Skagen", "skagen")]
SCENARIOS = [("none", "no change"), ("turn_30", "turn 30°"), ("turn_60", "turn 60°"), ("turn_90", "turn 90°"),
             ("stop", "stop"), ("slow_50pct", "speed ×0.5"), ("fast_150pct", "speed ×1.5")]
DETECTORS = [("model_box", "model (E box)"), ("cv_distance", "distance from CV"), ("turn", "course change"),
             ("speed", "speed change")]
BASE, LIGHT, ACCENT, INK, MUTED = "#2a78d6", "#9cc3ef", "#eb6834", "#0b0b0b", "#52514e"
RULE_GREYS = ("#bdbcb8", "#8f8e8a", "#62615d")


def run(results: Path, name: str) -> dict:
    summary, _ = load(results, name, latest=False)
    if summary is None:
        raise SystemExit(f"missing run: {name}")
    return summary


def interval(x: dict) -> tuple[float, list[list[float]]]:
    return x["mean"], [[x["mean"] - x["ci95_lo"]], [x["ci95_hi"] - x["mean"]]]


def style(ax, title: str, xlabel: str, grid_axis: str = "x") -> None:
    ax.set_title(title, fontsize=10, color=INK, loc="left")
    ax.set_xlabel(xlabel, fontsize=8, color=MUTED)
    ax.grid(axis=grid_axis, alpha=0.25)
    ax.tick_params(labelsize=8, colors=MUTED)
    ax.tick_params(axis="y" if grid_axis == "x" else "x", length=0)
    for side in ("top", "right", "left" if grid_axis == "x" else "top"):
        ax.spines[side].set_visible(False)


def paired_panel(ax, results: Path, contrast: str, title: str, xlabel: str, labels: bool = True) -> None:
    y = np.arange(len(REGIONS))[::-1].astype(float)
    for (_, r), yi in zip(REGIONS, y, strict=True):
        paired = run(results, "gbm_test" if r is None else f"gbm_transfer_test_{r}")["paired"][contrast]
        for metric, dy, colour in (("err_20min_m", 0.15, LIGHT), ("fde_m", -0.15, BASE)):
            mean, err = interval(paired[metric])
            ax.errorbar(mean, yi + dy, xerr=err, fmt="o", ms=4, color=colour, ecolor=colour, elinewidth=1.2,
                        capsize=2)
    ax.axvline(0, color=MUTED, lw=1)
    ax.set_yticks(y, [name for name, _ in REGIONS] if labels else [], fontsize=9)
    ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(5))
    style(ax, title, xlabel)


def figure(results: Path, out: Path, size: tuple[float, float] = (11, 7.2)) -> Path:
    compact = size[0] < 9
    fig, axes = plt.subplots(2, 2, figsize=size, gridspec_kw={"height_ratios": [1, 1.25]})

    sep = "\n" if compact else "; "
    paired_panel(axes[0, 0], results, "E_fairway - A_motion", "A. Fairway context vs motion only",
                 f"E − A mean error (m), 95% CI{sep}left of 0 = E better")
    axes[0, 0].plot([], [], "o", color=LIGHT, label="20 min")
    axes[0, 0].plot([], [], "o", color=BASE, label="60 min")
    axes[0, 0].legend(fontsize=8, frameon=False, loc="lower left")
    paired_panel(axes[0, 1], results, "C_location - A_motion", "B. Raw location vs motion only",
                 f"C − A mean error (m), 95% CI{sep}right of 0 = C worse", labels=not compact)

    ax = axes[1, 0]
    y = np.arange(len(REGIONS))[::-1].astype(float)
    for level, dx_off, marker in (("0.8", 0.0, "o"), ("0.9", 0.0, "s")):
        for (_, r), yi in zip(REGIONS, y, strict=True):
            names = [("home", "intervals_E_fairway_test" if r is None else f"intervals_E_fairway_transfer_test_{r}")]
            if r is not None:
                names.append(("local", f"intervals_E_fairway_transfer_test_{r}_localcal"))
            for calibration, name in names:
                x = run(results, name)["intervals"][level]["60"]
                mean, err = interval({"mean": x["coverage"], "ci95_lo": x["ci95_lo"], "ci95_hi": x["ci95_hi"]})
                colour = ACCENT if calibration == "home" and r is not None else BASE
                dy = 0.15 if (calibration == "home" and r is not None) else (-0.15 if r is not None else 0)
                ax.errorbar(mean + dx_off, yi + dy, xerr=err, fmt=marker, ms=4, color=colour, ecolor=colour,
                            elinewidth=1.2, capsize=2)
    for nominal in (0.8, 0.9):
        ax.axvspan(nominal - 0.03, nominal + 0.03, color=MUTED, alpha=0.12, lw=0)
        ax.axvline(nominal, color=MUTED, lw=1)
    ax.set_xlim(0.6, 1.0)
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.set_yticks(y, [name for name, _ in REGIONS], fontsize=9)
    style(ax, "C. Coverage of E's boxes at 60 min", f"Share inside box (○ 80% box, □ 90% box){sep}band = nominal ± 3")
    ax.plot([], [], "o", color=ACCENT, label="home calibration")
    ax.plot([], [], "o", color=BASE, label="calibrated where evaluated")
    ax.legend(fontsize=8, frameon=False, loc="upper left", bbox_to_anchor=(0.0, 0.88))

    ax = axes[1, 1]
    res = run(results, "deviation_E_fairway_test")["results"]
    x = np.arange(len(SCENARIOS)).astype(float)
    width = 0.2
    for i, (det, label) in enumerate(DETECTORS):
        rates = [res[sc][det]["0.05"]["per_horizon"]["20"]["detection_rate"] for sc, _ in SCENARIOS]
        colour = BASE if det == "model_box" else RULE_GREYS[i - 1]
        ax.bar(x + (i - 1.5) * width, rates, width, color=colour, label=label)
    ax.axhline(0.05, color=ACCENT, lw=1, ls="--")
    ax.text(-0.45, 0.058, "α = 5%", fontsize=7, color=ACCENT, ha="left")
    ax.set_ylim(0, 0.5)
    ax.set_xticks(x, [label for _, label in SCENARIOS], fontsize=8, rotation=35 if compact else 20,
                  ha="right" if compact else "center", rotation_mode="anchor")
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    style(ax, "D. Detected at 20 min (home)" if compact else
          "D. Injected deviations detected at 20 min (home)", "", grid_axis="y")
    ax.set_ylabel("Detected (p ≤ 0.05)", fontsize=8, color=MUTED)
    ax.legend(fontsize=7, frameon=False, loc="upper left", ncol=2)

    title = ("V4 locked test: trained on the Norwegian west coast only\n(Norway 16–29 Oct, Skagen 8–21 Nov 2026)"
             if compact else "V4 locked test: models trained on the Norwegian west coast only "
             "(Norway 16–29 Oct, Skagen 8–21 Nov 2026)")
    fig.suptitle(title, fontsize=11, x=0.01, ha="left", color=INK)
    fig.tight_layout()
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=200)
    plt.close(fig)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("results", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--size", type=float, nargs=2, default=(11, 7.2), metavar=("WIDTH", "HEIGHT"),
                    help="figure size in inches")
    args = ap.parse_args(argv)
    print("wrote", figure(args.results, args.out, tuple(args.size)))


if __name__ == "__main__":
    main()
