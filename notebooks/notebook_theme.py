from __future__ import annotations

import html as html_lib
import re
from pathlib import Path

from IPython.display import HTML, display
from matplotlib.colors import LinearSegmentedColormap
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import nbformat
import numpy as np
import pandas as pd
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer
import seaborn as sns

CANVAS_BG = "#0B1220"
FIG_BG = "#0F1A2E"
AX_BG = "#13233F"
BORDER = "#24375A"
GRID = "#1E3254"
CRIMSON = "#E11D48"
ROSE = "#FB7185"
ICE_BLUE = "#38BDF8"
STEEL = "#60A5FA"
GOLD = "#F59E0B"
EMERALD = "#34D399"
SLATE = "#94A3B8"
TEXT_HI = "#F8FAFC"
TEXT_BODY = "#CBD5E1"
COMMERCIAL_LADDER = ["#E11D48", "#F43F5E", "#FB7185", "#FDA4AF"]
CRIMSON_CMAP = LinearSegmentedColormap.from_list(
    "dark_crimson_heat", ["#1B2B48", "#7F1D3A", "#BE123C", "#F43F5E"]
)

NOTEBOOK_CSS = """
<style>
body, .jp-Notebook, #notebook-container {
    background: #0B1220 !important;
    color: #F8FAFC !important;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
}
.jp-RenderedHTMLCommon h1, .rendered_html h1, h1 {
    color: #FFFFFF !important;
    background: linear-gradient(135deg, #13233F 0%, #1E3A5F 70%, #881337 100%);
    padding: 14px 18px;
    border-radius: 10px;
    border-bottom: 3px solid #E11D48;
    box-shadow: 0 4px 18px rgba(225, 29, 72, 0.22);
    font-size: 22px;
    font-weight: 700;
}
.jp-RenderedHTMLCommon h2, .rendered_html h2, h2 {
    color: #F8FAFC !important;
    background: #162442;
    border-left: 4px solid #E11D48;
    border-radius: 0 6px 6px 0;
    padding: 7px 12px;
    margin-top: 20px;
    font-size: 16px;
    font-weight: 700;
}
.jp-RenderedHTMLCommon h3, .rendered_html h3, h3 {
    color: #93C5FD !important;
    border-bottom: 1px solid #24375A;
    padding-bottom: 4px;
    font-size: 13.5px;
    font-weight: 700;
    margin-top: 14px;
}
.jp-CodeCell .jp-Cell-inputWrapper, div.cell.code_cell div.input, div.input_area {
    background: #111C33 !important;
    border: 1px solid #24375A !important;
    border-left: 4px solid #38BDF8 !important;
    border-radius: 8px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.35);
    padding: 4px 6px;
    margin: 4px 0;
}
.jp-CodeCell.jp-mod-active .jp-Cell-inputWrapper,
.jp-CodeCell.jp-mod-selected .jp-Cell-inputWrapper,
.jp-CodeCell .jp-Cell-inputWrapper:focus-within {
    border-left: 4px solid #E11D48 !important;
    box-shadow: 0 0 0 1px rgba(225, 29, 72, 0.45);
}
.jp-InputArea-editor, .cm-editor, .CodeMirror, div.input_area pre, div.highlight {
    background: #111C33 !important;
    color: #F1F5F9 !important;
    font-family: 'Cascadia Code', Consolas, monospace !important;
    font-size: 13px !important;
    border: none !important;
}
.jp-InputPrompt, .jp-InputArea-prompt, div.prompt.input_prompt {
    color: #38BDF8 !important;
    font-family: 'Cascadia Code', Consolas, monospace !important;
    font-weight: 700 !important;
}
.jp-CodeCell.jp-mod-active .jp-InputPrompt,
.jp-CodeCell.jp-mod-active .jp-InputArea-prompt {
    color: #FB7185 !important;
}
.rendered_html table.dataframe, .jp-RenderedHTMLCommon table.dataframe, table.dataframe {
    background: #111C33 !important;
    color: #F1F5F9 !important;
    border: 1px solid #24375A !important;
    border-top: 3px solid #E11D48 !important;
    border-radius: 8px;
    border-collapse: separate;
    border-spacing: 0;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.35);
    overflow: hidden;
    font-family: 'Segoe UI', sans-serif;
    font-size: 12px;
    margin: 8px 0;
}
.rendered_html table.dataframe thead th, .jp-RenderedHTMLCommon table.dataframe thead th, table.dataframe thead th {
    background: #0B1220 !important;
    color: #FFFFFF !important;
    font-weight: 700;
    padding: 8px 12px;
    text-align: left;
    border-bottom: 1px solid #24375A !important;
}
.rendered_html table.dataframe tbody td, .jp-RenderedHTMLCommon table.dataframe tbody td, table.dataframe tbody td,
.rendered_html table.dataframe tbody th, .jp-RenderedHTMLCommon table.dataframe tbody th, table.dataframe tbody th {
    color: #F1F5F9 !important;
    padding: 6px 12px;
    border-bottom: 1px solid #1E3254 !important;
    font-variant-numeric: tabular-nums;
}
table.dataframe tbody td {
    text-align: right;
}
table.dataframe tbody tr:nth-child(even) {
    background: #152340 !important;
}
table.dataframe tbody tr:hover {
    background: rgba(225, 29, 72, 0.16) !important;
}
</style>
"""


