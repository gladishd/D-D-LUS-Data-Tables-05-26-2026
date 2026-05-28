#!/usr/bin/env python3
"""
Megatron-LM Systemic Scaling & Synchronization Visualizer

This script processes the execution histories of distributed language models,
translating raw performance metrics into a consistent namespace. It explores the
boundaries of forward time execution, the pseudo entanglement of tensor and
pipeline parallelism, and the aggregate thermodynamic efficiency of the cluster.

Place this script in the same folder as:
    megatron_lm_page_8_table_1_weak_scaling_throughput.csv
    megatron_lm_page_9_table_2_ptd_vs_zero3.csv

Then run:
    python3 graph_megatron_lm_tables_script_graphing.py
"""

import os
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# Establish a consistent aesthetic order for all visualizations, reflecting
# the need for a holistic approach to determinism and presentation.
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams.update({
    'font.family': 'sans-serif',
    'axes.titleweight': 'bold',
    'axes.labelsize': 11,
    'axes.titlepad': 15,
    'lines.linewidth': 2.5,
    'legend.frameon': True,
    'legend.fancybox': True,
    'legend.framealpha': 0.9,
    'figure.facecolor': '#f8f9fa',
    'axes.facecolor': '#ffffff',
})

BASE_DIR = Path(__file__).resolve().parent

WEAK_SCALING_HISTORY_FILE = BASE_DIR / "megatron_lm_page_8_table_1_weak_scaling_throughput.csv"
PTD_ZERO3_HISTORY_FILE = BASE_DIR / "megatron_lm_page_9_table_2_ptd_vs_zero3.csv"

ARTIFACT_NAMESPACE_DIR = BASE_DIR / "megatron_lm_plots"
ARTIFACT_NAMESPACE_DIR.mkdir(exist_ok=True)


