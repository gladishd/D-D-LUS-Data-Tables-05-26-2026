#!/usr/bin/env python3
"""
Graph Megatron-LM CSV Tables: A Computational Exploration

"The best tools I can build for going from ideas that I have to real things that I can kind of execute with."
This script acts as our computational tool, bridging the gap between raw data from our computational universe
and visual artifacts that help us build context and understanding.

Expected files in the same folder as this script:
1. megatron_lm_page_8_table_1_weak_scaling_throughput.csv
2. megatron_lm_page_9_table_2_ptd_vs_zero3.csv

Outputs PNG charts into:
    computational_artifacts/
"""

from __future__ import annotations

import csv
import math
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt

SCRIPT_DIR = Path(__file__).resolve().parent

WEAK_SCALING_CSV = SCRIPT_DIR / "megatron_lm_page_8_table_1_weak_scaling_throughput.csv"
PTD_VS_ZERO3_CSV = SCRIPT_DIR / "megatron_lm_page_9_table_2_ptd_vs_zero3.csv"

# "We are used to the idea that there are solid objects where they're kind of just sit there and nothing is really moving in them."
# This directory will hold our solid computational artifacts, preserving the history of our computational experiments.
OUTPUT_DIR = SCRIPT_DIR / "computational_artifacts"

# Set a beautiful aesthetic for our visualizations to make the patterns of the computational universe more obvious.
plt.style.use('ggplot')
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['axes.prop_cycle'] = plt.cycler(color=['#E24A33', '#348ABD', '#988ED5', '#777777', '#FBC15E', '#8EBA42', '#FFB5B8'])


def distill_foundational_value(raw_entity: Any) -> float:
    """
    "Often in the early development of some field, there's a reasonable assumption to make."
    Here we assume the input might contain structural artifacts like '%' or '*' which we must strip away.
    It takes significant effort to peel that back and see the underlying truth of the data.
    """
    if raw_entity is None:
        return math.nan

    clarified_entity = (
        str(raw_entity)
        .strip()
        .replace("%", "")
        .replace("*", "")
        .replace(",", "")
    )

    if clarified_entity == "":
        return math.nan

    try:
        return float(clarified_entity)
    except ValueError:
        return math.nan