def apply_theme() -> None:
    """Apply Dark Midnight Navy & Clinical Crimson styling to pandas, Matplotlib, and HTML."""
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 140)
    pd.set_option("display.float_format", "{:,.2f}".format)
    sns.set_theme(style="dark")
    plt.rcParams.update({
        "figure.dpi": 130,
        "figure.constrained_layout.use": True,
        "figure.facecolor": FIG_BG,
        "savefig.facecolor": FIG_BG,
        "axes.facecolor": AX_BG,
        "axes.edgecolor": BORDER,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
        "font.sans-serif": ["Segoe UI", "DejaVu Sans"],
        "axes.titlelocation": "left",
        "axes.titlesize": 12.5,
        "axes.titleweight": "bold",
        "axes.titlecolor": TEXT_HI,
        "axes.labelcolor": TEXT_BODY,
        "xtick.color": TEXT_BODY,
        "ytick.color": TEXT_BODY,
        "text.color": TEXT_HI,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "legend.frameon": True,
        "legend.facecolor": AX_BG,
        "legend.edgecolor": BORDER,
        "text.parse_math": False,
    })
    display(HTML(NOTEBOOK_CSS))


def fmt_stat_table(frame: pd.DataFrame) -> pd.DataFrame:
    """Format hypothesis test statistics without scientific truncation or NaN cells."""
    out = frame.copy()
    out["Stat"] = out["Stat"].map(lambda x: f"{x:.3f}")
    out["Effect"] = out["Effect"].map(lambda x: f"{x:.5f}")
    out["Spread (%)"] = out["Spread (%)"].map(lambda x: "—" if pd.isna(x) else f"{x:.2f}")
    out["p"] = out["p"].map(lambda x: f"{x:.4f}")
    if "FDR q (BH)" in out.columns:
        out["FDR q (BH)"] = out["FDR q (BH)"].map(lambda x: f"{x:.4f}")
    return out


def new_fig(title: str, subtitle: str, figsize: tuple[float, float] = (9.2, 4.6)) -> tuple[plt.Figure, plt.Axes]:
    """Create a standalone Dark Executive card figure with left-aligned header."""
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_title(title, pad=22)
    ax.text(0.0, 1.02, subtitle, transform=ax.transAxes, fontsize=9.2, color=SLATE)
    return fig, ax


def plot_bars(
    values: pd.Series,
    total_n: int,
    colors: str | list[str],
    title: str,
    subtitle: str,
    ylabel: str = "Admissions",
    labels_x: list[str] | None = None,
    width: float = 0.54,
) -> None:
    """Render a standalone labeled vertical bar chart on dark executive canvas."""
    _, ax = new_fig(title, subtitle)
    x = labels_x or values.index.astype(str).tolist()
    bars = ax.bar(x, values.values, color=colors, width=width, edgecolor="none")
    ax.bar_label(
        bars,
        labels=[f"{int(v):,}\n({v / total_n:.1%})" for v in values],
        padding=4,
        fontsize=8.8,
        color=TEXT_HI,
        fontweight="bold",
    )
    ax.margins(y=0.22)
    ax.grid(axis="y")
    ax.set_ylabel(ylabel)
    ax.yaxis.set_major_formatter(mtick.StrMethodFormatter("{x:,.0f}"))
    plt.show()


def plot_trend(
    s: pd.Series,
    color: str,
    title: str,
    subtitle: str,
    ylabel: str,
    yfmt: str,
    pt_fmt: str,
    mean_lbl: str,
) -> None:
    """Render a standalone 59-month trend chart with dashed mean and peak/low/latest labels."""
    _, ax = new_fig(title, subtitle, (9.6, 4.4))
    ax.plot(s.index, s.values, color=color, linewidth=2.2)
    ax.fill_between(s.index, s.values, color=color, alpha=0.14)
    ax.axhline(s.mean(), color=GOLD, linestyle="--", linewidth=1.3)
    ax.text(
        s.index[0],
        s.mean(),
        f"  {mean_lbl}",
        va="bottom",
        ha="left",
        fontsize=8.6,
        color=GOLD,
        fontweight="bold",
        bbox={"boxstyle": "round,pad=0.18", "facecolor": FIG_BG, "edgecolor": BORDER, "alpha": 0.92},
    )
    pts = [
        (s.idxmax(), float(s.max()), 9, "bottom"),
        (s.idxmin(), float(s.min()), -14, "top"),
        (s.index[-1], float(s.iloc[-1]), 9, "bottom"),
    ]
    for dt, val, dy, va in pts:
        ax.scatter([dt], [val], color=TEXT_HI, edgecolor=color, linewidth=1.5, s=34, zorder=4)
        ax.annotate(
            f"{pt_fmt.format(val)} ({dt:%b %y})",
            (dt, val),
            xytext=(0, dy),
            textcoords="offset points",
            ha="center",
            va=va,
            fontsize=8.5,
            color=TEXT_HI,
            fontweight="bold",
        )
    ax.set(ylim=(0, s.max() * 1.24), ylabel=ylabel, xlabel="Admission month (partial May 2019 & May 2024 excluded)")
    ax.yaxis.set_major_formatter(mtick.StrMethodFormatter(yfmt))
    ax.grid(axis="y")
    plt.show()