def reconcile_to_deterministic_numeric(series: pd.Series) -> pd.Series:
    """
    Reconciles sets of abstract data types into strictly deterministic numeric values.
    By separating syntactic sugar from computational semantics, we prevent
    intrinsically weird reads during the continuous integration of data histories.
    """
    return pd.to_numeric(
        series.astype(str)
        .str.replace("%", "", regex=False)
        .str.replace("*", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip(),
        errors="coerce",
    )


def commit_visual_artifact(filename: str) -> None:
    """
    Commits the visual representation of our partial orders to disk.
    """
    output_path = ARTIFACT_NAMESPACE_DIR / filename
    plt.tight_layout()
    plt.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close()
    print(f"Artifact materialized: {output_path}")


def load_weak_scaling_history() -> pd.DataFrame:
    """
    Loads the continuous history of data into a consistent namespace.
    We analyze the shape to ensure we aren't building our subsequent
    ontological definitions on quicksand.
    """
    state_history = pd.read_csv(WEAK_SCALING_HISTORY_FILE)

    numeric_columns = [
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

    for column in numeric_columns:
        state_history[column] = reconcile_to_deterministic_numeric(state_history[column])

    print("\nOntology Extract: Weak Scaling Throughput")
    print("=" * 72)
    print("Dimensionality (Shape):", state_history.shape)
    print("Abstract Data Types (Columns):", state_history.columns.tolist())
    print("\nInitial Temporal State:")
    print(state_history.head())
    print("\nThermodynamic & Systemic Summaries:")
    print(state_history.describe())

    return state_history


def load_ptd_zero3_history() -> pd.DataFrame:
    """
    Extracts the operational limits of data movement versus arithmetic operations.
    """
    state_history = pd.read_csv(PTD_ZERO3_HISTORY_FILE)

    numeric_columns = [
        "Number of parameters (billion)",
        "Model-parallel size",
        "Batch size",
        "Number of GPUs",
        "Microbatch size",
        "Achieved teraFLOP/s per GPU",
        "Training time for 300B tokens (days)",
    ]

    for column in numeric_columns:
        state_history[column] = reconcile_to_deterministic_numeric(state_history[column])

    print("\nOntology Extract: PTD vs ZeRO-3")
    print("=" * 72)
    print("Dimensionality (Shape):", state_history.shape)
    print("Abstract Data Types (Columns):", state_history.columns.tolist())
    print("\nInitial Temporal State:")
    print(state_history.head())
    print("\nThermodynamic & Systemic Summaries:")
    print(state_history.describe())

    return state_history


def plot_weak_scaling_aggregate_throughput(state_history: pd.DataFrame) -> None:
    """
    Visualizes aggregate petaFLOP/s. This helps us observe the boundaries of
    thermodynamic limitations on computation as the systemic orchestra scales out.
    """
    plt.figure(figsize=(11, 7))

    plt.plot(
        state_history["Number of GPUs"],
        state_history["Achieved aggregate petaFLOP/s"],
        marker="o",
        markersize=8,
        color="#2c3e50",
        mfc="#e74c3c",
        mec="white",
        mew=1.5,
    )

    for _, actor_state in state_history.iterrows():
        plt.annotate(
            f'{actor_state["Number of parameters (billion)"]:g}B',
            xy=(
                actor_state["Number of GPUs"],
                actor_state["Achieved aggregate petaFLOP/s"],
            ),
            xytext=(8, 8),
            textcoords="offset points",
            fontsize=10,
            fontweight='bold',
            color="#34495e"
        )

    plt.title("Systemic Scaling: Aggregate Throughput vs Node Count")
    plt.xlabel("Concurrent Actors (GPUs)")
    plt.ylabel("Achieved Aggregate petaFLOP/s")
    plt.grid(True, alpha=0.4, linestyle='--')

    commit_visual_artifact("weak_scaling_aggregate_petaflops_vs_gpus.png")


def plot_weak_scaling_per_gpu_efficiency(state_history: pd.DataFrame) -> None:
    """
    Analyzes the per-node efficiency, akin to establishing the optimal conductor
    for our distributed orchestra. We contrast raw FLOPs against the limits of
    the underlying state machines.
    """
    fig, left_axis = plt.subplots(figsize=(11, 7))

    color_left = "#2980b9"
    left_axis.plot(
        state_history["Number of parameters (billion)"],
        state_history["Achieved teraFLOP/s per GPU"],
        marker="o",
        markersize=8,
        color=color_left,
        label="Achieved teraFLOP/s per GPU",
    )

    left_axis.set_xlabel("System Complexity: Number of Parameters (billions)")
    left_axis.set_ylabel("Achieved teraFLOP/s per GPU", color=color_left, fontweight='bold')
    left_axis.tick_params(axis='y', labelcolor=color_left)
    left_axis.grid(True, alpha=0.4, linestyle='--')

    right_axis = left_axis.twinx()
    color_right = "#c0392b"

    right_axis.plot(
        state_history["Number of parameters (billion)"],
        state_history["Percentage of theoretical peak FLOP/s"],
        marker="s",
        markersize=8,
        linestyle="--",
        color=color_right,
        label="Percentage of theoretical peak FLOP/s",
    )

    right_axis.set_ylabel("Percentage of Theoretical Peak FLOP/s", color=color_right, fontweight='bold')
    right_axis.tick_params(axis='y', labelcolor=color_right)

    left_lines, left_labels = left_axis.get_legend_handles_labels()
    right_lines, right_labels = right_axis.get_legend_handles_labels()

    left_axis.legend(
        left_lines + right_lines,
        left_labels + right_labels,
        loc="upper right",
    )

    plt.title("Systemic Scaling: Per-Actor Throughput & Thermodynamic Efficiency")

    commit_visual_artifact("weak_scaling_per_gpu_throughput_and_efficiency.png")


def plot_weak_scaling_parallelism(state_history: pd.DataFrame) -> None:
    """
    Charts the synthetic causality and pseudo entanglement configurations.
    This illustrates how we negotiate concurrent systems without falling into
    the trap of unbounded synchronization wait times.
    """
    plt.figure(figsize=(11, 7))

    plt.plot(
        state_history["Number of parameters (billion)"],
        state_history["Tensor model-parallel size"],
        marker="o",
        markersize=8,
        color="#8e44ad",
        label="Tensor model-parallel size",
    )

    plt.plot(
        state_history["Number of parameters (billion)"],
        state_history["Pipeline model-parallel size"],
        marker="s",
        markersize=8,
        color="#27ae60",
        label="Pipeline model-parallel size",
    )

    plt.title("Synthetic Entanglement: Parallelism Configurations vs Complexity")
    plt.xlabel("System Complexity: Number of Parameters (billions)")
    plt.ylabel("Parallelism Vector Size")
    plt.grid(True, alpha=0.4, linestyle='--')
    plt.legend(loc="upper left")

    commit_visual_artifact("weak_scaling_parallelism_configuration.png")


def plot_weak_scaling_architecture(state_history: pd.DataFrame) -> None:
    """
    Demonstrates the hierarchical emergence of the model architecture.
    It is, in essence, object-oriented programming in hardware limits.
    """
    fig, left_axis = plt.subplots(figsize=(11, 7))

    color_left = "#16a085"
    left_axis.plot(
        state_history["Number of parameters (billion)"],
        state_history["Hidden size"],
        marker="o",
        markersize=8,
        color=color_left,
        label="Hidden size",
    )

    left_axis.set_xlabel("System Complexity: Number of Parameters (billions)")
    left_axis.set_ylabel("Hidden Size Dimensionality", color=color_left, fontweight='bold')
    left_axis.grid(True, alpha=0.4, linestyle='--')

    right_axis = left_axis.twinx()

    right_axis.plot(
        state_history["Number of parameters (billion)"],
        state_history["Attention heads"],
        marker="s",
        markersize=8,
        linestyle="--",
        color="#d35400",
        label="Attention heads",
    )

    right_axis.plot(
        state_history["Number of parameters (billion)"],
        state_history["Number of layers"],
        marker="^",
        markersize=8,
        linestyle=":",
        color="#2980b9",
        label="Number of layers",
    )

    right_axis.set_ylabel("Categorical Multipliers (Heads / Layers)", fontweight='bold')

    left_lines, left_labels = left_axis.get_legend_handles_labels()
    right_lines, right_labels = right_axis.get_legend_handles_labels()

    left_axis.legend(
        left_lines + right_lines,
        left_labels + right_labels,
        loc="upper left",
    )

    plt.title("Hierarchical Emergence: Architecture Growth Topology")

    commit_visual_artifact("weak_scaling_architecture_growth.png")


def synthesize_orchestration_label(actor_state: pd.Series) -> str:
    """
    Constructs a semantic label for the batch-based processing models.
    """
    return (
        f'{actor_state["Number of parameters (billion)"]:g}B | '
        f'{int(actor_state["Number of GPUs"])} Nodes | '
        f'μB={int(actor_state["Microbatch size"])}'
    )


def establish_partial_order(state_history: pd.DataFrame) -> pd.DataFrame:
    """
    The universe is likely in a vast number of partial orders; we sort the data here
    to establish a consistent timeline for our visualizations, aligning the orchestration
    schemas perfectly to avoid visually weird reads.
    """
    ordered = state_history.copy()

    scheme_order = {
        "ZeRO-3 without Model Parallelism": 0,
        "PTD Parallelism": 1,
    }

    ordered["Scheme Order"] = ordered["Scheme"].map(scheme_order).fillna(99)

    ordered = ordered.sort_values(
        by=[
            "Scheme Order",
            "Number of parameters (billion)",
            "Number of GPUs",
            "Microbatch size",
        ]
    )

    ordered["Configuration"] = ordered.apply(synthesize_orchestration_label, axis=1)

    return ordered


def plot_training_time_comparison(state_history: pd.DataFrame) -> None:
    """
    Compares the continuous integration of data histories via forward training time.
    """
    ordered = establish_partial_order(state_history)
    x_positions = range(len(ordered))

    plt.figure(figsize=(14, 8))

    bars = plt.bar(
        x_positions,
        ordered["Training time for 300B tokens (days)"],
        color="#3498db",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85
    )

    for bar, scheme in zip(bars, ordered["Scheme"]):
        if scheme == "PTD Parallelism":
            bar.set_hatch("///")
            bar.set_color("#e67e22")
            bar.set_edgecolor("black")

    plt.title("Consensus Protocols: Forward Time Execution for 300B Tokens")
    plt.xlabel("Batch-Based Orchestration Configuration")
    plt.ylabel("Forward Time Execution (days)")
    plt.xticks(
        ticks=list(x_positions),
        labels=ordered["Configuration"],
        rotation=45,
        ha="right",
        fontsize=9
    )
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    zero3_legend = plt.Rectangle((0, 0), 1, 1, facecolor="#3498db", edgecolor="black", label="ZeRO-3 without Model Parallelism")
    ptd_legend = plt.Rectangle((0, 0), 1, 1, facecolor="#e67e22", edgecolor="black", hatch="///", label="PTD Parallelism")

    plt.legend(handles=[zero3_legend, ptd_legend], loc="upper left")

    commit_visual_artifact("ptd_vs_zero3_training_time_days.png")


def plot_throughput_comparison(state_history: pd.DataFrame) -> None:
    """
    Assesses the optimal boundaries of data movement and arithmetic operations
    by contrasting the resulting teraFLOP/s per node.
    """
    ordered = establish_partial_order(state_history)
    x_positions = range(len(ordered))

    plt.figure(figsize=(14, 8))

    bars = plt.bar(
        x_positions,
        ordered["Achieved teraFLOP/s per GPU"],
        color="#9b59b6",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85
    )

    for bar, scheme in zip(bars, ordered["Scheme"]):
        if scheme == "PTD Parallelism":
            bar.set_hatch("\\\\\\")
            bar.set_color("#1abc9c")
            bar.set_edgecolor("black")

    plt.title("Data Movement Limits: Achieved Linearizable Throughput per Node")
    plt.xlabel("Batch-Based Orchestration Configuration")
    plt.ylabel("Achieved teraFLOP/s per Node")
    plt.xticks(
        ticks=list(x_positions),
        labels=ordered["Configuration"],
        rotation=45,
        ha="right",
        fontsize=9
    )
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    zero3_legend = plt.Rectangle((0, 0), 1, 1, facecolor="#9b59b6", edgecolor="black", label="ZeRO-3 without Model Parallelism")
    ptd_legend = plt.Rectangle((0, 0), 1, 1, facecolor="#1abc9c", edgecolor="black", hatch="\\\\\\", label="PTD Parallelism")

    plt.legend(handles=[zero3_legend, ptd_legend], loc="upper left")

    commit_visual_artifact("ptd_vs_zero3_throughput_per_gpu.png")


def plot_throughput_time_frontier(state_history: pd.DataFrame) -> None:
    """
    Explores the frontier of forward time execution versus serializable throughput.
    The goal is to push the state machine toward the optimal convergence zone.
    """
    plt.figure(figsize=(11, 7))

    for _, actor_state in state_history.iterrows():
        is_ptd = actor_state["Scheme"] == "PTD Parallelism"
        marker = "s" if is_ptd else "o"
        color = "#e67e22" if is_ptd else "#3498db"

        plt.scatter(
            actor_state["Achieved teraFLOP/s per GPU"],
            actor_state["Training time for 300B tokens (days)"],
            marker=marker,
            s=120,
            color=color,
            edgecolors="black",
            linewidth=1.5,
            alpha=0.85,
            zorder=3
        )

        plt.annotate(
            f'{actor_state["Number of parameters (billion)"]:g}B / '
            f'{int(actor_state["Number of GPUs"])} Nodes',
            xy=(
                actor_state["Achieved teraFLOP/s per GPU"],
                actor_state["Training time for 300B tokens (days)"],
            ),
            xytext=(8, 8),
            textcoords="offset points",
            fontsize=9,
            fontweight='medium',
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="gray", alpha=0.8)
        )

    zero3_handle = plt.Line2D([], [], marker="o", color="w", markerfacecolor="#3498db", markeredgecolor="black", markersize=10, label="ZeRO-3 without Model Parallelism")
    ptd_handle = plt.Line2D([], [], marker="s", color="w", markerfacecolor="#e67e22", markeredgecolor="black", markersize=10, label="PTD Parallelism")

    plt.title("The Execution Frontier: Serializable Throughput vs Forward Time")
    plt.xlabel("Operational Velocity: Achieved teraFLOP/s per Node")
    plt.ylabel("Temporal Cost: Training Time for 300B Tokens (days)")
    plt.grid(True, alpha=0.4, linestyle='--')
    plt.legend(handles=[zero3_handle, ptd_handle], loc="upper right")

    commit_visual_artifact("ptd_vs_zero3_throughput_time_frontier.png")


def plot_training_time_vs_gpus(state_history: pd.DataFrame) -> None:
    """
    Plots the continuous time execution evolution across simultaneous processing
    windows, grouped strictly by the architectural schemes.
    """
    fig, ax = plt.subplots(figsize=(11, 7))

    grouped = state_history.groupby(
        [
            "Scheme",
            "Number of parameters (billion)",
        ]
    )

    color_map = {
        "ZeRO-3 without Model Parallelism": "#2980b9",
        "PTD Parallelism": "#c0392b"
    }

    for (scheme, parameters), group in grouped:
        group = group.sort_values("Number of GPUs")
        linestyle = "--" if scheme == "PTD Parallelism" else "-"

        ax.plot(
            group["Number of GPUs"],
            group["Training time for 300B tokens (days)"],
            marker="o",
            markersize=7,
            linestyle=linestyle,
            color=color_map.get(scheme, "black"),
            linewidth=2.5,
            label=f"{scheme}, {parameters:g}B",
        )

    ax.set_title("Temporal Convergence: Forward Time Execution vs Orchestration Node Count")
    ax.set_xlabel("Concurrent Actors (GPUs)")
    ax.set_ylabel("Forward Time Execution for 300B Tokens (days)")

    ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    ax.grid(True, alpha=0.4, linestyle='--')
    ax.legend(loc="upper right", fontsize=9)

    commit_visual_artifact("ptd_vs_zero3_training_time_vs_gpus.png")


def main():
    """
    Initializes the non-blocking read of data stores and coordinates the orchestration
    of all deterministic output artifacts.
    """
    weak_scaling_state = load_weak_scaling_history()
    ptd_zero3_state = load_ptd_zero3_history()

    print("\nOrchestrating visual manifestations of the execution history...")
    print("=" * 72)

    plot_weak_scaling_aggregate_throughput(weak_scaling_state)
    plot_weak_scaling_per_gpu_efficiency(weak_scaling_state)
    plot_weak_scaling_parallelism(weak_scaling_state)
    plot_weak_scaling_architecture(weak_scaling_state)

    plot_training_time_comparison(ptd_zero3_state)
    plot_throughput_comparison(ptd_zero3_state)
    plot_throughput_time_frontier(ptd_zero3_state)
    plot_training_time_vs_gpus(ptd_zero3_state)

    print("\nSystemic alignment complete.")
    print(f"Artifacts continuously integrated into: {ARTIFACT_NAMESPACE_DIR}")


if __name__ == "__main__":
    main()