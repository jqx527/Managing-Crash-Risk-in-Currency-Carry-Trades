import matplotlib.pyplot as plt
import matplotlib as mpl
import pandas as pd
import statsmodels.api as sm
import numpy as np
import os
import re
from collections import OrderedDict

# This file contains functions to generate plots and LaTeX tables for the paper. It does not contain any data processing or analysis logic.

# Set global plotting style
plt.rcParams.update({
    "font.family": ["DejaVu Serif", "serif"],  
    "figure.facecolor": "white",
    "axes.facecolor":   "white",
})

# Tables to generate LaTeX code for various results. Note that these functions are primarily AI generated. 

############ TABLE 1 ###########
def table_1(summary_stats):
    caption = "Summary statistics for single-currency carry trade returns"
    label = "tab:carry-summary-stats"
    notes = (
        r"Notes: The table reports summary statistics for monthly carry returns using the naïve carry strategy for each currency in the sample. The mean and standard deviation of the exchange rate changes ($\Delta e_{t}$) is also reported. The Sharp ratio is annualized."
    )

    lines = []
    lines.append(r"\begin{table}[!htbp]")
    lines.append(r"  \centering")
    lines.append(fr"  \caption{{{caption}}}")
    lines.append(fr"  \label{{{label}}}")
    lines.append(r"  \setlength{\tabcolsep}{4pt}")
    lines.append(r"  \begin{tabular}{lccccccccc|c}")  # l + 9c + |c = 11 cols
    lines.append(r"    \toprule")

    # ---- Grouped headers ----
    lines.append(
        r"    & \multicolumn{3}{c}{\textbf{Metadata}}"
        r" & \multicolumn{2}{c}{\textbf{$\Delta e_{t}$}}"
        r" & \multicolumn{4}{c|}{\textbf{Carry returns}}"
        r" & \multicolumn{1}{c}{\textbf{Performance}} \\"
    )

    lines.append(
        r"    \cmidrule(lr){2-4} \cmidrule(lr){5-6} \cmidrule(lr){7-10} \cmidrule(lr){11-11}"
    )

    # ---- Column headers ----
    lines.append(
        r"    \textbf{Currency}"
        r" & \textbf{First obs.} & \textbf{Obs} & \textbf{Class.}"
        r" & \textbf{Mean} & \textbf{Std}"
        r" & \textbf{Mean} & \textbf{Std} & \textbf{Skew} & \textbf{Kurtosis}"
        r" & \textbf{Sharpe} \\"
    )
    lines.append(r"    \midrule")

    # Formatting helper
    def f(x):
        return "" if pd.isnull(x) else f"{x:.4f}"

    for idx, row in summary_stats.iterrows():

        first_obs = "" if pd.isnull(row["First observation"]) else str(row["First observation"])
        obs_str = "" if pd.isnull(row["Obs"]) else f"{int(row['Obs'])}"
        class_str = "" if pd.isnull(row["Classification"]) else str(row["Classification"])

        line = (
            f"    {idx} & "
            f"{first_obs} & {obs_str} & {class_str} & "
            # Δe_t block: use d_e Mean / d_e Std
            f"{f(row['d_e Mean'])} & {f(row['d_e Std'])} & "
            # Carry returns block: Mean, Std, Skew, Kurtosis
            f"{f(row['Mean'])} & {f(row['Std'])} & {f(row['Skew'])} & {f(row['Kurtosis'])} & "
            # Performance
            f"{f(row['Sharpe'])} \\\\"
        )
        lines.append(line)

    lines.append(r"    \bottomrule")
    lines.append(r"  \end{tabular}")
    # ---- Table notes ----
    lines.append(r"  \vspace{0.5em}")
    lines.append(r"  \begin{minipage}{\linewidth}")
    lines.append(r"    \footnotesize")
    lines.append(f"    {notes}")
    lines.append(r"  \end{minipage}")

    lines.append(r"\end{table}")

    latex_str = "\n".join(lines)

    with open("Tables/table_1.tex", "w") as f:
        f.write(latex_str)


