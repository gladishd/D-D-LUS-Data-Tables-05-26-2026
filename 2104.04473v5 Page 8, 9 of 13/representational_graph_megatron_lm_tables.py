#!/usr/bin/env python3
"""
Megatron-LM Computational Artifact Generator

The ability to generate data to do experiments, computational or otherwise, far outstrips
the ability to understand what's going on. Visualizing them helps make those thoughts
more concrete so we can build on them in a more effective way.

Place this file in the same directory as:
- megatron_lm_page_8_table_1_weak_scaling_throughput.csv
- megatron_lm_page_9_table_2_ptd_vs_zero3.csv

Outputs PNG visual artifacts into:
    computational_artifacts/
"""

from __future__ import annotations

import csv
import math
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt

# Enhance the representational system for our visual artifacts
plt.style.use('ggplot')
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['axes.prop_cycle'] = plt.cycler(
    color=['#348ABD', '#E24A33', '#988ED5', '#777777', '#FBC15E', '#8EBA42', '#FFB5B8']
)

SCRIPT_DIR = Path(__file__).resolve().parent

WEAK_SCALING_DATASET = (
    SCRIPT_DIR
    / "megatron_lm_page_8_table_1_weak_scaling_throughput.csv"
)

PTD_VS_ZERO3_DATASET = (
    SCRIPT_DIR
    / "megatron_lm_page_9_table_2_ptd_vs_zero3.csv"
)

ARTIFACT_DIR = SCRIPT_DIR / "computational_artifacts"


def extract_abstract_value(value: Any) -> float:
    """
    Convert tabular data into floats.

    Data is often couched in very practical terms, containing human-readable artifacts
    like "44%" or "2560*". We must strip away these practicalities to view the numerical
    values abstractly.
    """
    if value is None:
        return math.nan

    clarified_value = (
        str(value)
        .strip()
        .replace("%", "")
        .replace("*", "")
        .replace(",", "")
    )

    if clarified_value == "":
        return math.nan

    try:
        return float(clarified_value)
    except ValueError:
        return math.nan


def ingest_computational_data(path: Path) -> list[dict[str, str]]:
    """
    Read the historical computational data into memory.
    """
    if not path.exists():
        raise FileNotFoundError(f"Could not find computational dataset: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def preserve_visual_artifact(filename: str) -> Path:
    """
    Save the active matplotlib figure into the output directory.

    These generated charts are meant to be archival-kept, capturing the state of
    our computational understanding at this moment in time.
    """
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)

    output_path = ARTIFACT_DIR / filename

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight", facecolor='w', edgecolor='w')
    plt.close()

    return output_path


def visualize_aggregate_throughput(
    rows: list[dict[str, str]],
) -> Path:
    """
    Plot achieved aggregate petaFLOP/s as the GPU count increases.

    This ensures that as the system scales up, the underlying engine keeps on
    running and producing power linearly, avoiding structural bottlenecks.
    """
    computational_nodes = [
        extract_abstract_value(row["Number of GPUs"])
        for row in rows
    ]

    aggregate_throughput = [
        extract_abstract_value(row["Achieved aggregate petaFLOP/s"])
        for row in rows
    ]

    system_complexity = [
        extract_abstract_value(row["Number of parameters (billion)"])
        for row in rows
    ]

    plt.figure(figsize=(12, 8))

    plt.plot(
        computational_nodes,
        aggregate_throughput,
        marker="o",
        markersize=9,
        linewidth=2.5,
        alpha=0.85,
    )

    for nodes, throughput, complexity in zip(
        computational_nodes,
        aggregate_throughput,
        system_complexity,
    ):
        plt.annotate(
            f"{complexity:g}B",
            xy=(nodes, throughput),
            xytext=(8, 8),
            textcoords="offset points",
            fontsize=10,
            fontweight='bold',
        )

    plt.title("Megatron-LM Weak Scaling: Aggregate Throughput", fontsize=16, pad=15)
    plt.xlabel("Number of Computational Nodes (GPUs)", fontsize=12)
    plt.ylabel("Achieved Aggregate petaFLOP/s", fontsize=12)
    plt.grid(True, alpha=0.4, linestyle='--')

    return preserve_visual_artifact("weak_scaling_aggregate_petaflops_vs_gpus.png")


