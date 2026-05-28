#!/usr/bin/env python3
"""
Megatron-LM Systemic Scaling & Synchronization Visualizer

This script processes the execution histories of distributed language models,
translating raw performance metrics into a consistent namespace. It explores the
boundaries of forward time execution, the pseudo entanglement of tensor and
pipeline parallelism, and the aggregate thermodynamic efficiency of the cluster.

It reads the continuous integration of data histories from:
    1. megatron_lm_page_8_table_1_weak_scaling_throughput.csv
    2. megatron_lm_page_9_table_2_ptd_vs_zero3.csv

And produces publication-style, deterministic visual artifacts in:
    megatron_lm_plots/
"""

from __future__ import annotations

import csv
import math
from pathlib import Path
from typing import Dict, List, Any, Tuple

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


SCRIPT_DIR = Path(__file__).resolve().parent

WEAK_SCALING_HISTORY_CSV = SCRIPT_DIR / "megatron_lm_page_8_table_1_weak_scaling_throughput.csv"
PTD_VS_ZERO3_HISTORY_CSV = SCRIPT_DIR / "megatron_lm_page_9_table_2_ptd_vs_zero3.csv"

ARTIFACT_NAMESPACE_DIR = SCRIPT_DIR / "megatron_lm_plots"


def reconcile_to_deterministic_numeric(value: str) -> float:
    """
    Reconciles sets of abstract data types into strictly deterministic numeric values.
    By separating syntactic sugar from computational semantics, we prevent
    intrinsically weird reads during the continuous integration of data histories.

    Empty or incalculable states are mapped to math.nan.
    """
    if value is None:
        return math.nan

    cleaned_state = (
        str(value)
        .strip()
        .replace("%", "")
        .replace("*", "")
        .replace(",", "")
    )

    if cleaned_state == "":
        return math.nan

    try:
        return float(cleaned_state)
    except ValueError:
        return math.nan


def integrate_data_histories(csv_path: Path) -> List[Dict[str, Any]]:
    """
    Reads a CSV file to establish a continuous integration of data histories
    into a consistent operational namespace.
    """
    if not csv_path.exists():
        raise FileNotFoundError(f"Missing required temporal history: {csv_path}")

    with csv_path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def commit_visual_artifact(filename: str) -> Path:
    """
    Commits the visual representation of our partial orders to disk.
    """
    ARTIFACT_NAMESPACE_DIR.mkdir(parents=True, exist_ok=True)

    output_path = ARTIFACT_NAMESPACE_DIR / filename

    plt.tight_layout()
    plt.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close()

    return output_path