def plot_age_group(df: pd.DataFrame) -> None:
    s = df["Age Group"].value_counts(sort=False)
    plot_bars(
        s, len(df), ICE_BLUE,
        "Admissions by Age Group",
        "Validated extract spans ages 18-85 with uniform density",
        labels_x=[lbl.replace(" (", "\n(") for lbl in s.index.astype(str)],
    )


def plot_conditions(df: pd.DataFrame) -> None:
    s = df["Medical Condition"].value_counts()
    colors = [CRIMSON if i == 0 else STEEL for i in range(len(s))]
    plot_bars(
        s, len(df), colors,
        "Admissions by Medical Condition",
        "Leading condition highlighted in Clinical Crimson; 16.4%-17.2% share range",
    )


def plot_urgency(df: pd.DataFrame) -> None:
    s = df["Admission Type"].value_counts().reindex(["Elective", "Urgent", "Emergency"])
    plot_bars(
        s, len(df), [STEEL, ICE_BLUE, CRIMSON],
        "Admissions by Urgency Type",
        "Emergency admissions highlighted in Clinical Crimson (32.8% of stays)",
        width=0.48,
    )


def plot_payers(df: pd.DataFrame) -> None:
    s = df["Insurance Provider"].value_counts()
    comm = iter(COMMERCIAL_LADDER)
    colors = [ICE_BLUE if p == "Medicare" else next(comm) for p in s.index]
    plot_bars(
        s, len(df), colors,
        "Admissions by Insurance Provider",
        "Commercial insurers in Crimson-Rose ladder vs. Government Medicare in Ice Blue",
    )


def plot_monthly_admissions(monthly: pd.DataFrame) -> None:
    s = monthly["admissions"]
    plot_trend(
        s, CRIMSON,
        "Monthly Admissions Trend (59 Complete Months)",
        f"June 2019 - April 2024 | Mean {s.mean():.0f} admissions/month (range 691-911)",
        "Admissions", "{x:,.0f}", "{:,.0f}", f"Mean: {s.mean():.0f}/mo",
    )


def plot_monthly_billing(monthly: pd.DataFrame, r_month: float) -> None:
    s = monthly["billed_m"]
    plot_trend(
        s, ICE_BLUE,
        "Monthly Gross Billing Trend (59 Complete Months)",
        f"Co-moves closely with monthly volume (r = {r_month:.2f}, p < 1e-20)",
        "Gross billing ($M)", "${x:,.0f}M", "${:,.1f}M", f"Mean: ${s.mean():.1f}M/mo",
    )


def plot_tier_billing(tier_prof: pd.DataFrame) -> None:
    _, ax = new_fig(
        "Gross Billing by Billing Tier",
        "Equal 25% admission quartiles; Tier 4 generates 43.0% of billing (6.1x Tier 1)",
    )
    t_lbl = ["Tier 1\n(<$13.3K)", "Tier 2\n($13.3K-$25.6K)", "Tier 3\n($25.6K-$37.9K)", "Tier 4\n(>$37.9K)"]
    t_m = tier_prof["Total billed ($M)"].to_numpy()
    t_sh = tier_prof["Revenue share (%)"].to_numpy()
    bars = ax.bar(t_lbl, t_m, color=[SLATE, STEEL, ICE_BLUE, CRIMSON], width=0.52)
    lbls = [
        f"${m:,.1f}M\n({s:.1f}%)" if i < 3 else f"${m:,.1f}M\n({s:.1f}% · 6.1x T1)"
        for i, (m, s) in enumerate(zip(t_m, t_sh))
    ]
    ax.bar_label(bars, labels=lbls, padding=4, fontsize=8.8, fontweight="bold", color=TEXT_HI)
    ax.set(ylim=(0, t_m.max() * 1.24), ylabel="Total billed ($M)")
    ax.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}M"))
    ax.grid(axis="y")
    plt.show()


def plot_los_combo(los_prof: pd.DataFrame) -> None:
    _, ax = new_fig(
        "Average Bill vs. Weighted Daily Cost by Stay Band",
        "Flat episode charges (~$25.6K) produce a 6.5x daily cost intensity drop ($6,380/d -> $982/d)",
    )
    lx = np.arange(len(los_prof))
    avg_k = (los_prof["Avg bill ($)"] / 1e3).to_numpy()
    wd = los_prof["Weighted daily ($/d)"].to_numpy()
    ax.bar(lx, avg_k, width=0.48, color=ICE_BLUE, alpha=0.82, label="Avg bill ($K, left)")
    ax.set_xticks(lx, los_prof.index.astype(str))
    ax.set(ylim=(0, 38), ylabel="Average bill ($K)")
    ax.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}K"))
    ax.grid(axis="y")
    for i, v in enumerate(avg_k):
        ax.text(i, v - 3.2, f"${v:.1f}K", ha="center", va="center", color="#0B1220", fontsize=8.8, fontweight="bold")
    ax_tw = ax.twinx()
    ax_tw.spines["top"].set_visible(False)
    ax_tw.spines["left"].set_visible(False)
    ax_tw.spines["right"].set_color(ROSE)
    ax_tw.plot(lx, wd, color=CRIMSON, marker="o", markersize=7.5, markeredgecolor=TEXT_HI, linewidth=2.5, label="Weighted daily cost ($/d, right)")
    ax_tw.set(ylim=(0, 7800), ylabel="Weighted daily cost ($/day)")
    ax_tw.tick_params(axis="y", colors=ROSE)
    ax_tw.yaxis.label.set_color(ROSE)
    ax_tw.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
    for i, v in enumerate(wd):
        ax_tw.annotate(
            f"${v:,.0f}/d",
            (i, v),
            xytext=(0, 10 if i == 0 else -14),
            textcoords="offset points",
            ha="center",
            va="bottom" if i == 0 else "top",
            fontsize=8.8,
            fontweight="bold",
            color=ROSE,
            bbox={"boxstyle": "round,pad=0.18", "facecolor": FIG_BG, "edgecolor": CRIMSON},
        )
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax_tw.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper right", fontsize=8.6, labelcolor=TEXT_HI)
    plt.show()