########### TABLE 2 ###########
def table_2(carry_trade_summary_all,
            carry_trade_summary_g10,
            out_path="Tables/table_2.tex"):
    """
    Create a LaTeX table with summary statistics for carry trade models:
    Panel A: All currencies
    Panel B: G10 currencies
    """

    caption = "Summary statistics for carry trade strategies: full sample vs G10 currencies"
    label = "tab:carry-models-all-vs-g10"
    notes = (
    r"Notes: Panel A reports out-of-sample (January 2005 - September 2025) performance using the full currency universe and Panel B restricts the sample to G10 currencies. The moments are computed from monthly portfolio returns. Hit-rate is the fraction of correct directional predictions of the exchange rate changes. The Sharpe ratio is annualized."
)

    lines = []
    lines.append(r"\begin{table}[htb]")
    lines.append(r"  \centering")
    lines.append(fr"  \caption{{{caption}}}")
    lines.append(fr"  \label{{{label}}}")

    # Columns:
    # 1: Model
    # 2–5: Carry returns (Mean, Std, Skew, Kurtosis)
    # 6–7: Performance (Sharpe, Hit-rate)
    lines.append(r"  \begin{tabular}{lcccc|cc}")
    lines.append(r"    \toprule")

    # ---- Grouped headers ----
    lines.append(
        r"    & \multicolumn{4}{c|}{\textbf{Carry returns}}"
        r" & \multicolumn{2}{c}{\textbf{Performance}} \\"
    )
    lines.append(
        r"    \cmidrule(lr){2-5} \cmidrule(lr){6-7}"
    )

    # ---- Column headers ----
    lines.append(
        r"    \textbf{Model}"
        r" & \textbf{Mean} & \textbf{Std} & \textbf{Skew} & \textbf{Kurtosis}"
        r" & \textbf{Sharpe} & \textbf{Hit-rate} \\"
    )
    lines.append(r"    \midrule")

    # Formatting helper
    def f(x):
        return "" if pd.isnull(x) else f"{x:.4f}"

    # ---------- Panel A: All currencies ----------
    lines.append(r"    \multicolumn{7}{l}{\textbf{Panel A: All currencies}} \\")
    for idx, row in carry_trade_summary_all.iterrows():
        line = (
            f"    {idx} & "
            f"{f(row['Mean'])} & "
            f"{f(row['Std'])} & "
            f"{f(row['Skew'])} & "
            f"{f(row['Kurtosis'])} & "
            f"{f(row['Sharpe'])} & "
            f"{f(row['Hit-rate']) if not pd.isnull(row['Hit-rate']) else ''} \\\\"
        )
        # small tweak to ensure we actually use the formatter on Hit-rate:
        line = line.replace(str(row['Hit-rate']), f(row['Hit-rate']))
        lines.append(line)

    lines.append(r"    \midrule")

    # ---------- Panel B: G10 currencies ----------
    lines.append(r"    \multicolumn{7}{l}{\textbf{Panel B: G10 currencies}} \\")
    for idx, row in carry_trade_summary_g10.iterrows():
        line = (
            f"    {idx} & "
            f"{f(row['Mean'])} & "
            f"{f(row['Std'])} & "
            f"{f(row['Skew'])} & "
            f"{f(row['Kurtosis'])} & "
            f"{f(row['Sharpe'])} & "
            f"{f(row['Hit-rate'])} \\\\"
        )
        lines.append(line)

    lines.append(r"    \bottomrule")
    lines.append(r"  \end{tabular}")
    # ---- Table notes ----
    lines.append(r"  \vspace{0.5em}")
    lines.append(r"  \begin{minipage}{\linewidth}")
    lines.append(r"    \footnotesize")
    lines.append(f"    {notes}")
    lines.append(r"  \end{minipage}")

    lines.append(r"\end{table}")

    latex_str = "\n".join(lines)

    with open(out_path, "w") as f:
        f.write(latex_str)


########### TABLE 3 ###########
def table_3(summary_tables,
            out_path="Tables/table_3.tex"):

    caption = "Out-of-sample performance of carry trade strategies across weighting and exposure schemes"
    label = "tab:carry-weighting-exposure-big"
    notes = (
    r"Notes: Each panel corresponds to a portfolio construction rule shown in the panel header. $w^T_{i,t}$, $w^R_{i,t}$, and $w^S_{i,t}$ denote thresholded, rank-normalized, and sign-based weights, respectively, while $s_{i,t}$ denotes the raw signal. "
    r"Gross-normalized weights satisfy $\sum_i | \tilde{w}_{i,t} | = 1$, and L2-normalized weights satisfy $\left(\sum_i \tilde{w}_{i,t}^2\right)^{1/2}=1$. "
    r"Statistics are computed from monthly out-of-sample (January 2005 - September 2025) returns."
)

    # Helper to parse the scheme from the dict key
    def parse_scheme_from_key(key):
        # Expect "weights_<weights>_exposure_<exposure>"
        if not key.startswith("weights_"):
            raise ValueError(f"Unexpected key format: {key}")
        tmp = key[len("weights_"):]  # "<weights>_exposure_<exposure>"
        weights_part, exposure_part = tmp.split("_exposure_")

        # Normalize "None" strings to actual None
        weights = None if weights_part in ("None", "null", "nan") else weights_part
        exposure = None if exposure_part in ("None", "null", "nan") else exposure_part
        return weights, exposure

    # Mapping from (weights, exposure) -> LaTeX formula for the panel title
    panel_formula_map = {
        ("raw", None): r"$w_{i,t}=s_{i,t}$",
        ("thresholded", None): r"$w_{i,t}=w_{i,t}^{T}$",
        ("raw", "gross"): r"$\tilde{w}_{i,t}=s_{i,t}/\sum_j |s_{j,t}|$",
        ("rank", "gross"): r"$\tilde{w}_{i,t}=w^{R}_{i,t}/\sum_j |w^{R}_{j,t}|$",
        ("thresholded", "gross"): r"$\tilde{w}_{i,t}=w^{T}_{i,t}/\sum_j |w^{T}_{j,t}|$",
        (None, "l2"): r"$\tilde{w}_{i,t}=w^S_{i,t}/\left(\sum_j (w^S_{j,t})^2\right)^{1/2}$",
        ("raw", "l2"): r"$\tilde{w}_{i,t}=s_{i,t}/\left(\sum_j (s_{j,t})^2\right)^{1/2}$",
        ("thresholded", "l2"): r"$\tilde{w}_{i,t}=w^T_{i,t}/\left(\sum_j (w^T_{j,t})^2\right)^{1/2}$",
    }

    # Numbered panels: A, B, C, ...
    panel_letters = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

    lines = []
    lines.append(r"\begin{table}[!p]")
    lines.append(r"  \centering")
    lines.append(r"  \small")
    lines.append(r"  \renewcommand{\arraystretch}{0.65}")
    lines.append(fr"  \caption{{{caption}}}")
    lines.append(fr"  \label{{{label}}}")
    lines.append(r"  \begin{tabular}{lcccc|c}")
    lines.append(r"    \toprule")

    # ---- Grouped header (only once at the top) ----
    lines.append(
        r"    & \multicolumn{4}{c|}{\textbf{Carry returns}}"
        r" & \multicolumn{1}{c}{\textbf{Performance}} \\"
    )
    lines.append(r"    \cmidrule(lr){2-5} \cmidrule(lr){6-6}")
    lines.append(
        r"    \textbf{Model}"
        r" & \textbf{Mean} & \textbf{Std} & \textbf{Skew} & \textbf{Kurtosis}"
        r" & \textbf{Sharpe} \\"
    )
    lines.append(r"    \midrule")

    # Number formatting helper
    def f(x):
        return "" if pd.isnull(x) else f"{x:.4f}"

    # Iterate in insertion order
    for panel_idx, (key, df) in enumerate(summary_tables.items()):
        weights, exposure = parse_scheme_from_key(key)
        panel_letter = panel_letters[panel_idx]

        panel_formula = panel_formula_map.get(
            (weights, exposure),
            ""  # fallback (should not happen with your current list)
        )

        # Panel header – no f-string brace issues, just concatenation
        panel_header = (
            "    \\multicolumn{6}{l}{\\textbf{Panel "
            + panel_letter
            + ": "
            + panel_formula
            + "}} \\\\"
        )
        lines.append(panel_header)

        # Rows for each model within this scheme
        for idx, row in df.iterrows():
            line = (
                f"    {idx} & "
                f"{f(row['Mean'])} & "
                f"{f(row['Std'])} & "
                f"{f(row['Skew'])} & "
                f"{f(row['Kurtosis'])} & "
                f"{f(row['Sharpe'])} \\\\"
            )
            lines.append(line)

        # Separator between panels (but not a full bottomrule yet)
        lines.append(r"    \midrule")

    # Replace the last \midrule with \bottomrule
    if lines[-1].strip() in (r"\midrule", r"    \midrule"):
        lines[-1] = r"    \bottomrule"
    else:
        lines.append(r"    \bottomrule")

    lines.append(r"  \end{tabular}")
    # ---- Table notes ----
    lines.append(r"  \vspace{0.5em}")
    lines.append(r"  \begin{minipage}{\linewidth}")
    lines.append(r"    \footnotesize")
    lines.append(f"    {notes}")
    lines.append(r"  \end{minipage}")

    lines.append(r"\end{table}")

    latex_str = "\n".join(lines)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        f.write(latex_str)

    