def visualize_per_node_efficiency(
    rows: list[dict[str, str]],
) -> Path:
    """
    Plot per-GPU throughput and percentage of theoretical peak.

    We must observe if pushing the model into a larger parameter space forces the
    individual nodes into a lower energy state of efficiency.
    """
    system_complexity = [
        extract_abstract_value(row["Number of parameters (billion)"])
        for row in rows
    ]

    node_throughput = [
        extract_abstract_value(row["Achieved teraFLOP/s per GPU"])
        for row in rows
    ]

    peak_utilization = [
        extract_abstract_value(row["Percentage of theoretical peak FLOP/s"])
        for row in rows
    ]

    fig, ax_primary = plt.subplots(figsize=(12, 8))

    ax_primary.plot(
        system_complexity,
        node_throughput,
        marker="o",
        markersize=9,
        linewidth=2.5,
        label="Achieved teraFLOP/s per Node",
        alpha=0.85,
    )

    ax_primary.set_xlabel("System Complexity (billions of parameters)", fontsize=12)
    ax_primary.set_ylabel("Achieved teraFLOP/s per Node", fontsize=12)
    ax_primary.grid(True, alpha=0.4, linestyle='--')

    ax_secondary = ax_primary.twinx()

    ax_secondary.plot(
        system_complexity,
        peak_utilization,
        marker="s",
        markersize=9,
        linestyle="--",
        linewidth=2.5,
        label="Percentage of Theoretical Peak",
        color="#E24A33",
        alpha=0.85,
    )

    ax_secondary.set_ylabel("Percentage of Theoretical Peak FLOP/s", fontsize=12)

    primary_lines, primary_labels = ax_primary.get_legend_handles_labels()
    secondary_lines, secondary_labels = ax_secondary.get_legend_handles_labels()

    ax_primary.legend(
        primary_lines + secondary_lines,
        primary_labels + secondary_labels,
        loc="upper right",
        frameon=True,
        shadow=True,
    )

    plt.title("Megatron-LM Weak Scaling: Per-Node Efficiency", fontsize=16, pad=15)

    return preserve_visual_artifact("weak_scaling_per_gpu_throughput_and_efficiency.png")


def visualize_parallelism_topology(
    rows: list[dict[str, str]],
) -> Path:
    """
    Plot tensor and pipeline model-parallel sizes versus model size.
    """
    system_complexity = [
        extract_abstract_value(row["Number of parameters (billion)"])
        for row in rows
    ]

    tensor_splits = [
        extract_abstract_value(row["Tensor model-parallel size"])
        for row in rows
    ]

    pipeline_splits = [
        extract_abstract_value(row["Pipeline model-parallel size"])
        for row in rows
    ]

    plt.figure(figsize=(12, 8))

    plt.plot(
        system_complexity,
        tensor_splits,
        marker="o",
        markersize=9,
        linewidth=2.5,
        label="Tensor parallel size",
        alpha=0.85,
    )

    plt.plot(
        system_complexity,
        pipeline_splits,
        marker="s",
        markersize=9,
        linewidth=2.5,
        label="Pipeline parallel size",
        alpha=0.85,
    )

    plt.title("Megatron-LM Weak Scaling: Parallelism Topology", fontsize=16, pad=15)
    plt.xlabel("System Complexity (billions of parameters)", fontsize=12)
    plt.ylabel("Degree of Parallelism", fontsize=12)
    plt.grid(True, alpha=0.4, linestyle='--')
    plt.legend(loc="upper left", frameon=True, shadow=True)

    return preserve_visual_artifact("weak_scaling_parallelism_configuration.png")


def visualize_structural_growth(
    rows: list[dict[str, str]],
) -> Path:
    """
    Plot hidden size, attention heads, and layer count versus model size.
    """
    system_complexity = [
        extract_abstract_value(row["Number of parameters (billion)"])
        for row in rows
    ]

    internal_dimensions = [
        extract_abstract_value(row["Hidden size"])
        for row in rows
    ]

    attention_mechanisms = [
        extract_abstract_value(row["Attention heads"])
        for row in rows
    ]

    structural_depth = [
        extract_abstract_value(row["Number of layers"])
        for row in rows
    ]

    fig, ax_primary = plt.subplots(figsize=(12, 8))

    ax_primary.plot(
        system_complexity,
        internal_dimensions,
        marker="o",
        markersize=9,
        linewidth=2.5,
        label="Internal dimension (Hidden size)",
        alpha=0.85,
    )

    ax_primary.set_xlabel("System Complexity (billions of parameters)", fontsize=12)
    ax_primary.set_ylabel("Internal Dimension", fontsize=12)
    ax_primary.grid(True, alpha=0.4, linestyle='--')

    ax_secondary = ax_primary.twinx()

    ax_secondary.plot(
        system_complexity,
        attention_mechanisms,
        marker="s",
        markersize=9,
        linestyle="--",
        linewidth=2.5,
        label="Attention mechanisms",
        color="#E24A33",
        alpha=0.85,
    )

    ax_secondary.plot(
        system_complexity,
        structural_depth,
        marker="^",
        markersize=9,
        linestyle=":",
        linewidth=2.5,
        label="Structural depth (Layers)",
        color="#988ED5",
        alpha=0.85,
    )

    ax_secondary.set_ylabel("Counts (Mechanisms / Layers)", fontsize=12)

    primary_lines, primary_labels = ax_primary.get_legend_handles_labels()
    secondary_lines, secondary_labels = ax_secondary.get_legend_handles_labels()

    ax_primary.legend(
        primary_lines + secondary_lines,
        primary_labels + secondary_labels,
        loc="upper left",
        frameon=True,
        shadow=True,
    )

    plt.title("Megatron-LM Weak Scaling: Structural Growth", fontsize=16, pad=15)

    return preserve_visual_artifact("weak_scaling_architecture_growth.png")


