#!/usr/bin/env python3
"""
Megatron-LM Systemic Scaling & Synchronization Visualizer

This script processes the execution histories of distributed language models,
translating raw performance metrics into a consistent namespace. It explores the
boundaries of forward time execution, the pseudo-entanglement of tensor and
pipeline parallelism, and the aggregate thermodynamic efficiency of the cluster.

Place this script in the same folder as:
    megatron_lm_page_8_table_1_weak_scaling_throughput.csv
    megatron_lm_page_9_table_2_ptd_vs_zero3.csv

Then run:
    python3 graph_megatron_lm_tables_megatron.py

Output artifacts are continuously integrated into:
    megatron_lm_plots/
"""

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker


# Establish a consistent aesthetic order for all visualizations.
try:
    plt.style.use("seaborn-v0_8-whitegrid")
except OSError:
    plt.style.use("ggplot")


plt.rcParams.update({
    "font.family": "sans-serif",
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
    "axes.titlepad": 15,
    "lines.linewidth": 2.5,
    "legend.frameon": True,
    "legend.fancybox": True,
    "legend.framealpha": 0.9,
})


SCRIPT_DIR = Path(__file__).resolve().parent

WEAK_SCALING_FILE = (
    SCRIPT_DIR
    / "megatron_lm_page_8_table_1_weak_scaling_throughput.csv"
)

PTD_VS_ZERO3_FILE = (
    SCRIPT_DIR
    / "megatron_lm_page_9_table_2_ptd_vs_zero3.csv"
)

OUTPUT_DIR = SCRIPT_DIR / "megatron_lm_plots"