def plot_cost_heatmap(cost_matrix_m: pd.DataFrame) -> None:
    mat = cost_matrix_m.to_numpy()
    vmin, vmax = float(mat.min()), float(mat.max())
    _, ax = new_fig(
        "Revenue Concentration Heatmap (LOS Band x Billing Tier)",
        f"16-cell gross billing matrix spans ${vmin:.1f}M to ${vmax:.1f}M",
        (9.4, 4.7),
    )
    hm = sns.heatmap(
        cost_matrix_m,
        annot=False,
        cmap=CRIMSON_CMAP,
        vmin=vmin,
        vmax=vmax,
        linewidths=2.0,
        linecolor=FIG_BG,
        cbar_kws={"label": "Total billed ($M)"},
        ax=ax,
    )
    cbar = hm.collections[0].colorbar
    cbar.ax.yaxis.label.set_color(TEXT_BODY)
    cbar.ax.tick_params(colors=TEXT_BODY)
    for r in range(mat.shape[0]):
        for c in range(mat.shape[1]):
            val = mat[r, c]
            ax.text(c + 0.5, r + 0.5, f"${val:,.1f}M", ha="center", va="center", color="#FFFFFF", fontsize=10.0, fontweight="bold")
    ax.set(xlabel="Billing Tier", ylabel="Length of Stay Band")
    ax.set_xticks([0.5, 1.5, 2.5, 3.5])
    ax.set_xticklabels(["Tier 1 (<$13.3K)", "Tier 2 ($13.3K-$25.6K)", "Tier 3 ($25.6K-$37.9K)", "Tier 4 (>$37.9K)"], rotation=0)
    ax.tick_params(axis="y", rotation=0)
    plt.show()


def plot_spc_chart(monthly: pd.DataFrame, hc_mean: float, hc_low: float, hc_high: float, hc_out: int) -> None:
    hc = monthly["high_cost_pct"]
    _, ax = new_fig(
        "Monthly High-Cost Decile Share (59 Complete Months, SPC +/-1 sigma)",
        f"Centered at {hc_mean:.1f}% mean; {hc_out}/59 months sit outside {hc_low:.1f}%-{hc_high:.1f}% band",
        (9.6, 4.5),
    )
    bar_cols = [CRIMSON if (v < hc_low or v > hc_high) else STEEL for v in hc]
    ax.bar(hc.index, hc.values, width=22, color=bar_cols, edgecolor="none", label="Monthly P90+ share (%)")
    ax.axhspan(hc_low, hc_high, color=ICE_BLUE, alpha=0.14, label=f"+/-1 sigma band ({hc_low:.1f}%-{hc_high:.1f}%)")
    ax.axhline(hc_mean, color=GOLD, linestyle="--", linewidth=1.7, label=f"Mean ({hc_mean:.1f}%)")
    ax.axhline(hc_high, color=ICE_BLUE, linestyle=":", linewidth=1.0)
    ax.axhline(hc_low, color=ICE_BLUE, linestyle=":", linewidth=1.0)
    ax.set(ylim=(0, 15.5), ylabel="Monthly admissions (%)", xlabel="Admission month (partial May 2019 & May 2024 excluded)")
    ax.yaxis.set_major_formatter(mtick.StrMethodFormatter("{x:.0f}%"))
    ax.grid(axis="y")
    ax.legend(loc="upper right", ncol=3, fontsize=8.6, labelcolor=TEXT_HI)
    plt.show()


def plot_billing_hist(df: pd.DataFrame) -> None:
    _, ax = new_fig(
        "Billing Amount Distribution",
        f"Uniform spread ($9.24-$52,764.28, excess kurtosis = {df['Billing Amount'].kurt():.2f}, zero tail outliers)",
    )
    ax.hist(df["Billing Amount"], bins=range(0, 55000, 2500), color=ICE_BLUE, alpha=0.86, edgecolor=FIG_BG, linewidth=0.9)
    mean_b, med_b = float(df["Billing Amount"].mean()), float(df["Billing Amount"].median())
    ax.axvline(mean_b, color=CRIMSON, linestyle="--", linewidth=1.9, label=f"Mean (${mean_b:,.0f})")
    ax.axvline(med_b, color=GOLD, linestyle=":", linewidth=1.8, label=f"Median (${med_b:,.0f})")
    ax.set(xlabel="Billing amount ($)", ylabel="Admissions")
    ax.xaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
    ax.yaxis.set_major_formatter(mtick.StrMethodFormatter("{x:,.0f}"))
    ax.grid(axis="y")
    ax.legend(loc="upper right", fontsize=8.8, labelcolor=TEXT_HI)
    plt.show()