def plot_systemic_scaling_aggregate_throughput(state_history: List[Dict[str, Any]]) -> Path:
    """
    Visualizes aggregate petaFLOP/s. This helps us observe the boundaries of
    thermodynamic limitations on computation as the systemic orchestra scales out.
    """
    concurrent_actors = [
        reconcile_to_deterministic_numeric(row["Number of GPUs"])
        for row in state_history
    ]

    aggregate_petaflops = [
        reconcile_to_deterministic_numeric(row["Achieved aggregate petaFLOP/s"])
        for row in state_history
    ]

    system_complexity = [
        reconcile_to_deterministic_numeric(row["Number of parameters (billion)"])
        for row in state_history
    ]

    plt.figure(figsize=(11, 7))

    plt.plot(
        concurrent_actors,
        aggregate_petaflops,
        marker="o",
        markersize=8,
        color="#2c3e50",
        mfc="#e74c3c",
        mec="white",
        mew=1.5,
        linewidth=2.5,
    )

    for x_val, y_val, complexity in zip(concurrent_actors, aggregate_petaflops, system_complexity):
        plt.annotate(
            f"{complexity:g}B",
            xy=(x_val, y_val),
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

    return commit_visual_artifact("weak_scaling_aggregate_petaflops_vs_gpus.png")


def plot_systemic_scaling_per_actor_efficiency(state_history: List[Dict[str, Any]]) -> Path:
    """
    Analyzes the per-node efficiency, akin to establishing the optimal conductor
    for our distributed orchestra. We contrast raw FLOPs against the limits of
    the underlying state machines.
    """
    system_complexity = [
        reconcile_to_deterministic_numeric(row["Number of parameters (billion)"])
        for row in state_history
    ]

    linearizable_throughput = [
        reconcile_to_deterministic_numeric(row["Achieved teraFLOP/s per GPU"])
        for row in state_history
    ]

    thermodynamic_efficiency = [
        reconcile_to_deterministic_numeric(row["Percentage of theoretical peak FLOP/s"])
        for row in state_history
    ]

    fig, left_axis = plt.subplots(figsize=(11, 7))
    color_left = "#2980b9"

    left_axis.plot(
        system_complexity,
        linearizable_throughput,
        marker="o",
        markersize=8,
        color=color_left,
        linewidth=2.5,
        label="Achieved teraFLOP/s per GPU",
    )

    left_axis.set_xlabel("System Complexity: Number of Parameters (billions)")
    left_axis.set_ylabel("Achieved teraFLOP/s per GPU", color=color_left, fontweight='bold')
    left_axis.tick_params(axis='y', labelcolor=color_left)
    left_axis.grid(True, alpha=0.4, linestyle='--')

    right_axis = left_axis.twinx()
    color_right = "#c0392b"

    right_axis.plot(
        system_complexity,
        thermodynamic_efficiency,
        marker="s",
        markersize=8,
        color=color_right,
        linewidth=2.5,
        linestyle="--",
        label="Percentage of theoretical peak FLOP/s",
    )

    right_axis.set_ylabel("Percentage of Theoretical Peak FLOP/s", color=color_right, fontweight='bold')
    right_axis.tick_params(axis='y', labelcolor=color_right)

    lines_1, labels_1 = left_axis.get_legend_handles_labels()
    lines_2, labels_2 = right_axis.get_legend_handles_labels()

    left_axis.legend(
        lines_1 + lines_2,
        labels_1 + labels_2,
        loc="upper right",
    )

    plt.title("Systemic Scaling: Per-Actor Throughput & Thermodynamic Efficiency")

    return commit_visual_artifact("weak_scaling_per_gpu_efficiency_vs_model_size.png")


def plot_hierarchical_emergence_architecture(state_history: List[Dict[str, Any]]) -> Path:
    """
    Demonstrates the hierarchical emergence of the model architecture.
    It is, in essence, object-oriented programming in hardware limits.
    """
    system_complexity = [
        reconcile_to_deterministic_numeric(row["Number of parameters (billion)"])
        for row in state_history
    ]

    hidden_size_dimensionality = [
        reconcile_to_deterministic_numeric(row["Hidden size"])
        for row in state_history
    ]

    categorical_layers = [
        reconcile_to_deterministic_numeric(row["Number of layers"])
        for row in state_history
    ]

    categorical_heads = [
        reconcile_to_deterministic_numeric(row["Attention heads"])
        for row in state_history
    ]

    fig, left_axis = plt.subplots(figsize=(11, 7))
    color_left = "#16a085"

    left_axis.plot(
        system_complexity,
        hidden_size_dimensionality,
        marker="o",
        markersize=8,
        color=color_left,
        linewidth=2.5,
        label="Hidden size",
    )
    left_axis.set_xlabel("System Complexity: Number of Parameters (billions)")
    left_axis.set_ylabel("Hidden Size Dimensionality", color=color_left, fontweight='bold')
    left_axis.grid(True, alpha=0.4, linestyle='--')

    right_axis = left_axis.twinx()

    right_axis.plot(
        system_complexity,
        categorical_layers,
        marker="s",
        markersize=8,
        color="#2980b9",
        linewidth=2.5,
        linestyle="--",
        label="Number of layers",
    )

    right_axis.plot(
        system_complexity,
        categorical_heads,
        marker="^",
        markersize=8,
        color="#d35400",
        linewidth=2.5,
        linestyle=":",
        label="Attention heads",
    )
    right_axis.set_ylabel("Categorical Multipliers (Heads / Layers)", fontweight='bold')

    lines_1, labels_1 = left_axis.get_legend_handles_labels()
    lines_2, labels_2 = right_axis.get_legend_handles_labels()

    left_axis.legend(
        lines_1 + lines_2,
        labels_1 + labels_2,
        loc="upper left",
    )

    plt.title("Hierarchical Emergence: Architecture Growth Topology")

    return commit_visual_artifact("weak_scaling_model_structure_growth.png")


def establish_partial_orders(
    state_history: List[Dict[str, Any]]
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """
    The universe is likely in a vast number of partial orders; we sort the data here
    to establish a consistent timeline for our visualizations, aligning the orchestration
    schemas perfectly to avoid visually weird reads.
    """
    zero3_history = []
    ptd_history = []

    for state in state_history:
        scheme = state["Scheme"].strip().lower()

        if "zero" in scheme:
            zero3_history.append(state)
        elif "ptd" in scheme:
            ptd_history.append(state)

    return zero3_history, ptd_history


def synthesize_orchestration_label(actor_state: Dict[str, Any]) -> str:
    """
    Constructs a semantic label for the batch-based processing models.
    """
    params = reconcile_to_deterministic_numeric(actor_state["Number of parameters (billion)"])
    nodes = reconcile_to_deterministic_numeric(actor_state["Number of GPUs"])
    microbatch_window = reconcile_to_deterministic_numeric(actor_state["Microbatch size"])

    return f"{params:g}B | {int(nodes)} Nodes | μB={int(microbatch_window)}"


def plot_consensus_protocols_training_time(state_history: List[Dict[str, Any]]) -> Path:
    """
    Compares the continuous integration of data histories via forward training time.
    """
    zero3_history, ptd_history = establish_partial_orders(state_history)

    labels = [synthesize_orchestration_label(state) for state in zero3_history] + \
             [synthesize_orchestration_label(state) for state in ptd_history]

    forward_time_execution = [
        reconcile_to_deterministic_numeric(state["Training time for 300B tokens (days)"])
        for state in zero3_history
    ] + [
        reconcile_to_deterministic_numeric(state["Training time for 300B tokens (days)"])
        for state in ptd_history
    ]

    schemas = [state["Scheme"] for state in zero3_history] + \
              [state["Scheme"] for state in ptd_history]

    x_positions = list(range(len(labels)))

    plt.figure(figsize=(14, 8))

    bars = plt.bar(
        x_positions,
        forward_time_execution,
        color="#3498db",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85
    )

    for bar, schema in zip(bars, schemas):
        if "PTD" in schema:
            bar.set_hatch("///")
            bar.set_color("#e67e22")
            bar.set_edgecolor("black")

    plt.title("Consensus Protocols: Forward Time Execution for 300B Tokens")
    plt.xlabel("Batch-Based Orchestration Configuration")
    plt.ylabel("Forward Time Execution (days)")
    plt.xticks(
        x_positions,
        labels,
        rotation=45,
        ha="right",
        fontsize=9
    )
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    zero3_patch = plt.Rectangle((0, 0), 1, 1, facecolor="#3498db", edgecolor="black", label="ZeRO-3 without Model Parallelism")
    ptd_patch = plt.Rectangle((0, 0), 1, 1, facecolor="#e67e22", edgecolor="black", hatch="///", label="PTD Parallelism")

    plt.legend(handles=[zero3_patch, ptd_patch], loc="upper left")

    return commit_visual_artifact("ptd_vs_zero3_training_time_days.png")


def plot_data_movement_limits_throughput(state_history: List[Dict[str, Any]]) -> Path:
    """
    Assesses the optimal boundaries of data movement and arithmetic operations
    by contrasting the resulting teraFLOP/s per node.
    """
    zero3_history, ptd_history = establish_partial_orders(state_history)

    labels = [synthesize_orchestration_label(state) for state in zero3_history] + \
             [synthesize_orchestration_label(state) for state in ptd_history]

    linearizable_throughput = [
        reconcile_to_deterministic_numeric(state["Achieved teraFLOP/s per GPU"])
        for state in zero3_history
    ] + [
        reconcile_to_deterministic_numeric(state["Achieved teraFLOP/s per GPU"])
        for state in ptd_history
    ]

    schemas = [state["Scheme"] for state in zero3_history] + \
              [state["Scheme"] for state in ptd_history]

    x_positions = list(range(len(labels)))

    plt.figure(figsize=(14, 8))

    bars = plt.bar(
        x_positions,
        linearizable_throughput,
        color="#9b59b6",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85
    )

    for bar, schema in zip(bars, schemas):
        if "PTD" in schema:
            bar.set_hatch("\\\\\\")
            bar.set_color("#1abc9c")
            bar.set_edgecolor("black")

    plt.title("Data Movement Limits: Achieved Linearizable Throughput per Node")
    plt.xlabel("Batch-Based Orchestration Configuration")
    plt.ylabel("Achieved teraFLOP/s per Node")
    plt.xticks(
        x_positions,
        labels,
        rotation=45,
        ha="right",
        fontsize=9
    )
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    zero3_patch = plt.Rectangle((0, 0), 1, 1, facecolor="#9b59b6", edgecolor="black", label="ZeRO-3 without Model Parallelism")
    ptd_patch = plt.Rectangle((0, 0), 1, 1, facecolor="#1abc9c", edgecolor="black", hatch="\\\\\\", label="PTD Parallelism")

    plt.legend(handles=[zero3_patch, ptd_patch], loc="upper left")

    return commit_visual_artifact("ptd_vs_zero3_teraflops_per_gpu.png")


def plot_execution_frontier(state_history: List[Dict[str, Any]]) -> Path:
    """
    Explores the frontier of forward time execution versus serializable throughput.
    The goal is to push the state machine toward the optimal convergence zone.
    """
    plt.figure(figsize=(11, 7))

    for actor_state in state_history:
        schema = actor_state["Scheme"]
        params = reconcile_to_deterministic_numeric(actor_state["Number of parameters (billion)"])
        nodes = reconcile_to_deterministic_numeric(actor_state["Number of GPUs"])
        linearizable_throughput = reconcile_to_deterministic_numeric(actor_state["Achieved teraFLOP/s per GPU"])
        forward_time = reconcile_to_deterministic_numeric(actor_state["Training time for 300B tokens (days)"])

        is_ptd = "PTD" in schema
        marker = "s" if is_ptd else "o"
        color = "#e67e22" if is_ptd else "#3498db"

        plt.scatter(
            linearizable_throughput,
            forward_time,
            marker=marker,
            s=120,
            color=color,
            edgecolors="black",
            linewidth=1.5,
            alpha=0.85,
            zorder=3
        )

        plt.annotate(
            f"{params:g}B / {int(nodes)} Nodes",
            xy=(linearizable_throughput, forward_time),
            xytext=(8, 8),
            textcoords="offset points",
            fontsize=9,
            fontweight='medium',
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="gray", alpha=0.8)
        )

    plt.title("The Execution Frontier: Serializable Throughput vs Forward Time")
    plt.xlabel("Operational Velocity: Achieved teraFLOP/s per Node")
    plt.ylabel("Temporal Cost: Training Time for 300B Tokens (days)")
    plt.grid(True, alpha=0.4, linestyle='--')

    zero3_handle = plt.Line2D([], [], marker="o", color="w", markerfacecolor="#3498db", markeredgecolor="black", markersize=10, label="ZeRO-3 without Model Parallelism")
    ptd_handle = plt.Line2D([], [], marker="s", color="w", markerfacecolor="#e67e22", markeredgecolor="black", markersize=10, label="PTD Parallelism")

    plt.legend(handles=[zero3_handle, ptd_handle], loc="upper right")

    return commit_visual_artifact("ptd_vs_zero3_throughput_time_frontier.png")


def main() -> None:
    """
    Initializes the non-blocking read of data stores and coordinates the orchestration
    of all deterministic output artifacts.
    """
    print("=" * 72)
    print("Megatron-LM Systemic Scaling & Synchronization Visualizer")
    print("=" * 72)

    weak_scaling_state = integrate_data_histories(WEAK_SCALING_HISTORY_CSV)
    ptd_vs_zero3_state = integrate_data_histories(PTD_VS_ZERO3_HISTORY_CSV)

    materialized_artifacts = []

    materialized_artifacts.append(
        plot_systemic_scaling_aggregate_throughput(weak_scaling_state)
    )

    materialized_artifacts.append(
        plot_systemic_scaling_per_actor_efficiency(weak_scaling_state)
    )

    materialized_artifacts.append(
        plot_hierarchical_emergence_architecture(weak_scaling_state)
    )

    materialized_artifacts.append(
        plot_consensus_protocols_training_time(ptd_vs_zero3_state)
    )

    materialized_artifacts.append(
        plot_data_movement_limits_throughput(ptd_vs_zero3_state)
    )

    materialized_artifacts.append(
        plot_execution_frontier(ptd_vs_zero3_state)
    )

    print("\nSystemic alignment complete. Artifacts continuously integrated into:")
    for path in materialized_artifacts:
        print(f"  - {path}")

    print("\nDone.")


if __name__ == "__main__":
    main()