############ HELPERS FOR TABLE 4 and TABLE 5 ###########
def _infer_scheme_from_label(model_name: str):
    name = str(model_name).lower()

    # exposure
    exposure = None
    if "l2" in name:
        exposure = "l2"
    elif "gross" in name:
        exposure = "gross"
    # weights
    weights = "sign"  # default
    if "threshold" in name:
        weights = "thresholded"
    elif "rank" in name:
        weights = "rank"
    elif "raw" in name:
        weights = "raw"

    return (weights, exposure)

def _base_model_name(model_name: str) -> str:
    return re.sub(r"\s*\(.*\)\s*$", "", str(model_name)).strip()

############# TABLE 4 ###########
def table_4(
    df: pd.DataFrame,
    caption: str = "Performance by Currency Class",
    label: str = "tab:currency-class-performance",
    out_path: str = "Tables/table_4.tex",
) -> str:

    notes = (
        r"Notes: Portfolios are decomposed by currency classification (safe-haven, neutral, and emerging market). "
        r"Moments are computed from monthly out-of-sample (January 2005 - September 2025) returns attributable to each group under the stated weighting scheme."
    )

    def f(x):
        return "" if pd.isnull(x) else f"{x:.4f}"

    panel_formula_map = {
        ("sign", None): r"$w_{i,t}=\mathrm{sign}(s_{i,t})$",
        ("raw", None): r"$w_{i,t}=s_{i,t}$",
        ("thresholded", None): r"$w_{i,t}=w_{i,t}^{T}$",
        ("raw", "gross"): r"$\tilde{w}_{i,t}=s_{i,t}/\sum_j |s_{i,t}|$",
        ("rank", "gross"): r"$\tilde{w}_{i,t}=w^{R}_{i,t}/\sum_j |w^{R}_{i,t}|$",
        ("thresholded", "gross"): r"$\tilde{w}_{i,t}=w^{T}_{i,t}/\sum_j |w^{T}_{i,t}|$",
        ("sign", "l2"): r"$\tilde{w}_{i,t}=w^S_{i,t}/\left(\sum_j (w^S_{j,t})^2\right)^{1/2}$",
        ("raw", "l2"): r"$\tilde{w}_{i,t}=s_{i,t}/\left(\sum_j (s_{i,t})^2\right)^{1/2}$",
        ("thresholded", "l2"): r"$\tilde{w}_{i,t}=w^T_{i,t}/\left(\sum_j (w^T_{j,t})^2\right)^{1/2}$",
    }

    # --- group models by scheme, preserving order of appearance ---
    grouped_models: dict[tuple[str, str | None], list[str]] = OrderedDict()
    for model in df.index:
        scheme_key = _infer_scheme_from_label(model)
        grouped_models.setdefault(scheme_key, []).append(model)

    lines = []
    lines.append(r"\begin{table}[htbp]")
    lines.append(r"  \centering")
    lines.append(fr"  \caption{{{caption}}}")
    lines.append(fr"  \label{{{label}}}")
    lines.append(r"  \begin{tabular}{lccc|ccc|ccc}")
    lines.append(r"    \toprule")

    lines.append(
        r"    & \multicolumn{3}{c|}{\textbf{Safe-Haven}}"
        r" & \multicolumn{3}{c|}{\textbf{Neutral}}"
        r" & \multicolumn{3}{c}{\textbf{EM}} \\"
    )
    lines.append(r"    \cmidrule(lr){2-4} \cmidrule(lr){5-7} \cmidrule(lr){8-10}")
    lines.append(
        r"    \textbf{Model} & Mean & Std & Sharpe"
        r" & Mean & Std & Sharpe"
        r" & Mean & Std & Sharpe \\"
    )
    lines.append(r"    \midrule")

    for scheme_key, model_list in grouped_models.items():
        formula = panel_formula_map.get(scheme_key, "")
        if formula:
            lines.append(f"    \\multicolumn{{10}}{{l}}{{{formula}}} \\\\")

        for model in model_list:
            row = df.loc[model]
            pretty = _base_model_name(model)
            lines.append(
                f"    {pretty} & "
                f"{f(row['safe_haven Mean'])} & {f(row['safe_haven Std'])} & {f(row['safe_haven Sharpe'])} & "
                f"{f(row['neutral Mean'])} & {f(row['neutral Std'])} & {f(row['neutral Sharpe'])} & "
                f"{f(row['em Mean'])} & {f(row['em Std'])} & {f(row['em Sharpe'])} \\\\"
            )

        lines.append(r"    \midrule")

    if lines[-1].strip() in (r"\midrule", r"    \midrule"):
        lines[-1] = r"    \bottomrule"
    else:
        lines.append(r"    \bottomrule")

    lines.append(r"  \end{tabular}")
    lines.append(r"  \vspace{0.5em}")
    lines.append(r"  \begin{minipage}{\linewidth}")
    lines.append(r"    \footnotesize")
    lines.append(f"    {notes}")
    lines.append(r"  \end{minipage}")
    lines.append(r"\end{table}")

    latex_str = "\n".join(lines)
    with open(out_path, "w") as f_out:
        f_out.write(latex_str)