def plot_daily_hist(df: pd.DataFrame, weighted_daily: float, unweighted_daily: float) -> None:
    _, ax = new_fig(
        "Billing per Day Distribution (Clipped at P99)",
        f"Strongly right-skewed (skewness = {df['Billing per Day'].skew():.2f}); unweighted mean doubles weighted daily cost",
    )
    p99_daily = float(df["Billing per Day"].quantile(0.99))
    clipped = df.loc[df["Billing per Day"] <= p99_daily, "Billing per Day"]
    ax.hist(clipped, bins=36, color=CRIMSON, alpha=0.90, edgecolor=FIG_BG, linewidth=0.8)
    ax.axvline(weighted_daily, color=ICE_BLUE, linestyle="--", linewidth=1.9, label=f"Weighted daily cost (${weighted_daily:,.0f}/d)")
    ax.axvline(unweighted_daily, color=GOLD, linestyle=":", linewidth=1.9, label=f"Unweighted mean (${unweighted_daily:,.0f}/d)")
    ax.set(xlabel=f"Billing per day ($/day, 99% <= ${p99_daily:,.0f}/d)", ylabel="Admissions")
    ax.xaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
    ax.yaxis.set_major_formatter(mtick.StrMethodFormatter("{x:,.0f}"))
    ax.grid(axis="y")
    ax.legend(loc="upper right", fontsize=8.8, labelcolor=TEXT_HI)
    plt.show()


def plot_med_heatmap(df: pd.DataFrame) -> None:
    _, ax = new_fig(
        "Medication Share by Medical Condition",
        "0-100% scale demonstrates flat ~20% split across all pairs (chi2 p = 0.4788, V = 0.00993)",
        (9.2, 4.7),
    )
    med_mix = pd.crosstab(df["Medical Condition"], df["Medication"], normalize="index") * 100
    hm = sns.heatmap(
        med_mix,
        annot=True,
        fmt=".1f",
        cmap=CRIMSON_CMAP,
        vmin=0,
        vmax=100,
        linewidths=1.5,
        linecolor=FIG_BG,
        annot_kws={"color": "#FFFFFF", "fontweight": "bold"},
        cbar_kws={"label": "% of condition admissions"},
        ax=ax,
    )
    cbar = hm.collections[0].colorbar
    cbar.ax.yaxis.label.set_color(TEXT_BODY)
    cbar.ax.tick_params(colors=TEXT_BODY)
    ax.set(xlabel="Medication", ylabel="")
    ax.tick_params(axis="y", rotation=0)
    plt.show()


def _slugify(text: str, idx: int) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return f"sec-{idx}-{slug}" if slug else f"sec-{idx}"


def export_executive_html(nb_path: Path | str, html_path: Path | str) -> Path:
    """Export an offline SaaS-grade interactive HTML report with sidebar TOC, copy buttons, and Dark/Light toggle."""
    nb = nbformat.read(Path(nb_path), as_version=4)
    lexer = PythonLexer()
    formatter = HtmlFormatter(nowrap=True)

    toc_items: list[tuple[int, str, str]] = []
    body_blocks: list[str] = []

    for idx, cell in enumerate(nb.cells):
        if cell.cell_type == "markdown":
            raw_md = cell.source.strip()
            m = re.match(r"^(#{1,3})\s+(.*)$", raw_md)
            level = len(m.group(1)) if m else 2
            title = m.group(2) if m else raw_md
            sec_id = _slugify(title, idx)
            if level in (1, 2, 3):
                toc_items.append((level, sec_id, title))
            body_blocks.append(f'<h{level} id="{sec_id}" class="doc-h doc-h{level}">{html_lib.escape(title)}</h{level}>')
            continue

        exec_n = cell.execution_count if cell.execution_count is not None else " "
        highlighted = highlight(cell.source, lexer, formatter)
        raw_escaped = html_lib.escape(cell.source)

        out_blocks: list[str] = []
        for out in cell.get("outputs", []):
            otype = out.get("output_type")
            if otype == "stream":
                txt = html_lib.escape("".join(out.get("text", "")))
                if txt.strip():
                    out_blocks.append(f'<pre class="out-stream">{txt}</pre>')
            elif otype in ("display_data", "execute_result"):
                data = out.get("data", {})
                if "image/png" in data:
                    b64 = "".join(data["image/png"]).strip()
                    out_blocks.append(f'<div class="out-figure"><img src="data:image/png;base64,{b64}" alt="Chart output" /></div>')
                elif "text/html" in data:
                    h = "".join(data["text/html"])
                    if "<style>" in h and "<table" not in h:
                        continue
                    out_blocks.append(f'<div class="out-table">{h}</div>')
                elif "text/plain" in data:
                    txt = html_lib.escape("".join(data["text/plain"]))
                    if txt.strip():
                        out_blocks.append(f'<pre class="out-stream">{txt}</pre>')
            elif otype == "error":
                tb = html_lib.escape("\n".join(out.get("traceback", [])))
                out_blocks.append(f'<pre class="out-error">{tb}</pre>')

        outputs_html = f'<div class="cell-outputs">{"".join(out_blocks)}</div>' if out_blocks else ""
        body_blocks.append(
            f"""
            <article class="code-card">
              <header class="code-bar">
                <div class="code-left">
                  <span class="dots"><i></i><i></i><i></i></span>
                  <span class="lang-pill">Python &bull; In [{exec_n}]</span>
                </div>
                <div class="code-actions">
                  <button type="button" class="btn-mini btn-fold" onclick="toggleFold(this)">Fold</button>
                  <button type="button" class="btn-mini btn-copy" onclick="copyCode(this)">Copy Code</button>
                </div>
              </header>
              <textarea class="raw-src" hidden>{raw_escaped}</textarea>
              <pre class="code-body"><code class="highlight">{highlighted}</code></pre>
              {outputs_html}
            </article>
            """
        )

    toc_html = "\n".join(
        f'<a href="#{sid}" data-target="{sid}" class="toc-link toc-l{lvl}">{html_lib.escape(ttl)}</a>'
        for lvl, sid, ttl in toc_items
    )

    page_html = f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Healthcare Admissions Analysis — Executive Report</title>