def bifurcate_by_parallelism_scheme(
    rows: list[dict[str, str]],
) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """
    Split rows into ZeRO-3 and PTD groups.

    The nucleus of a cell works in a very different way than a brain. Similarly,
    these two schemes manage the state and distribution of the model differently.
    """
    zero3_subset = []
    ptd_subset = []

    for row in rows:
        scheme = row["Scheme"].strip().lower()

        if "zero" in scheme:
            zero3_subset.append(row)
        elif "ptd" in scheme:
            ptd_subset.append(row)

    return zero3_subset, ptd_subset


def synthesize_semantic_label(row: dict[str, str]) -> str:
    """
    Build compact x-axis labels to abstractly identify configurations.
    """
    complexity = extract_abstract_value(row["Number of parameters (billion)"])
    nodes = extract_abstract_value(row["Number of GPUs"])
    microbatch = extract_abstract_value(row["Microbatch size"])

    return (
        f"{complexity:g}B | "
        f"{int(nodes)} Nodes | "
        f"μB={int(microbatch)}"
    )


def visualize_temporal_cost_comparison(
    rows: list[dict[str, str]],
) -> Path:
    """
    Plot training time for 300B tokens for ZeRO-3 and PTD.
    """
    zero3_subset, ptd_subset = bifurcate_by_parallelism_scheme(rows)
    unified_rows = zero3_subset + ptd_subset

    semantic_labels = [
        synthesize_semantic_label(row)
        for row in unified_rows
    ]

    temporal_costs = [
        extract_abstract_value(row["Training time for 300B tokens (days)"])
        for row in unified_rows
    ]

    spatial_positions = list(range(len(unified_rows)))

    plt.figure(figsize=(15, 8))

    bars = plt.bar(
        spatial_positions,
        temporal_costs,
        edgecolor='black',
        linewidth=1.2,
        alpha=0.9
    )

    for bar, row in zip(bars, unified_rows):
        if "PTD" in row["Scheme"]:
            bar.set_hatch("//")
            bar.set_color("#E24A33")
            bar.set_edgecolor("black")
        else:
            bar.set_color("#348ABD")
            bar.set_edgecolor("black")

    plt.title("Temporal Cost: ZeRO-3 vs PTD Parallelism", fontsize=16, pad=15)
    plt.xlabel("System Configuration", fontsize=12)
    plt.ylabel("Temporal Cost for 300B Tokens (days)", fontsize=12)
    plt.xticks(
        spatial_positions,
        semantic_labels,
        rotation=45,
        ha="right",
        fontsize=10
    )
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    zero3_legend = plt.Rectangle((0, 0), 1, 1, facecolor="#348ABD", edgecolor="black", label="ZeRO-3 without Model Parallelism")
    ptd_legend = plt.Rectangle((0, 0), 1, 1, facecolor="#E24A33", hatch="//", edgecolor="black", label="PTD Parallelism")

    plt.legend(handles=[zero3_legend, ptd_legend], loc="upper left", frameon=True, shadow=True)

    return preserve_visual_artifact("ptd_vs_zero3_training_time_days.png")