def table_5(
    df: pd.DataFrame,
    caption: str = "Performance by VIX Regime",
    label: str = "tab:regime-performance",
    out_path: str = "Tables/table_5.tex",
) -> str:
    """
    df: output from regime_performance_table(...)
        index = model labels (unique), e.g.
            'TECM (sign)', 'TECM (thresholded)', 'TECM (thresholded, l2)'
        columns:
            ['High VIX Mean','High VIX Std','High VIX Sharpe',
             'Low VIX Mean','Low VIX Std','Low VIX Sharpe']

    Groups rows by scheme inferred from the raw label, but prints only the base
    model name (e.g. 'TECM') in the Model column.
    """

    notes = (
        r"Notes: The sample is split into High-VIX and Low-VIX months using the regime definition described in the text. "
        r"Statistics are computed from monthly out-of-sample (January 2005 - September 2025) returns within each regime."
    )

    def f(x):
        return "" if pd.isnull(x) else f"{x:.4f}"

    # --- display name: strip trailing "(...)" only for printing ---
    def base_model_name(model_name: str) -> str:
        return re.sub(r"\s*\(.*\)\s*$", "", str(model_name)).strip()

    # --- infer scheme from RAW label (parentheses content) ---
    def infer_scheme_from_label(model_name: str):
        s = str(model_name).lower()

        # extract "(...)" content if present
        m = re.search(r"\((.*?)\)", s)
        tag_str = m.group(1) if m else ""

        # normalize: commas/semicolons -> spaces, collapse whitespace
        tags = re.sub(r"[,\;]+", " ", tag_str)
        tags = re.sub(r"\s+", " ", tags).strip()

        weights = "sign"
        exposure = None

        if "threshold" in tags:
            weights = "thresholded"
        elif "raw" in tags:
            weights = "raw"
        elif "rank" in tags:
            weights = "rank"
        elif "sign" in tags:
            weights = "sign"

        if "l2" in tags:
            exposure = "l2"
        elif "gross" in tags:
            exposure = "gross"

        return (weights, exposure)

    # --- scheme -> LaTeX header line ---
    panel_formula_map = {
        ("sign", None): r"$w_{i,t}=\mathrm{sign}(s_{i,t})$",
        ("thresholded", None): r"$w_{i,t}=w_{i,t}^{T}$",
        ("thresholded", "l2"): r"$\tilde{w}_{i,t}=w^T_{i,t}/\left(\sum_j (w^T_{j,t})^2\right)^{1/2}$",

        # optional extras if you use them later:
        ("raw", None): r"$w_{i,t}=s_{i,t}$",
        ("raw", "gross"): r"$\tilde{w}_{i,t}=s_{i,t}/\sum_j |s_{j,t}|$",
        ("rank", "gross"): r"$\tilde{w}_{i,t}=w^{R}_{i,t}/\sum_j |w^{R}_{j,t}|$",
        ("sign", "l2"): r"$\tilde{w}_{i,t}=w^S_{i,t}/\left(\sum_j (w^S_{j,t})^2\right)^{1/2}$",
        ("raw", "l2"): r"$\tilde{w}_{i,t}=s_{i,t}/\left(\sum_j (s_{j,t})^2\right)^{1/2}$",
        ("thresholded", "gross"): r"$\tilde{w}_{i,t}=w^{T}_{i,t}/\sum_j |w^{T}_{j,t}|$",
    }

    # --- group in order of appearance ---
    grouped = OrderedDict()
    for model in df.index:
        scheme = infer_scheme_from_label(model)
        grouped.setdefault(scheme, []).append(model)

    # --- build LaTeX ---
    lines = []
    lines.append(r"\begin{table}[htbp]")
    lines.append(r"  \centering")
    lines.append(r"  \small")
    lines.append(fr"  \caption{{{caption}}}")
    lines.append(fr"  \label{{{label}}}")
    lines.append(r"  \begin{tabular}{lccc|ccc}")
    lines.append(r"    \toprule")

    lines.append(
        r"    & \multicolumn{3}{c|}{\textbf{High VIX}}"
        r" & \multicolumn{3}{c}{\textbf{Low VIX}} \\"
    )
    lines.append(r"    \cmidrule(lr){2-4} \cmidrule(lr){5-7}")
    lines.append(r"    \textbf{Model} & Mean & Std & Sharpe & Mean & Std & Sharpe \\")
    lines.append(r"    \midrule")

    for scheme_key, model_list in grouped.items():
        header = panel_formula_map.get(
            scheme_key,
            rf"\textit{{Scheme: {scheme_key[0]}{'' if scheme_key[1] is None else ', ' + scheme_key[1]}}}"
        )
        lines.append(f"    \\multicolumn{{7}}{{l}}{{{header}}} \\\\")

        for model in model_list:
            row = df.loc[model]
            pretty = base_model_name(model)
            lines.append(
                f"    {pretty} & "
                f"{f(row['High VIX Mean'])} & {f(row['High VIX Std'])} & {f(row['High VIX Sharpe'])} & "
                f"{f(row['Low VIX Mean'])} & {f(row['Low VIX Std'])} & {f(row['Low VIX Sharpe'])} \\\\"
            )

        lines.append(r"    \midrule")

    # replace last midrule with bottomrule
    if lines[-1].strip() in (r"\midrule", r"    \midrule"):
        lines[-1] = r"    \bottomrule"
    else:
        lines.append(r"    \bottomrule")

    lines.append(r"  \end{tabular}")
    lines.append(r"  \vspace{0.5em}")
    lines.append(r"  \begin{minipage}{\linewidth}")
    lines.append(r"    \footnotesize")
    lines.append(f"    {notes}")
    lines.append(r"  \end{minipage}")
    lines.append(r"\end{table}")

    latex_str = "\n".join(lines)
    with open(out_path, "w") as f_out:
        f_out.write(latex_str)