<style>
:root {{
  --bg: #0B1220;
  --surface: #111C33;
  --surface-2: #152340;
  --sidebar: rgba(11, 18, 32, 0.84);
  --border: #24375A;
  --grid: #1E3254;
  --crimson: #E11D48;
  --rose: #FB7185;
  --ice: #38BDF8;
  --text-hi: #F8FAFC;
  --text-body: #CBD5E1;
  --text-muted: #94A3B8;
  --h2-bg: #162442;
  --h3-color: #93C5FD;
  --code-bg: #111C33;
  --code-bar: #0D1629;
  --kw: #FB7185;
  --fn: #38BDF8;
  --cls: #FBBF24;
  --str: #34D399;
  --num: #C084FC;
  --op: #94A3B8;
  --var: #F8FAFC;
  --shadow: 0 8px 28px rgba(0, 0, 0, 0.38);
}}
html[data-theme="light"] {{
  --bg: #F8FAFC;
  --surface: #FFFFFF;
  --surface-2: #F1F5F9;
  --sidebar: rgba(248, 250, 252, 0.88);
  --border: #CBD5E1;
  --grid: #E2E8F0;
  --crimson: #A81228;
  --rose: #A81228;
  --ice: #0369A1;
  --text-hi: #0F172A;
  --text-body: #1E293B;
  --text-muted: #475569;
  --h2-bg: #EFF6FF;
  --h3-color: #1E3A8A;
  --code-bg: #FFFFFF;
  --code-bar: #F1F5F9;
  --kw: #A81228;
  --fn: #0369A1;
  --cls: #B45309;
  --str: #047857;
  --num: #6D28D9;
  --op: #475569;
  --var: #0F172A;
  --shadow: 0 4px 18px rgba(15, 23, 42, 0.08);
}}
* {{ box-sizing: border-box; }}
html {{ scroll-behavior: smooth; }}
body {{
  margin: 0;
  background: var(--bg);
  color: var(--text-body);
  font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
  line-height: 1.5;
}}
.sidebar {{
  position: fixed;
  top: 0; left: 0; bottom: 0;
  width: 290px;
  background: var(--sidebar);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  z-index: 40;
  transition: transform 0.22s ease;
}}
body.sidebar-collapsed .sidebar {{ transform: translateX(-290px); }}
body.sidebar-collapsed .main-wrap {{ margin-left: 0; }}
.side-head {{
  padding: 16px;
  border-bottom: 1px solid var(--border);
}}
.side-brand {{
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.04em;
  color: var(--text-hi);
  text-transform: uppercase;
  display: flex;
  align-items: center;
  gap: 8px;
}}
.brand-dot {{
  width: 10px; height: 10px; border-radius: 50%;
  background: var(--crimson);
  box-shadow: 0 0 10px var(--crimson);
}}
.toc-search {{
  margin-top: 10px;
  width: 100%;
  padding: 7px 10px;
  border-radius: 6px;
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text-hi);
  font-size: 12px;
  outline: none;
}}
.toc-search:focus {{ border-color: var(--crimson); }}
.toc-nav {{
  flex: 1;
  overflow-y: auto;
  padding: 10px 10px 24px;
}}
.toc-link {{
  display: block;
  padding: 5px 10px;
  margin: 2px 0;
  border-radius: 6px;
  color: var(--text-muted);
  text-decoration: none;
  font-size: 12px;
  border-left: 3px solid transparent;
  transition: all 0.14s ease;
}}
.toc-link.toc-l1 {{ font-weight: 700; color: var(--text-hi); }}
.toc-link.toc-l2 {{ font-weight: 700; color: var(--text-hi); margin-top: 8px; }}
.toc-link.toc-l3 {{ padding-left: 20px; font-size: 11.5px; }}
.toc-link:hover {{ color: var(--text-hi); background: rgba(56, 189, 248, 0.1); }}
.toc-link.active {{
  color: #FFFFFF;
  background: rgba(225, 29, 72, 0.22);
  border-left-color: var(--crimson);
  font-weight: 700;
}}
html[data-theme="light"] .toc-link.active {{ color: #A81228; background: #FDE8EC; }}
.main-wrap {{
  margin-left: 290px;
  min-height: 100vh;
  transition: margin-left 0.22s ease;
}}
.topbar {{
  position: sticky;
  top: 0;
  z-index: 30;
  background: var(--sidebar);
  backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--border);
  padding: 10px 28px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}}
.toolbar-group {{ display: flex; gap: 8px; align-items: center; }}
.btn-top {{
  background: var(--surface);
  color: var(--text-hi);
  border: 1px solid var(--border);
  border-radius: 7px;
  padding: 6px 12px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
}}
.btn-top:hover {{ border-color: var(--crimson); color: var(--rose); }}
.content {{ max-width: 1120px; margin: 0 auto; padding: 24px 28px 64px; }}
.hero {{
  background: linear-gradient(135deg, #13233F 0%, #1E3A5F 68%, #881337 100%);
  border: 1px solid #24375A;
  border-bottom: 3px solid #E11D48;
  border-radius: 12px;
  padding: 20px 24px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
  margin-bottom: 18px;
}}
.hero-kicker {{ color: #93C5FD; font-size: 11px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; }}
.hero-title {{ color: #FFFFFF; font-size: 24px; font-weight: 700; margin: 4px 0 6px; }}
.hero-sub {{ color: #CBD5E1; font-size: 13px; margin: 0; }}
.kpi-strip {{
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
  margin-bottom: 24px;
}}
.kpi-card {{
  background: var(--surface);
  border: 1px solid var(--border);
  border-top: 3px solid var(--crimson);
  border-radius: 10px;
  padding: 12px 16px;
  box-shadow: var(--shadow);
}}
.kpi-label {{ color: var(--text-muted); font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; }}
.kpi-val {{ color: var(--text-hi); font-size: 21px; font-weight: 700; margin-top: 4px; font-variant-numeric: tabular-nums; }}
.doc-h1 {{ display: none; }}
.doc-h2 {{
  color: var(--text-hi);
  background: var(--h2-bg);
  border-left: 4px solid var(--crimson);
  border-radius: 0 8px 8px 0;
  padding: 8px 14px;
  margin: 28px 0 10px;
  font-size: 17px;
  font-weight: 700;
  scroll-margin-top: 64px;
}}
.doc-h3 {{
  color: var(--h3-color);
  border-bottom: 1px solid var(--border);
  padding-bottom: 4px;
  margin: 18px 0 10px;
  font-size: 14px;
  font-weight: 700;
  scroll-margin-top: 64px;
}}
.code-card {{
  background: var(--surface);
  border: 1px solid var(--border);
  border-left: 4px solid var(--ice);
  border-radius: 10px;
  margin-bottom: 14px;
  box-shadow: var(--shadow);
  overflow: hidden;
}}
.code-card:focus-within, .code-card:hover {{ border-left-color: var(--crimson); }}
.code-bar {{
  background: var(--code-bar);
  border-bottom: 1px solid var(--border);
  padding: 6px 12px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}}
.code-left {{ display: flex; align-items: center; gap: 10px; }}
.dots i {{ display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 4px; }}
.dots i:nth-child(1) {{ background: #E11D48; }}
.dots i:nth-child(2) {{ background: #F59E0B; }}
.dots i:nth-child(3) {{ background: #22C55E; }}
.lang-pill {{
  font-family: 'Cascadia Code', Consolas, monospace;
  font-size: 11.5px;
  font-weight: 700;
  color: var(--ice);
}}
.code-actions {{ display: flex; gap: 6px; }}
.btn-mini {{
  background: var(--surface);
  color: var(--text-body);
  border: 1px solid var(--border);
  border-radius: 5px;
  padding: 2px 9px;
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
}}
.btn-mini:hover {{ border-color: var(--crimson); color: var(--rose); }}
.code-body {{
  margin: 0;
  padding: 12px 16px;
  background: var(--code-bg);
  overflow-x: auto;
  font-family: 'Cascadia Code', Consolas, monospace;
  font-size: 13px;
  line-height: 1.5;
  color: var(--var);
}}
.code-card.folded .code-body {{ display: none; }}
.cell-outputs {{
  border-top: 1px solid var(--border);
  padding: 12px 16px;
  background: var(--surface);
}}
.out-stream {{
  margin: 0 0 8px;
  padding: 10px 12px;
  border-radius: 7px;
  background: var(--surface-2);
  border: 1px solid var(--border);
  color: var(--text-hi);
  font-family: 'Cascadia Code', Consolas, monospace;
  font-size: 12px;
  overflow-x: auto;
}}
.out-error {{
  margin: 0;
  padding: 10px 12px;
  border-radius: 7px;
  background: rgba(225, 29, 72, 0.14);
  border: 1px solid var(--crimson);
  color: #FDA4AF;
  font-size: 12px;
  overflow-x: auto;
}}
.out-table {{ overflow-x: auto; }}
table.dataframe {{
  width: auto;
  min-width: 420px;
  background: var(--surface);
  color: var(--text-hi);
  border: 1px solid var(--border);
  border-top: 3px solid var(--crimson);
  border-radius: 8px;
  border-collapse: separate;
  border-spacing: 0;
  overflow: hidden;
  font-size: 12px;
}}
table.dataframe thead th {{
  background: #0B1220;
  color: #FFFFFF;
  font-weight: 700;
  padding: 8px 12px;
  text-align: left;
  border-bottom: 1px solid var(--border);
}}
html[data-theme="light"] table.dataframe thead th {{ background: #13233F; color: #FFFFFF; }}
table.dataframe tbody th, table.dataframe tbody td {{
  padding: 6px 12px;
  border-bottom: 1px solid var(--grid);
  color: var(--text-hi);
  font-variant-numeric: tabular-nums;
}}
table.dataframe tbody td {{ text-align: right; }}
table.dataframe tbody tr:nth-child(even) {{ background: var(--surface-2); }}
table.dataframe tbody tr:hover {{ background: rgba(225, 29, 72, 0.14); }}
.out-figure {{ text-align: center; padding: 4px 0; }}
.out-figure img {{
  max-width: 100%;
  height: auto;
  border-radius: 8px;
  border: 1px solid var(--border);
}}
.highlight .k, .highlight .kn, .highlight .kd, .highlight .kc {{ color: var(--kw); font-weight: 700; }}
.highlight .nf, .highlight .fm, .highlight .nb {{ color: var(--fn); }}
.highlight .nc {{ color: var(--cls); font-weight: 700; }}
.highlight .s, .highlight .s1, .highlight .s2, .highlight .sa, .highlight .si {{ color: var(--str); }}
.highlight .mi, .highlight .mf, .highlight .mh {{ color: var(--num); }}
.highlight .o, .highlight .ow, .highlight .p {{ color: var(--op); }}
.highlight .n, .highlight .bp {{ color: var(--var); }}
@media (max-width: 960px) {{
  .sidebar {{ transform: translateX(-290px); }}
  .main-wrap {{ margin-left: 0; }}
  .kpi-strip {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
}}
</style>
</head>
<body>
<aside class="sidebar">
  <div class="side-head">
    <div class="side-brand"><span class="brand-dot"></span>Clinical Analytics TOC</div>
    <input id="tocSearch" class="toc-search" type="search" placeholder="Filter sections..." oninput="filterToc(this.value)" />
  </div>
  <nav class="toc-nav" id="tocNav">
    {toc_html}
  </nav>
</aside>
<div class="main-wrap">
  <header class="topbar">
    <div class="toolbar-group">
      <button type="button" class="btn-top" onclick="document.body.classList.toggle('sidebar-collapsed')">&#9776; Sidebar</button>
      <button type="button" class="btn-top" id="btnAllCode" onclick="toggleAllCode()">Collapse All Code</button>
    </div>
    <div class="toolbar-group">
      <button type="button" class="btn-top" id="btnTheme" onclick="toggleTheme()">Switch to Light Theme</button>
    </div>
  </header>
  <main class="content">
    <section class="hero">
      <div class="hero-kicker">Validated Power BI Contract &bull; May 2019 &ndash; May 2024</div>
      <h1 class="hero-title">Healthcare Admissions Analysis</h1>
      <p class="hero-sub">49,904 validated inpatient admissions across 28 Power BI schema columns &bull; Dark Midnight Navy &amp; Clinical Crimson Design System</p>
    </section>
    <section class="kpi-strip">
      <div class="kpi-card"><div class="kpi-label">Admissions</div><div class="kpi-val">49,904</div></div>
      <div class="kpi-card"><div class="kpi-label">Gross Billed</div><div class="kpi-val">$1,277.8M</div></div>
      <div class="kpi-card"><div class="kpi-label">Patient Days</div><div class="kpi-val">773,516</div></div>
      <div class="kpi-card"><div class="kpi-label">Weighted Daily Cost</div><div class="kpi-val">$1,651.98/d</div></div>
    </section>
    {"".join(body_blocks)}
  </main>
</div>
<script>
function copyCode(btn) {{
  const card = btn.closest('.code-card');
  const txt = card.querySelector('.raw-src').value;
  navigator.clipboard.writeText(txt).then(() => {{
    btn.textContent = 'Copied!';
    setTimeout(() => {{ btn.textContent = 'Copy Code'; }}, 1400);
  }});
}}
function toggleFold(btn) {{
  const card = btn.closest('.code-card');
  card.classList.toggle('folded');
  btn.textContent = card.classList.contains('folded') ? 'Expand' : 'Fold';
}}
let allFolded = false;
function toggleAllCode() {{
  allFolded = !allFolded;
  document.querySelectorAll('.code-card').forEach(c => {{
    c.classList.toggle('folded', allFolded);
    c.querySelector('.btn-fold').textContent = allFolded ? 'Expand' : 'Fold';
  }});
  document.getElementById('btnAllCode').textContent = allFolded ? 'Expand All Code' : 'Collapse All Code';
}}
function toggleTheme() {{
  const root = document.documentElement;
  const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
  root.setAttribute('data-theme', next);
  document.getElementById('btnTheme').textContent = next === 'dark' ? 'Switch to Light Theme' : 'Switch to Dark Theme';
}}
function filterToc(q) {{
  const needle = q.trim().toLowerCase();
  document.querySelectorAll('.toc-link').forEach(a => {{
    a.style.display = !needle || a.textContent.toLowerCase().includes(needle) ? 'block' : 'none';
  }});
}}
const obs = new IntersectionObserver((entries) => {{
  entries.forEach(e => {{
    if (e.isIntersecting) {{
      document.querySelectorAll('.toc-link').forEach(l => l.classList.remove('active'));
      const hit = document.querySelector('.toc-link[data-target="' + e.target.id + '"]');
      if (hit) hit.classList.add('active');
    }}
  }});
}}, {{ rootMargin: '-15% 0px -70% 0px' }});
document.querySelectorAll('.doc-h2, .doc-h3').forEach(el => obs.observe(el));
</script>
</body>
</html>
"""
    out_file = Path(html_path)
    out_file.write_text(page_html, encoding="utf-8")
    return out_file