def ingest_historical_computations(path: Path) -> list[dict[str, str]]:
    """
    "If you want to really understand the field, knowing the history of the field is really, really useful."
    We ingest these historical records to reveal the path by which the computational results were achieved.
    """
    if not path.exists():
        raise FileNotFoundError(f"Could not find our computational artifact: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def preserve_computational_artifact(filename: str) -> Path:
    """
    "That kind of experience... has a certain scarcity."
    We preserve the single thread of experience in a high-fidelity artifact so it can be observed as a foundational truth.
    """
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    artifact_path = OUTPUT_DIR / filename

    plt.tight_layout()
    plt.savefig(artifact_path, dpi=300, bbox_inches="tight", facecolor='w', edgecolor='w')
    plt.close()

    return artifact_path


def visualize_computational_scaling(historical_records: list[dict[str, str]]) -> Path:
    """
    Graph aggregate petaFLOP/s versus GPU count.

    "Every wave of automation that's come in history has changed the way that business is done."
    This shows whether our computational framework preserves useful aggregate throughput as the system scales and is automated further.
    """
    computational_nodes = [
        distill_foundational_value(record["Number of GPUs"])
        for record in historical_records
    ]

    aggregate_throughput = [
        distill_foundational_value(record["Achieved aggregate petaFLOP/s"])
        for record in historical_records
    ]

    complexity_parameters = [
        distill_foundational_value(record["Number of parameters (billion)"])
        for record in historical_records
    ]

    plt.figure(figsize=(12, 8))

    plt.plot(
        computational_nodes,
        aggregate_throughput,
        marker="o",
        markersize=10,
        linewidth=3,
        alpha=0.85
    )

    for node_count, throughput, complexity in zip(
        computational_nodes,
        aggregate_throughput,
        complexity_parameters,
    ):
        plt.annotate(
            f"{complexity:g}B",
            xy=(node_count, throughput),
            xytext=(8, 8),
            textcoords="offset points",
            fontsize=10,
            fontweight='bold'
        )

    plt.title("Computational Universe: Aggregate Throughput Scaling", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Number of Computational Nodes (GPUs)", fontsize=12)
    plt.ylabel("Achieved Aggregate petaFLOP/s", fontsize=12)
    plt.grid(True, alpha=0.5, linestyle='--')

    return preserve_computational_artifact("computational_universe_throughput_scaling.png")


def visualize_node_efficiency(historical_records: list[dict[str, str]]) -> Path:
    """
    "It is a very non-trivial thing to deal with the coordination between those different places where computation is going on."
    We test if the per-device execution rate remains strong despite the growing coordination overhead in our computational biology.
    """
    complexity_parameters = [
        distill_foundational_value(record["Number of parameters (billion)"])
        for record in historical_records
    ]

    node_throughput = [
        distill_foundational_value(record["Achieved teraFLOP/s per GPU"])
        for record in historical_records
    ]

    theoretical_limits = [
        distill_foundational_value(record["Percentage of theoretical peak FLOP/s"])
        for record in historical_records
    ]

    fig, primary_view = plt.subplots(figsize=(12, 8))

    primary_view.plot(
        complexity_parameters,
        node_throughput,
        marker="o",
        markersize=10,
        linewidth=3,
        label="Achieved teraFLOP/s per Node",
        alpha=0.85
    )

    primary_view.set_xlabel("System Complexity (billions of parameters)", fontsize=12)
    primary_view.set_ylabel("Achieved teraFLOP/s per Node", fontsize=12)
    primary_view.grid(True, alpha=0.5, linestyle='--')

    secondary_view = primary_view.twinx()

    secondary_view.plot(
        complexity_parameters,
        theoretical_limits,
        marker="s",
        markersize=10,
        linestyle="--",
        linewidth=3,
        label="Percentage of Theoretical Peak",
        color='#348ABD',
        alpha=0.85
    )

    secondary_view.set_ylabel("Theoretical Peak Percentage", fontsize=12)

    lines_1, labels_1 = primary_view.get_legend_handles_labels()
    lines_2, labels_2 = secondary_view.get_legend_handles_labels()

    primary_view.legend(
        lines_1 + lines_2,
        labels_1 + labels_2,
        loc="upper right",
        fontsize=11,
        frameon=True,
        shadow=True
    )

    plt.title("Node Efficiency vs. Complexity in the Computational Framework", fontsize=16, fontweight='bold', pad=15)

    return preserve_computational_artifact("node_efficiency_vs_complexity.png")


def visualize_architectural_parallelism(historical_records: list[dict[str, str]]) -> Path:
    """
    "You have to collectively decide to move the whole of yourself."
    This explores how the system coordinates its tensor and pipeline parallelism, much like the central brain coordinating limbs.
    """
    complexity_parameters = [
        distill_foundational_value(record["Number of parameters (billion)"])
        for record in historical_records
    ]

    tensor_splits = [
        distill_foundational_value(record["Tensor model-parallel size"])
        for record in historical_records
    ]

    pipeline_splits = [
        distill_foundational_value(record["Pipeline model-parallel size"])
        for record in historical_records
    ]

    plt.figure(figsize=(12, 8))

    plt.plot(
        complexity_parameters,
        tensor_splits,
        marker="o",
        markersize=10,
        linewidth=3,
        label="Tensor Parallelism",
        alpha=0.85
    )

    plt.plot(
        complexity_parameters,
        pipeline_splits,
        marker="s",
        markersize=10,
        linewidth=3,
        label="Pipeline Parallelism",
        alpha=0.85
    )

    plt.title("Architectural Coordination: Parallelism Topologies", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("System Complexity (billions of parameters)", fontsize=12)
    plt.ylabel("Degree of Parallelism", fontsize=12)
    plt.grid(True, alpha=0.5, linestyle='--')
    plt.legend(loc="upper left", fontsize=11, frameon=True, shadow=True)

    return preserve_computational_artifact("architectural_parallelism_topologies.png")


def visualize_structural_evolution(historical_records: list[dict[str, str]]) -> Path:
    """
    "Evolution of scientific ideas is constrained by the representational systems."
    Graphing the structural and representational growth of the computational models.
    """
    complexity_parameters = [
        distill_foundational_value(record["Number of parameters (billion)"])
        for record in historical_records
    ]

    attention_mechanisms = [
        distill_foundational_value(record["Attention heads"])
        for record in historical_records
    ]

    internal_dimensions = [
        distill_foundational_value(record["Hidden size"])
        for record in historical_records
    ]

    structural_depth = [
        distill_foundational_value(record["Number of layers"])
        for record in historical_records
    ]

    fig, primary_view = plt.subplots(figsize=(12, 8))

    primary_view.plot(
        complexity_parameters,
        internal_dimensions,
        marker="o",
        markersize=10,
        linewidth=3,
        label="Internal Dimension",
        alpha=0.85
    )

    primary_view.set_xlabel("System Complexity (billions of parameters)", fontsize=12)
    primary_view.set_ylabel("Internal Dimension Size", fontsize=12)
    primary_view.grid(True, alpha=0.5, linestyle='--')

    secondary_view = primary_view.twinx()

    secondary_view.plot(
        complexity_parameters,
        attention_mechanisms,
        marker="s",
        markersize=10,
        linestyle="--",
        linewidth=3,
        label="Attention Mechanisms",
        color='#348ABD',
        alpha=0.85
    )

    secondary_view.plot(
        complexity_parameters,
        structural_depth,
        marker="^",
        markersize=10,
        linestyle=":",
        linewidth=3,
        label="Structural Depth",
        color='#988ED5',
        alpha=0.85
    )

    secondary_view.set_ylabel("Count (Mechanisms / Depth)", fontsize=12)

    lines_1, labels_1 = primary_view.get_legend_handles_labels()
    lines_2, labels_2 = secondary_view.get_legend_handles_labels()

    primary_view.legend(
        lines_1 + lines_2,
        labels_1 + labels_2,
        loc="upper left",
        fontsize=11,
        frameon=True,
        shadow=True
    )

    plt.title("Evolution of Representational Structure", fontsize=16, fontweight='bold', pad=15)

    return preserve_computational_artifact("evolution_of_representational_structure.png")


def bifurcate_by_methodology(
    historical_records: list[dict[str, str]],
) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """
    "Sometimes the herd has it right, but sometimes... people are just blindly saying 'do this'."
    We separate the records based on their fundamental methodological approach to find the underlying truth.
    """
    zero_methodology = []
    ptd_methodology = []

    for record in historical_records:
        approach = record["Scheme"].strip().lower()

        if "zero" in approach:
            zero_methodology.append(record)
        elif "ptd" in approach:
            ptd_methodology.append(record)

    return zero_methodology, ptd_methodology


def synthesize_methodology_label(record: dict[str, str]) -> str:
    """
    "It really helps when you have a name for a product or a thing you're building... it helps people understand what they're doing."
    We synthesize a clear aspirational label for each configuration.
    """
    complexity = distill_foundational_value(record["Number of parameters (billion)"])
    nodes = distill_foundational_value(record["Number of GPUs"])
    microbatch = distill_foundational_value(record["Microbatch size"])

    return (
        f"{complexity:g}B | "
        f"{int(nodes)} Nodes | "
        f"μB={int(microbatch)}"
    )


def visualize_temporal_cost(historical_records: list[dict[str, str]]) -> Path:
    """
    "At one time hard to do and then became easy to do... time scales for that happening are significantly longer."
    Comparing the temporal cost of the two competing methodologies.
    """
    zero_methodology, ptd_methodology = bifurcate_by_methodology(historical_records)

    unified_records = zero_methodology + ptd_methodology

    semantic_labels = [
        synthesize_methodology_label(record)
        for record in unified_records
    ]

    temporal_costs = [
        distill_foundational_value(record["Training time for 300B tokens (days)"])
        for record in unified_records
    ]

    spatial_positions = list(range(len(unified_records)))

    plt.figure(figsize=(15, 9))

    bars = plt.bar(
        spatial_positions,
        temporal_costs,
        color='#348ABD',
        edgecolor='black',
        linewidth=1.5,
        alpha=0.85
    )

    for bar, record in zip(bars, unified_records):
        if "PTD" in record["Scheme"]:
            bar.set_hatch("//")
            bar.set_color('#E24A33')
            bar.set_edgecolor('black')

    plt.title("Temporal Cost Comparison: ZeRO-3 vs PTD Methodology", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Methodological Configuration", fontsize=12)
    plt.ylabel("Temporal Cost (Days)", fontsize=12)
    plt.xticks(
        spatial_positions,
        semantic_labels,
        rotation=45,
        ha="right",
        fontsize=10
    )
    plt.grid(True, axis="y", alpha=0.5, linestyle='--')

    zero_legend = plt.Rectangle((0, 0), 1, 1, facecolor='#348ABD', edgecolor='black', label="ZeRO-3 (Without Structural Parallelism)")
    ptd_legend = plt.Rectangle((0, 0), 1, 1, facecolor='#E24A33', hatch="//", edgecolor='black', label="PTD Parallelism (Centralized Coordination)")

    plt.legend(handles=[zero_legend, ptd_legend], loc="upper left", fontsize=11, frameon=True, shadow=True)

    return preserve_computational_artifact("temporal_cost_zero_vs_ptd.png")


def visualize_methodology_throughput(historical_records: list[dict[str, str]]) -> Path:
    """
    "A layer of intermediation... makes certain things more efficient."
    Graphing the raw computational throughput differences to see around more corners.
    """
    zero_methodology, ptd_methodology = bifurcate_by_methodology(historical_records)

    unified_records = zero_methodology + ptd_methodology

    semantic_labels = [
        synthesize_methodology_label(record)
        for record in unified_records
    ]

    computational_rates = [
        distill_foundational_value(record["Achieved teraFLOP/s per GPU"])
        for record in unified_records
    ]

    spatial_positions = list(range(len(unified_records)))

    plt.figure(figsize=(15, 9))

    bars = plt.bar(
        spatial_positions,
        computational_rates,
        color='#348ABD',
        edgecolor='black',
        linewidth=1.5,
        alpha=0.85
    )

    for bar, record in zip(bars, unified_records):
        if "PTD" in record["Scheme"]:
            bar.set_hatch("\\\\")
            bar.set_color('#E24A33')
            bar.set_edgecolor('black')

    plt.title("Computational Efficiency: ZeRO-3 vs PTD Methodology", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Methodological Configuration", fontsize=12)
    plt.ylabel("Achieved teraFLOP/s per Node", fontsize=12)
    plt.xticks(
        spatial_positions,
        semantic_labels,
        rotation=45,
        ha="right",
        fontsize=10
    )
    plt.grid(True, axis="y", alpha=0.5, linestyle='--')

    zero_legend = plt.Rectangle((0, 0), 1, 1, facecolor='#348ABD', edgecolor='black', label="ZeRO-3 (Without Structural Parallelism)")
    ptd_legend = plt.Rectangle((0, 0), 1, 1, facecolor='#E24A33', hatch="\\\\", edgecolor='black', label="PTD Parallelism (Centralized Coordination)")

    plt.legend(handles=[zero_legend, ptd_legend], loc="upper right", fontsize=11, frameon=True, shadow=True)

    return preserve_computational_artifact("methodology_throughput_comparison.png")


def visualize_computational_frontier(historical_records: list[dict[str, str]]) -> Path:
    """
    Scatter plot mapping the boundary of computational irreducibility.

    "These things which were just assumed turned out not to be true."
    By mapping the frontier, we challenge old assumptions about the limits of scaling.
    """
    plt.figure(figsize=(12, 8))

    for record in historical_records:
        approach = record["Scheme"]
        complexity = distill_foundational_value(record["Number of parameters (billion)"])
        nodes = distill_foundational_value(record["Number of GPUs"])
        throughput = distill_foundational_value(record["Achieved teraFLOP/s per GPU"])
        temporal_cost = distill_foundational_value(record["Training time for 300B tokens (days)"])

        if "PTD" in approach:
            marker = "s"
            color = '#E24A33'
        else:
            marker = "o"
            color = '#348ABD'

        plt.scatter(
            throughput,
            temporal_cost,
            marker=marker,
            color=color,
            s=150,
            edgecolor='black',
            linewidth=1.5,
            alpha=0.85,
        )

        plt.annotate(
            f"{complexity:g}B / {int(nodes)} Nodes",
            xy=(throughput, temporal_cost),
            xytext=(10, -5),
            textcoords="offset points",
            fontsize=9,
            fontweight='bold'
        )

    zero_handle = plt.Line2D([], [], marker="o", color='w', markerfacecolor='#348ABD', markeredgecolor='black', markersize=12, label="ZeRO-3 Approach")
    ptd_handle = plt.Line2D([], [], marker="s", color='w', markerfacecolor='#E24A33', markeredgecolor='black', markersize=12, label="PTD Methodology")

    plt.title("The Edge of Computational Irreducibility: Throughput vs Temporal Cost", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Achieved teraFLOP/s per Node", fontsize=12)
    plt.ylabel("Temporal Cost (Days)", fontsize=12)
    plt.grid(True, alpha=0.5, linestyle='--')
    plt.legend(handles=[zero_handle, ptd_handle], loc="upper right", fontsize=11, frameon=True, shadow=True)

    return preserve_computational_artifact("computational_frontier_exploration.png")


def main() -> None:
    """
    "A layer of intermediation by AIs is coming to lots of kinds of business."
    This function orchestrates the automated exploration of our historical computational records.
    """
    print("=" * 80)
    print("Computational Universe Explorer: Megatron-LM Artifact Generator")
    print("=" * 80)

    scaling_records = ingest_historical_computations(WEAK_SCALING_CSV)
    methodology_records = ingest_historical_computations(PTD_VS_ZERO3_CSV)

    generated_artifacts = [
        visualize_computational_scaling(scaling_records),
        visualize_node_efficiency(scaling_records),
        visualize_architectural_parallelism(scaling_records),
        visualize_structural_evolution(scaling_records),
        visualize_temporal_cost(methodology_records),
        visualize_methodology_throughput(methodology_records),
        visualize_computational_frontier(methodology_records),
    ]

    print("\nSuccessfully crystallized the following computational artifacts:")

    for artifact in generated_artifacts:
        print(f"  - {artifact}")

    print("\nExploration complete.")


if __name__ == "__main__":
    main()