############ FULLL REGRESSION TABLE (APPENDIX)###########
def full_regression(
    results_dict,
    out_path="Tables/full_sample_regression.tex",
    caption="Full-sample panel regressions of $\\Delta e_{i,t}$",
    label="tab:panel-models-2-7",
):

    notes = (
        r"Notes: This table reports coefficient estimates from full-sample panel regressions of $\Delta e_{i,t}$. "
        r"Standard errors (in parentheses) are two-way clustered by currency and time. "
        r"$^{**}$ and $^{*}$ denote significance at the 5\% and 10\% levels, respectively. "
        r"$R^2_{\text{within}}$ is the within-$R^2$."
    )

    var_label_map = {
        "momentum":           r"$\beta_{\Delta e_{i,t-f,t}}$",
        "q_diff":             r"$\beta_q$",
        "ir_diff":            r"$\beta_{\Delta i}$",
        "pi_diff":            r"$\beta_\pi$",
        "d_e_lag":            r"$\beta_{\Delta e}$",

        # thresholds/regimes
        "q_diff_hh":          r"$\beta_q^{HH}$",
        "q_diff_hl":          r"$\beta_q^{HL}$",
        "q_diff_lh":          r"$\beta_q^{LH}$",
        "q_diff_ll":          r"$\beta_q^{LL}$",
        "ir_diff_hh":         r"$\beta_{\Delta i}^{HH}$",
        "ir_diff_hl":         r"$\beta_{\Delta i}^{HL}$",
        "ir_diff_lh":         r"$\beta_{\Delta i}^{LH}$",
        "ir_diff_ll":         r"$\beta_{\Delta i}^{LL}$",
        "d_e_lag_hh":       r"$\beta_{\Delta e}^{HH}$",
        "d_e_lag_hl":       r"$\beta_{\Delta e}^{HL}$",
        "d_e_lag_lh":       r"$\beta_{\Delta e}^{LH}$",
        "d_e_lag_ll":       r"$\beta_{\Delta e}^{LL}$",
        "pi_diff_hh":         r"$\beta_{\pi}^{HH}$",
        "pi_diff_hl":         r"$\beta_{\pi}^{HL}$",
        "pi_diff_lh":         r"$\beta_{\pi}^{LH}$",
        "pi_diff_ll":         r"$\beta_{\pi}^{LL}$",

        "high_vix_safe_haven_intercept": r"$\gamma_{SH}$",
        "high_vix_neutral_intercept":    r"$\gamma_N$",
        "high_vix_em_intercept":         r"$\gamma_{EM}$",

        "high_vix_safe_haven": r"$\delta_{SH}$",
        "high_vix_neutral":    r"$\delta_N$",
        "high_vix_em":         r"$\delta_{EM}$",
    }

    def vlabel(v):
        return var_label_map.get(v, v.replace("_", r"\_"))

    # --------------------------------------------------
    # Collect all regressor names
    # --------------------------------------------------
    all_vars = []
    for res in results_dict.values():
        if res is None:
            continue
        all_vars.extend(list(res.params.index))
    all_vars = list(dict.fromkeys(all_vars))  # preserve order, unique

    model_names = list(results_dict.keys())

    # --------------------------------------------------
    # Start building LaTeX
    # --------------------------------------------------
    lines = []
    lines.append(r"\begin{table}[htbp]")
    lines.append(r"  \centering")
    lines.append(r"  \scriptsize")
    lines.append(fr"  \caption{{{caption}}}")
    lines.append(fr"  \label{{{label}}}")
    lines.append(r"  \begin{tabular}{l" + "c" * len(model_names) + "}")
    lines.append(r"    \toprule")

    # header row
    header = "    " + " & ".join([""] + model_names) + r" \\"
    lines.append(header)
    lines.append(r"    \midrule")

    # --------------------------------------------------
    # Helper for stars
    # --------------------------------------------------
    def star(p):
        if p < 0.05:
            return r"^{**}"
        elif p < 0.10:
            return r"^{*}"
        else:
            return ""

    # --------------------------------------------------
    # Body: coefficients + std errors
    # --------------------------------------------------
    for v in all_vars:
        # coefficients
        coeff_row = [vlabel(v)]
        for m in model_names:
            res = results_dict[m]
            if (res is None) or (v not in res.params.index):
                coeff_row.append("")
            else:
                coef = res.params[v]
                pval = res.pvalues[v]
                coeff_row.append(f"{coef:.4f}{star(pval)}")
        lines.append("    " + " & ".join(coeff_row) + r" \\")

        # standard errors (clustered)
        se_row = [""]
        for m in model_names:
            res = results_dict[m]
            if (res is None) or (v not in res.std_errors.index):
                se_row.append("")
            else:
                se = res.std_errors[v]
                se_row.append(f"({se:.4f})")
        lines.append("    " + " & ".join(se_row) + r" \\")
        lines.append("")

    # --------------------------------------------------
    # Bottom: Obs. and R2
    # --------------------------------------------------
    lines.append(r"    \midrule")

    n_row = [r"$Obs.$"]
    for m in model_names:
        res = results_dict[m]
        n_row.append("" if res is None else f"{int(res.nobs)}")
    lines.append("    " + " & ".join(n_row) + r" \\")

    r2_row = [r"$R^2_{\text{within}}$"]
    for m in model_names:
        res = results_dict[m]
        if res is None:
            r2_row.append("")
        else:
            try:
                r2_row.append(f"{res.rsquared_within:.3f}")
            except:
                r2_row.append("")
    lines.append("    " + " & ".join(r2_row) + r" \\")

    # end
    lines.append(r"    \bottomrule")
    lines.append(r"  \end{tabular}")
    # ---- Table notes ----
    lines.append(r"  \vspace{0.5em}")
    lines.append(r"  \begin{minipage}{\linewidth}")
    lines.append(r"    \footnotesize")
    lines.append(f"    {notes}")
    lines.append(r"  \end{minipage}")

    lines.append(r"\end{table}")

    latex_str = "\n".join(lines)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        f.write(latex_str)

    return latex_str