def clean_numeric_column(series: pd.Series) -> pd.Series:
    """
    Reconciles abstract data types into deterministic numeric values.

    We strip away syntactic markers such as %, *, and comma separators so that
    plotting routines operate on the underlying scalar values rather than on
    string representations of measurement claims.
    """
    return pd.to_numeric(
        series.astype(str)
        .str.replace("%", "", regex=False)
        .str.replace("*", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip(),
        errors="coerce",
    )


def print_numeric_summary(data: pd.DataFrame) -> None:
    """
    Prints a pandas-version-compatible numeric summary.

    Older pandas versions do not support:

        DataFrame.describe(numeric_only=True)

    Therefore we explicitly select numeric columns first and then call describe().
    This is semantically equivalent for the purpose of this script.
    """
    numeric_data = data.select_dtypes(include="number")

    if numeric_data.empty:
        print("No numeric columns available for summary.")
        return

    print(numeric_data.describe())


def load_table(
    path: Path,
    numeric_columns: list[str],
    title: str,
) -> pd.DataFrame:
    """
    Loads a CSV table into a consistent namespace.

    The shape, column ontology, first rows, numeric summaries, and missing-value
    counts are printed so that the visualizations are grounded in a verified
    local state before graph construction begins.
    """
    if not path.exists():
        raise FileNotFoundError(f"Missing required execution history: {path}")

    data = pd.read_csv(path)

    for column in numeric_columns:
        if column not in data.columns:
            raise KeyError(
                f"Expected numeric column not found in {path.name}: {column}"
            )

        data[column] = clean_numeric_column(data[column])

    print("\n" + "=" * 80)
    print(title.upper())
    print("=" * 80)
    print("Dimensionality (Shape):", data.shape)
    print("Abstract Data Types (Columns):", data.columns.tolist())

    print("\nInitial Temporal State (First rows):")
    print(data.head())

    print("\nThermodynamic & Systemic Summaries:")
    print_numeric_summary(data)

    print("\nEntropy / Missing values:")
    print(data.isnull().sum())

    return data


def save_plot(filename: str) -> None:
    """
    Commits the visual representation of the current partial order to disk.
    """
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / filename

    plt.tight_layout()
    plt.savefig(
        output_path,
        dpi=200,
        bbox_inches="tight",
        facecolor="white",
    )
    plt.close()

    print(f"Artifact materialized: {output_path}")


def plot_weak_scaling_aggregate_throughput(data: pd.DataFrame) -> None:
    """
    Visualizes aggregate petaFLOP/s as the GPU population increases.

    This graph shows how a distributed training system converts additional
    concurrent actors into aggregate arithmetic throughput.
    """
    fig, ax = plt.subplots(figsize=(11, 7))

    ax.plot(
        data["Number of GPUs"],
        data["Achieved aggregate petaFLOP/s"],
        marker="o",
        markersize=8,
        color="#2c3e50",
        mfc="#e74c3c",
        mec="white",
        mew=1.5,
    )

    for _, row in data.iterrows():
        ax.annotate(
            f'{row["Number of parameters (billion)"]:g}B',
            xy=(
                row["Number of GPUs"],
                row["Achieved aggregate petaFLOP/s"],
            ),
            xytext=(8, 8),
            textcoords="offset points",
            fontsize=10,
            fontweight="bold",
            color="#34495e",
        )

    ax.set_title("Systemic Scaling: Aggregate Throughput vs Node Count")
    ax.set_xlabel("Concurrent Actors (GPUs)")
    ax.set_ylabel("Achieved Aggregate petaFLOP/s")
    ax.grid(True, alpha=0.4, linestyle="--")

    save_plot("weak_scaling_aggregate_petaflops_vs_gpus.png")


def plot_weak_scaling_per_gpu_efficiency(data: pd.DataFrame) -> None:
    """
    Contrasts per-GPU throughput with percentage of theoretical peak FLOP/s.
    """
    fig, ax_left = plt.subplots(figsize=(11, 7))

    color_left = "#2980b9"

    ax_left.plot(
        data["Number of parameters (billion)"],
        data["Achieved teraFLOP/s per GPU"],
        marker="o",
        markersize=8,
        color=color_left,
        label="Achieved teraFLOP/s per GPU",
    )

    ax_left.set_xlabel("System Complexity: Number of Parameters (billions)")
    ax_left.set_ylabel(
        "Achieved teraFLOP/s per GPU",
        color=color_left,
        fontweight="bold",
    )
    ax_left.tick_params(axis="y", labelcolor=color_left)
    ax_left.grid(True, alpha=0.4, linestyle="--")

    ax_right = ax_left.twinx()
    color_right = "#c0392b"

    ax_right.plot(
        data["Number of parameters (billion)"],
        data["Percentage of theoretical peak FLOP/s"],
        marker="s",
        markersize=8,
        linestyle="--",
        color=color_right,
        label="Percentage of theoretical peak FLOP/s",
    )

    ax_right.set_ylabel(
        "Percentage of Theoretical Peak FLOP/s",
        color=color_right,
        fontweight="bold",
    )
    ax_right.tick_params(axis="y", labelcolor=color_right)

    left_lines, left_labels = ax_left.get_legend_handles_labels()
    right_lines, right_labels = ax_right.get_legend_handles_labels()

    ax_left.legend(
        left_lines + right_lines,
        left_labels + right_labels,
        loc="upper right",
    )

    plt.title("Systemic Scaling: Per-Actor Throughput & Thermodynamic Efficiency")
    save_plot("weak_scaling_per_gpu_throughput_and_efficiency.png")


def plot_weak_scaling_parallelism(data: pd.DataFrame) -> None:
    """
    Charts tensor and pipeline parallelism configurations as model size increases.
    """
    fig, ax = plt.subplots(figsize=(11, 7))

    ax.plot(
        data["Number of parameters (billion)"],
        data["Tensor model-parallel size"],
        marker="o",
        markersize=8,
        color="#8e44ad",
        label="Tensor model-parallel size",
    )

    ax.plot(
        data["Number of parameters (billion)"],
        data["Pipeline model-parallel size"],
        marker="s",
        markersize=8,
        color="#27ae60",
        label="Pipeline model-parallel size",
    )

    ax.set_title("Synthetic Entanglement: Parallelism Configurations vs Model Complexity")
    ax.set_xlabel("System Complexity: Number of Parameters (billions)")
    ax.set_ylabel("Parallelism Vector Size")
    ax.grid(True, alpha=0.4, linestyle="--")
    ax.legend(loc="upper left")

    save_plot("weak_scaling_parallelism_configuration.png")


def plot_weak_scaling_architecture(data: pd.DataFrame) -> None:
    """
    Visualizes hidden size, attention heads, and layer count as architectural
    dimensions of the model scale.
    """
    fig, ax_left = plt.subplots(figsize=(11, 7))

    color_left = "#16a085"

    ax_left.plot(
        data["Number of parameters (billion)"],
        data["Hidden size"],
        marker="o",
        markersize=8,
        color=color_left,
        label="Hidden size",
    )

    ax_left.set_xlabel("System Complexity: Number of Parameters (billions)")
    ax_left.set_ylabel(
        "Hidden Size Dimensionality",
        color=color_left,
        fontweight="bold",
    )
    ax_left.tick_params(axis="y", labelcolor=color_left)
    ax_left.grid(True, alpha=0.4, linestyle="--")

    ax_right = ax_left.twinx()

    ax_right.plot(
        data["Number of parameters (billion)"],
        data["Attention heads"],
        marker="s",
        markersize=8,
        linestyle="--",
        color="#d35400",
        label="Attention heads",
    )

    ax_right.plot(
        data["Number of parameters (billion)"],
        data["Number of layers"],
        marker="^",
        markersize=8,
        linestyle=":",
        color="#2980b9",
        label="Number of layers",
    )

    ax_right.set_ylabel(
        "Categorical Multipliers (Heads / Layers)",
        fontweight="bold",
    )

    left_lines, left_labels = ax_left.get_legend_handles_labels()
    right_lines, right_labels = ax_right.get_legend_handles_labels()

    ax_left.legend(
        left_lines + right_lines,
        left_labels + right_labels,
        loc="upper left",
    )

    plt.title("Hierarchical Emergence: Architecture Growth Topology")
    save_plot("weak_scaling_architecture_growth.png")


def make_configuration_label(row: pd.Series) -> str:
    """
    Constructs a semantic label for batch-based processing configurations.
    """
    parameters = row["Number of parameters (billion)"]
    gpu_count = int(row["Number of GPUs"])
    microbatch_size = int(row["Microbatch size"])

    return f"{parameters:g}B | {gpu_count} GPUs | μB={microbatch_size}"


def order_ptd_zero3_data(data: pd.DataFrame) -> pd.DataFrame:
    """
    Sorts ZeRO-3 and PTD rows into a stable visual order.
    """
    scheme_order = {
        "ZeRO-3 without Model Parallelism": 0,
        "PTD Parallelism": 1,
    }

    ordered = data.copy()
    ordered["Scheme Order"] = ordered["Scheme"].map(scheme_order).fillna(99)

    ordered = ordered.sort_values(
        by=[
            "Scheme Order",
            "Number of parameters (billion)",
            "Number of GPUs",
            "Microbatch size",
        ]
    )

    ordered["Configuration"] = ordered.apply(
        make_configuration_label,
        axis=1,
    )

    return ordered


def plot_training_time_comparison(data: pd.DataFrame) -> None:
    """
    Compares training time required for 300B tokens across configurations.
    """
    ordered = order_ptd_zero3_data(data)
    x_positions = range(len(ordered))

    fig, ax = plt.subplots(figsize=(14, 8))

    bars = ax.bar(
        x_positions,
        ordered["Training time for 300B tokens (days)"],
        color="#3498db",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85,
    )

    for bar, scheme in zip(bars, ordered["Scheme"]):
        if scheme == "PTD Parallelism":
            bar.set_hatch("///")
            bar.set_color("#e67e22")
            bar.set_edgecolor("black")

    ax.set_title("Consensus Protocols: Training Time Required for 300B Tokens")
    ax.set_xlabel("Batch-Based Orchestration Configuration")
    ax.set_ylabel("Forward Time Execution (days)")

    ax.set_xticks(list(x_positions))
    ax.set_xticklabels(
        ordered["Configuration"],
        rotation=45,
        ha="right",
        fontsize=9,
    )
    ax.grid(True, axis="y", alpha=0.4, linestyle="--")

    zero3_legend = plt.Rectangle(
        (0, 0),
        1,
        1,
        facecolor="#3498db",
        edgecolor="black",
        label="ZeRO-3 without Model Parallelism",
    )

    ptd_legend = plt.Rectangle(
        (0, 0),
        1,
        1,
        facecolor="#e67e22",
        edgecolor="black",
        hatch="///",
        label="PTD Parallelism",
    )

    ax.legend(handles=[zero3_legend, ptd_legend], loc="upper left")

    save_plot("ptd_vs_zero3_training_time_days.png")


def plot_throughput_comparison(data: pd.DataFrame) -> None:
    """
    Contrasts achieved teraFLOP/s per GPU across ZeRO-3 and PTD configurations.
    """
    ordered = order_ptd_zero3_data(data)
    x_positions = range(len(ordered))

    fig, ax = plt.subplots(figsize=(14, 8))

    bars = ax.bar(
        x_positions,
        ordered["Achieved teraFLOP/s per GPU"],
        color="#9b59b6",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85,
    )

    for bar, scheme in zip(bars, ordered["Scheme"]):
        if scheme == "PTD Parallelism":
            bar.set_hatch("\\\\\\")
            bar.set_color("#1abc9c")
            bar.set_edgecolor("black")

    ax.set_title("Data Movement Limits: Achieved Throughput per GPU")
    ax.set_xlabel("Batch-Based Orchestration Configuration")
    ax.set_ylabel("Achieved teraFLOP/s per GPU")

    ax.set_xticks(list(x_positions))
    ax.set_xticklabels(
        ordered["Configuration"],
        rotation=45,
        ha="right",
        fontsize=9,
    )
    ax.grid(True, axis="y", alpha=0.4, linestyle="--")

    zero3_legend = plt.Rectangle(
        (0, 0),
        1,
        1,
        facecolor="#9b59b6",
        edgecolor="black",
        label="ZeRO-3 without Model Parallelism",
    )

    ptd_legend = plt.Rectangle(
        (0, 0),
        1,
        1,
        facecolor="#1abc9c",
        edgecolor="black",
        hatch="\\\\\\",
        label="PTD Parallelism",
    )

    ax.legend(handles=[zero3_legend, ptd_legend], loc="upper left")

    save_plot("ptd_vs_zero3_throughput_per_gpu.png")


def plot_throughput_time_frontier(data: pd.DataFrame) -> None:
    """
    Plots the frontier between achieved throughput and training time.
    """
    fig, ax = plt.subplots(figsize=(11, 7))

    for _, row in data.iterrows():
        is_ptd = row["Scheme"] == "PTD Parallelism"
        marker = "s" if is_ptd else "o"
        color = "#e67e22" if is_ptd else "#3498db"

        ax.scatter(
            row["Achieved teraFLOP/s per GPU"],
            row["Training time for 300B tokens (days)"],
            marker=marker,
            s=120,
            color=color,
            edgecolors="black",
            linewidth=1.5,
            alpha=0.85,
            zorder=3,
        )

        ax.annotate(
            f'{row["Number of parameters (billion)"]:g}B / '
            f'{int(row["Number of GPUs"])} GPUs',
            xy=(
                row["Achieved teraFLOP/s per GPU"],
                row["Training time for 300B tokens (days)"],
            ),
            xytext=(8, 8),
            textcoords="offset points",
            fontsize=9,
            fontweight="medium",
            bbox=dict(
                boxstyle="round,pad=0.2",
                fc="white",
                ec="gray",
                alpha=0.8,
            ),
        )

    zero3_handle = plt.Line2D(
        [],
        [],
        marker="o",
        color="w",
        markerfacecolor="#3498db",
        markeredgecolor="black",
        markersize=10,
        label="ZeRO-3 without Model Parallelism",
    )

    ptd_handle = plt.Line2D(
        [],
        [],
        marker="s",
        color="w",
        markerfacecolor="#e67e22",
        markeredgecolor="black",
        markersize=10,
        label="PTD Parallelism",
    )

    ax.set_title("The Execution Frontier: Throughput vs Forward Time")
    ax.set_xlabel("Operational Velocity: Achieved teraFLOP/s per GPU")
    ax.set_ylabel("Temporal Cost: Training Time for 300B Tokens (days)")
    ax.grid(True, alpha=0.4, linestyle="--")
    ax.legend(handles=[zero3_handle, ptd_handle], loc="upper right")

    save_plot("ptd_vs_zero3_throughput_time_frontier.png")


def plot_model_size_training_time_lines(data: pd.DataFrame) -> None:
    """
    Plots training time against GPU count, grouped by scheme and model size.
    """
    fig, ax = plt.subplots(figsize=(11, 7))

    grouped = data.groupby(
        [
            "Scheme",
            "Number of parameters (billion)",
        ]
    )

    color_map = {
        "ZeRO-3 without Model Parallelism": "#2980b9",
        "PTD Parallelism": "#c0392b",
    }

    for (scheme, parameters), group in grouped:
        group = group.sort_values("Number of GPUs")
        line_style = "--" if scheme == "PTD Parallelism" else "-"

        ax.plot(
            group["Number of GPUs"],
            group["Training time for 300B tokens (days)"],
            marker="o",
            markersize=7,
            linestyle=line_style,
            color=color_map.get(scheme, "black"),
            linewidth=2.5,
            label=f"{scheme}, {parameters:g}B",
        )

    ax.set_title("Temporal Convergence: Forward Time Execution vs GPU Count")
    ax.set_xlabel("Concurrent Actors (GPUs)")
    ax.set_ylabel("Forward Time Execution for 300B Tokens (days)")

    ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    ax.grid(True, alpha=0.4, linestyle="--")
    ax.legend(loc="upper right", fontsize=9)

    save_plot("ptd_vs_zero3_training_time_vs_gpus.png")


def main() -> None:
    """
    Initializes the local data reads and coordinates deterministic output artifacts.
    """
    weak_scaling_numeric_columns = [
        "Number of parameters (billion)",
        "Attention heads",
        "Hidden size",
        "Number of layers",
        "Tensor model-parallel size",
        "Pipeline model-parallel size",
        "Number of GPUs",
        "Batch size",
        "Achieved teraFLOP/s per GPU",
        "Percentage of theoretical peak FLOP/s",
        "Achieved aggregate petaFLOP/s",
    ]

    ptd_vs_zero3_numeric_columns = [
        "Number of parameters (billion)",
        "Model-parallel size",
        "Batch size",
        "Number of GPUs",
        "Microbatch size",
        "Achieved teraFLOP/s per GPU",
        "Training time for 300B tokens (days)",
    ]

    weak_scaling_data = load_table(
        WEAK_SCALING_FILE,
        weak_scaling_numeric_columns,
        "Ontology Extract: Megatron-LM Page 8 Table 1 (Weak Scaling Throughput)",
    )

    ptd_vs_zero3_data = load_table(
        PTD_VS_ZERO3_FILE,
        ptd_vs_zero3_numeric_columns,
        "Ontology Extract: Megatron-LM Page 9 Table 2 (PTD Parallelism vs ZeRO-3)",
    )

    print("\n" + "=" * 80)
    print("Orchestrating visual manifestations of the execution history")
    print("=" * 80)

    plot_weak_scaling_aggregate_throughput(weak_scaling_data)
    plot_weak_scaling_per_gpu_efficiency(weak_scaling_data)
    plot_weak_scaling_parallelism(weak_scaling_data)
    plot_weak_scaling_architecture(weak_scaling_data)

    plot_training_time_comparison(ptd_vs_zero3_data)
    plot_throughput_comparison(ptd_vs_zero3_data)
    plot_throughput_time_frontier(ptd_vs_zero3_data)
    plot_model_size_training_time_lines(ptd_vs_zero3_data)

    print("\nSystemic alignment complete.")
    print(f"Artifacts continuously integrated into: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()