def visualize_computational_throughput_comparison(
    rows: list[dict[str, str]],
) -> Path:
    """
    Plot achieved teraFLOP/s per GPU for ZeRO-3 and PTD.
    """
    zero3_subset, ptd_subset = bifurcate_by_parallelism_scheme(rows)
    unified_rows = zero3_subset + ptd_subset

    semantic_labels = [
        synthesize_semantic_label(row)
        for row in unified_rows
    ]

    computational_rates = [
        extract_abstract_value(row["Achieved teraFLOP/s per GPU"])
        for row in unified_rows
    ]

    spatial_positions = list(range(len(unified_rows)))

    plt.figure(figsize=(15, 8))

    bars = plt.bar(
        spatial_positions,
        computational_rates,
        edgecolor='black',
        linewidth=1.2,
        alpha=0.9
    )

    for bar, row in zip(bars, unified_rows):
        if "PTD" in row["Scheme"]:
            bar.set_hatch("//")
            bar.set_color("#E24A33")
            bar.set_edgecolor("black")
        else:
            bar.set_color("#348ABD")
            bar.set_edgecolor("black")

    plt.title("Computational Efficiency: ZeRO-3 vs PTD Parallelism", fontsize=16, pad=15)
    plt.xlabel("System Configuration", fontsize=12)
    plt.ylabel("Achieved teraFLOP/s per Node", fontsize=12)
    plt.xticks(
        spatial_positions,
        semantic_labels,
        rotation=45,
        ha="right",
        fontsize=10
    )
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    zero3_legend = plt.Rectangle((0, 0), 1, 1, facecolor="#348ABD", edgecolor="black", label="ZeRO-3 without Model Parallelism")
    ptd_legend = plt.Rectangle((0, 0), 1, 1, facecolor="#E24A33", hatch="//", edgecolor="black", label="PTD Parallelism")

    plt.legend(handles=[zero3_legend, ptd_legend], loc="upper right", frameon=True, shadow=True)

    return preserve_visual_artifact("ptd_vs_zero3_throughput_per_gpu.png")


def visualize_throughput_time_frontier(
    rows: list[dict[str, str]],
) -> Path:
    """
    Scatter plot of per-GPU throughput versus training time.

    When we have properties described in different ways, the question is how do you
    arrange them in a kind of space? This frontier space allows us to see which
    methodology provides the most optimal path—like a sequence of lily pads that
    we can jump one to the next to get to our desired computational outcome.
    """
    plt.figure(figsize=(12, 8))

    for row in rows:
        scheme = row["Scheme"]
        complexity = extract_abstract_value(row["Number of parameters (billion)"])
        nodes = extract_abstract_value(row["Number of GPUs"])
        throughput = extract_abstract_value(row["Achieved teraFLOP/s per GPU"])
        temporal_cost = extract_abstract_value(row["Training time for 300B tokens (days)"])

        if "PTD" in scheme:
            marker = "s"
            color = "#E24A33"
        else:
            marker = "o"
            color = "#348ABD"

        plt.scatter(
            throughput,
            temporal_cost,
            marker=marker,
            c=color,
            s=120,
            edgecolors='black',
            linewidths=1,
            alpha=0.85,
        )

        plt.annotate(
            f"{complexity:g}B / {int(nodes)} Nodes",
            xy=(throughput, temporal_cost),
            xytext=(8, 8),
            textcoords="offset points",
            fontsize=9,
            fontweight='bold'
        )

    zero3_handle = plt.Line2D([], [], marker="o", color="w", markerfacecolor="#348ABD", markeredgecolor="black", markersize=10, label="ZeRO-3 without Model Parallelism")
    ptd_handle = plt.Line2D([], [], marker="s", color="w", markerfacecolor="#E24A33", markeredgecolor="black", markersize=10, label="PTD Parallelism")

    plt.title("ZeRO-3 vs PTD Parallelism: Throughput-Time Frontier Space", fontsize=16, pad=15)
    plt.xlabel("Achieved teraFLOP/s per Node", fontsize=12)
    plt.ylabel("Temporal Cost for 300B Tokens (days)", fontsize=12)
    plt.grid(True, alpha=0.4, linestyle='--')
    plt.legend(handles=[zero3_handle, ptd_handle], loc="upper right", frameon=True, shadow=True)

    return preserve_visual_artifact("ptd_vs_zero3_throughput_time_frontier.png")


def main() -> None:
    """
    Execute the generation of our visual artifacts.
    """
    print("=" * 72)
    print("Megatron-LM Computational Artifact Generator")
    print("=" * 72)

    weak_scaling_dataset = ingest_computational_data(WEAK_SCALING_DATASET)
    ptd_vs_zero3_dataset = ingest_computational_data(PTD_VS_ZERO3_DATASET)

    generated_artifacts = [
        visualize_aggregate_throughput(weak_scaling_dataset),
        visualize_per_node_efficiency(weak_scaling_dataset),
        visualize_parallelism_topology(weak_scaling_dataset),
        visualize_structural_growth(weak_scaling_dataset),
        visualize_temporal_cost_comparison(ptd_vs_zero3_dataset),
        visualize_computational_throughput_comparison(ptd_vs_zero3_dataset),
        visualize_throughput_time_frontier(ptd_vs_zero3_dataset),
    ]

    print("\nSuccessfully crystallized thoughts into visual artifacts:")

    for artifact_path in generated_artifacts:
        print(f"  - {artifact_path}")

    print("\nExploration complete.")


if __name__ == "__main__":
    main()