############ TABLE ROBUSTNESS (Appendix) ########### 
def table_robustness(robustness_tables,
                     out_path="Tables/table_robustness.tex"):
    """
    Create a LaTeX table summarizing robustness of model performance
    across different initial in-sample window sizes (OOS start dates).

    robustness_tables: dict[int, pd.DataFrame]
        Keys = initial window lengths (e.g., 84, 108, ...)
        Values = summary tables with columns:
            ['Hit-rate','Mean','Std','Skew','Kurtosis','Sharpe']

    Output is a single multi-panel LaTeX table.
    """

    caption = "Robustness of carry trade performance across out-of-sample start periods"
    label = "tab:robustness-oos-periods"
    notes = (
    r"Notes: Each panel corresponds to a different out-of-sample start date, determined by the length of the initial in-sample window. Mean, standard deviation, skewness, and kurtosis are computed from monthly returns. The hit-rate is the fraction of months with positive returns. The Sharpe ratio is annualized."

)

    # --- Formatting helper ---
    def f(x):
        return "" if pd.isnull(x) else f"{x:.4f}"

    lines = []
    lines.append(r"\begin{table}[htbp]")
    lines.append(r"  \centering")
    lines.append(r"  \small")
    lines.append(fr"  \caption{{{caption}}}")
    lines.append(fr"  \label{{{label}}}")

    # Columns: Model + (Mean, Std, Skew, Kurtosis) + Sharpe
    lines.append(r"  \begin{tabular}{lccccc|c}")
    lines.append(r"    \toprule")

    # Grouped header
    lines.append(
        r"    & \multicolumn{5}{c|}{\textbf{Carry returns}}"
        r" & \textbf{Performance} \\"
    )
    lines.append(r"    \cmidrule(lr){2-6} \cmidrule(lr){7-7}")

    lines.append(
        r"    \textbf{Model} & Mean & Std & Skew & Kurtosis & Hit-rate & Sharpe \\"
    )
    lines.append(r"    \midrule")

    # --------------------------
    # Panels for each OOS length
    # --------------------------
    for idx, (init_win, df) in enumerate(robustness_tables.items()):
        # Panel title
        start_year = 2000 + init_win // 12
        lines.append(
            fr"    \multicolumn{{7}}{{l}}{{\textbf{{Panel {chr(65+idx)}: January {start_year}}}}} \\"
        )  

        # Rows
        for model_name, row in df.iterrows():
            line = (
                f"    {model_name} & "
                f"{f(row['Mean'])} & "
                f"{f(row['Std'])} & "
                f"{f(row['Skew'])} & "
                f"{f(row['Kurtosis'])} & "
                f"{f(row['Hit-rate'])} & "
                f"{f(row['Sharpe'])} \\\\"
            )
            lines.append(line)

        lines.append(r"    \midrule")

    # Replace last midrule with bottomrule
    if lines[-1].strip() in (r"\midrule", r"    \midrule"):
        lines[-1] = r"    \bottomrule"
    else:
        lines.append(r"    \bottomrule")

    lines.append(r"  \end{tabular}")
        # ---- Table notes ----
    lines.append(r"  \vspace{0.5em}")
    lines.append(r"  \begin{minipage}{\linewidth}")
    lines.append(r"    \footnotesize")
    lines.append(f"    {notes}")
    lines.append(r"  \end{minipage}")
    lines.append(r"  \vspace{1em}")
    lines.append(r"  \small")
    lines.append(r"\end{table}")

    latex_str = "\n".join(lines)

    # Write output file
    import os
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        f.write(latex_str)




########### PLOTS ###########

def _auto_colors(n):
    """
    Generate n distinct hex colors using a cascade of qualitative colormaps,
    then fall back to HSV if needed.
    """
    cmaps = [plt.cm.tab20, plt.cm.tab20b, plt.cm.tab20c,
             plt.cm.Set3, plt.cm.Dark2, plt.cm.Paired]
    colors = []

    for cmap in cmaps:
        # sample all discrete colors in the colormap
        N = getattr(cmap, 'N', 20)
        for i in range(N):
            colors.append(mpl.colors.to_hex(cmap(i / max(N - 1, 1))))
            if len(colors) >= n:
                return colors[:n]

    # Fallback: evenly spaced on HSV
    colors.extend(mpl.colors.to_hex(plt.cm.hsv(i / n)) for i in range(n - len(colors)))
    return colors[:n]

############ LINE PLOT ###########
def line_plot(
    series_dict,
    out_path="Figures/line_plot.png",
    show=True,
    title=None,
    xlabel="Date",
    ylabel=None,
    colors=None,           # optional dict {series_name: color} or list of colors
    linewidth=2,
    figsize=(12, 6),
    legend_title=None,
    grid=False
):
    """
    Plot multiple time series with automatic, extendable color assignment.

    Parameters
    ----------
    series_dict : dict[str, pd.Series]
        Keys are series names (labels). Values are pandas Series with a DatetimeIndex.
    out_path : str
        File path to save the figure.
    show : bool
        If True, display inline; otherwise save-only.
    title, xlabel, ylabel : str | None
        Plot labels.
    colors : dict | list | None
        - dict: {label: "#RRGGBB"} to pin specific colors;
        - list: custom list used in label order;
        - None: auto-generate a palette big enough for all series.
    linewidth : float
        Line width.
    figsize : tuple
        Figure size in inches.
    legend_title : str | None
        Title for the legend.
    grid : bool
        Draw a grid if True.

    Returns
    -------
    dict[str, str]
        Mapping {label: assigned_hex_color}.
    """
    if not series_dict:
        raise ValueError("series_dict is empty.")

    # Preserve insertion order of labels
    labels = list(series_dict.keys())

    # Build/validate color map
    if isinstance(colors, dict):
        color_map = {lbl: colors.get(lbl) for lbl in labels}
        missing = [k for k, v in color_map.items() if not v]
        if missing:
            extra = _auto_colors(len(missing))
            for lbl, col in zip(missing, extra):
                color_map[lbl] = col
    else:
        # list or None → generate enough colors and assign sequentially
        if isinstance(colors, list) and len(colors) >= len(labels):
            palette = colors[:len(labels)]
        else:
            palette = _auto_colors(len(labels))
        color_map = dict(zip(labels, palette))

    # Align all series to a common index (intersection), sorted
    common_index = None
    for s in series_dict.values():
        if common_index is None:
            common_index = s.dropna().index
        else:
            common_index = common_index.intersection(s.dropna().index)
    common_index = common_index.sort_values()

    # Plot
    plt.figure(figsize=figsize)
    for lbl in labels:
        s = series_dict[lbl].reindex(common_index)
        plt.plot(common_index, s.values, label=lbl, color=color_map[lbl], linewidth=linewidth)

    if title:
        plt.title(title)
    if xlabel:
        plt.xlabel(xlabel, fontsize=12)
    if ylabel:
        plt.ylabel(ylabel, fontsize=12)

    plt.xticks(fontsize=11)
    plt.yticks(fontsize=11)
    if grid:
        plt.grid(True, alpha=0.3)

    plt.legend(title=legend_title, fontsize=11, title_fontsize=11, loc="best", frameon=False)
    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches="tight")

    if show:
        plt.show()
    else:
        plt.close()

############ SCATTER PLOTS ###########
def scatterplot_ir_diff(returns, ir_diff,save_path="Figures/ir_diff_scatterplot.png"):
    df = pd.DataFrame({
        "ir_diff": ir_diff.shift(1).stack(),
        "return": returns.stack(),
    }).reset_index()
    df.columns = ["date", "currency", "ir_diff", "return"]
    df = df.dropna()


    def run_regression(df):
        X = sm.add_constant(df["ir_diff"])
        y = df["return"]
        model = sm.OLS(y, X).fit()
        return model
    reg = run_regression(df)
    plt.figure(figsize=(10, 7))
    plt.scatter(df["ir_diff"], df["return"], marker="o", alpha=0.2)
    # x-range for regression lines
    x_min = df["ir_diff"].min()-0.01
    x_max = 0.1
    x_range = np.linspace(x_min, x_max, 200)

    # Regression lines
    plt.plot(
        x_range,
        reg.params["const"] + reg.params["ir_diff"] * x_range,
        linestyle='--',
        linewidth=2
    )
    plt.xlim(x_min-0.01, x_max)
    plt.ylim(-0.2, 0.2)
    plt.xlabel("Interest Rate Differential", fontsize=14)
    plt.ylabel("Carry Return", fontsize=14)
    plt.xticks(fontsize=12)
    plt.yticks(fontsize=12)
    plt.grid(False)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.show()

def scatterplot_rer_diff(returns, rer_diff,save_path="Figures/rer_scatterplot.png"):
    df = pd.DataFrame({
        "rer_diff": rer_diff.shift(1).stack(),
        "return": returns.stack(),
    }).reset_index()
    df.columns = ["date", "currency", "rer_diff", "return"]
    df.dropna(inplace=True)

    def run_regression(df):
        X = sm.add_constant(df["rer_diff"])
        y = df["return"]
        model = sm.OLS(y, X).fit()
        return model
    reg = run_regression(df)
    plt.figure(figsize=(10, 7))
    plt.scatter(df["rer_diff"], df["return"], marker="o", alpha=0.2)
    # x-range for regression lines
    x_min = df["rer_diff"].min()-0.01
    x_max = df["rer_diff"].max()
    x_range = np.linspace(x_min, x_max, 200)

    # Regression lines
    plt.plot(
        x_range,
        reg.params["const"] + reg.params["rer_diff"] * x_range,
        linestyle='--',
        linewidth=2
    )
    plt.xlim(x_min-0.01, x_max)
    plt.ylim(-0.2, 0.2)
    plt.xlabel("Real exchange Rate Differential", fontsize=14)
    plt.ylabel("Carry Return", fontsize=14)
    plt.xticks(fontsize=12)
    plt.yticks(fontsize=12)
    plt.grid(False)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.show()


############# Q–Q PLOTS ###########
def qq_grid_vs_baseline(
    baseline: pd.Series,
    model_series: list[pd.Series],
    model_labels: list[str],
    baseline_label: str = "Model 1 (baseline)",
    figsize: tuple = (12, 8),
    out_path: str | None = None,
):
    """
    Make a 2x3 grid of empirical Q–Q plots: each model vs baseline.

    Parameters
    ----------
    baseline : pd.Series
        Baseline portfolio returns (e.g. naive carry).
    model_series : list of pd.Series
        List of portfolio return series for models to compare.
    model_labels : list of str
        Labels corresponding to each model in `model_series`.
    baseline_label : str, optional
        Label for the baseline (x-axis).
    figsize : tuple, optional
        Figure size.
    out_path : str or None
        If provided, save figure to this path (e.g. 'Figures/qq_grid.png').
    """

    assert len(model_series) == len(model_labels), "model_series and model_labels must match in length"
    n_models = len(model_series)
    if n_models > 6:
        raise ValueError("This function is designed for up to 6 models (2x3 grid).")

    # Prepare quantiles for each model and track global min/max for common axes
    qq_data = []
    global_min = np.inf
    global_max = -np.inf

    baseline = baseline.dropna().sort_index()

    for s, label in zip(model_series, model_labels):
        s = s.dropna().sort_index()

        # Align on common dates
        b_aligned, m_aligned = baseline.align(s, join="inner")
        b_aligned = b_aligned.dropna()
        m_aligned = m_aligned.dropna()

        if len(b_aligned) < 5 or len(m_aligned) < 5:
            # Not enough data to make a sensible Q–Q plot
            qq_data.append((label, None, None))
            continue

        q_base = np.sort(b_aligned.values)
        q_model = np.sort(m_aligned.values)

        n = min(len(q_base), len(q_model))
        q_base = q_base[:n]
        q_model = q_model[:n]

        qq_data.append((label, q_base, q_model))

        global_min = min(global_min, q_base.min(), q_model.min())
        global_max = max(global_max, q_base.max(), q_model.max())

    # Build 2x3 grid
    fig, axes = plt.subplots(2, 3, figsize=figsize)
    axes = axes.flatten()

    for idx, (label, q_base, q_model) in enumerate(qq_data):
        ax = axes[idx]

        if q_base is None:
            ax.set_visible(False)
            continue

        ax.plot(q_base, q_model, "o", markersize=3, alpha=0.6)
        ax.plot([global_min, global_max], [global_min, global_max], "r", linewidth=1.5)

        ax.set_title(label)

        ax.grid(alpha=0.3)

    # Hide any unused subplots if < 6 models
    for j in range(n_models, 6):
        axes[j].set_visible(False)

    plt.tight_layout()

    if out_path is not None:
        plt.savefig(out_path, dpi=300, bbox_inches="tight")

    plt.show()
    return fig

######### NOT USED ##########

def plot_class_weights_stacked(signals: pd.DataFrame,
                               agg: str = "sum",
                               categories = ("safe_haven", "neutral", "em"),
                               figsize=(12,6)):
    """
    Plot stacked area chart of portfolio weights for currency classes over time
    using W = sign(signals).

    Parameters
    ----------
    signals : DataFrame
        Signal matrix indexed by dates, columns = currencies.
    agg : {"sum", "mean"}, default "sum"
        Aggregation method within currency class.
    categories : iterable of str
        Currency class labels to include.
    figsize : tuple
        Size of the plot.
    """

    # 1) Convert signals to weights
    W = np.sign(signals)

    # 2) Compute class-level weights
    class_weights = {}

    for cat in categories:
        ccy_list = get_currencies_by_category(cat)
        ccy_list = [c for c in ccy_list if c in W.columns]  # keep only valid columns

        if len(ccy_list) == 0:
            continue

        if agg == "sum":
            class_w = W[ccy_list].sum(axis=1)
        elif agg == "mean":
            class_w = W[ccy_list].mean(axis=1)
        else:
            raise ValueError("agg must be 'sum' or 'mean'")

        class_weights[cat] = class_w

    if not class_weights:
        raise ValueError("No valid currency classes found in signals.")

    # Convert to dataframe for plotting
    class_w_df = pd.DataFrame(class_weights)

    # 3) Plot stacked area chart
    fig, ax = plt.subplots(figsize=figsize)

    ax.stackplot(
        class_w_df.index,
        class_w_df.T.values,
        labels=class_w_df.columns
    )

    ax.set_title("Stacked Portfolio Weights by Currency Class (W = sign(signals))")
    ax.set_xlabel("Date")
    ax.set_ylabel("Aggregate Weight" + (" (sum)" if agg == "sum" else " (mean)"))
    ax.legend(loc="upper left")
    ax.axhline(0, color="black", linewidth=0.8)

    plt.tight_layout()
    plt.show()

    return class_w_df