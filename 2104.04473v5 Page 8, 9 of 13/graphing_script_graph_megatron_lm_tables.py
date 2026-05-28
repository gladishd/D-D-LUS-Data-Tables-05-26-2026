#!/usr/bin/env python3
"""
Megatron-LM Computational Explorer (Pandas Implementation)

The ability to generate data to do experiments, computational or otherwise, far outstrips
the ability to understand what's going on. Visualizing them helps make those thoughts
more concrete so we can build on them in a more effective way.

Place this file in the same folder as:
    megatron_lm_page_8_table_1_weak_scaling_throughput.csv
    megatron_lm_page_9_table_2_ptd_vs_zero3.csv

Output:
    computational_artifacts/
"""

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

SCRIPT_DIR = Path(__file__).resolve().parent

WEAK_SCALING_DATASET = (
    SCRIPT_DIR
    / "megatron_lm_page_8_table_1_weak_scaling_throughput.csv"
)

PTD_VS_ZERO3_DATASET = (
    SCRIPT_DIR
    / "megatron_lm_page_9_table_2_ptd_vs_zero3.csv"
)

# We store these visual representations as solid computational artifacts.
ARTIFACT_DIR = SCRIPT_DIR / "computational_artifacts"

# Evolve the representational system to make the visual patterns more obvious and beautiful.
plt.style.use('ggplot')
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['axes.prop_cycle'] = plt.cycler(
    color=['#348ABD', '#E24A33', '#988ED5', '#777777', '#FBC15E', '#8EBA42', '#FFB5B8']
)


def ensure_artifact_directory() -> None:
    """
    Ensure the space for our historical records exists.
    """
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)


def extract_abstract_values(series: pd.Series) -> pd.Series:
    """
    Data is often couched in very practical terms, containing human-readable artifacts
    like "44%" or "2560*". We must strip away these practicalities to view the numerical
    values abstractly.
    """
    return pd.to_numeric(
        series.astype(str)
        .str.replace("%", "", regex=False)
        .str.replace("*", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip(),
        errors="coerce",
    )


def ingest_scaling_history() -> pd.DataFrame:
    """
    Ingest the historical records of the system's structural scaling.
    """
    computational_data = pd.read_csv(WEAK_SCALING_DATASET)

    numeric_dimensions = [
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

    for dimension in numeric_dimensions:
        computational_data[dimension] = extract_abstract_values(computational_data[dimension])

    print("\nComputational Universe: Structural Scaling Records")
    print("-" * 72)
    print("Dimensional Shape:", computational_data.shape)
    print("Abstract Metrics:", computational_data.columns.tolist())
    print(computational_data.head())
    print("\nSummary Statistics of the Space:")
    print(computational_data.describe())

    return computational_data


def ingest_methodology_history() -> pd.DataFrame:
    """
    Ingest the historical records comparing structural paradigms (PTD vs ZeRO-3).
    """
    computational_data = pd.read_csv(PTD_VS_ZERO3_DATASET)

    numeric_dimensions = [
        "Number of parameters (billion)",
        "Model-parallel size",
        "Batch size",
        "Number of GPUs",
        "Microbatch size",
        "Achieved teraFLOP/s per GPU",
        "Training time for 300B tokens (days)",
    ]

    for dimension in numeric_dimensions:
        computational_data[dimension] = extract_abstract_values(computational_data[dimension])

    print("\nMethodological Space: PTD vs ZeRO-3")
    print("-" * 72)
    print("Dimensional Shape:", computational_data.shape)
    print("Abstract Metrics:", computational_data.columns.tolist())
    print(computational_data.head())
    print("\nSummary Statistics of the Space:")
    print(computational_data.describe())

    return computational_data


def preserve_visual_artifact(filename: str) -> None:
    """
    Solidify the active matplotlib figure into an archival artifact.
    """
    artifact_path = ARTIFACT_DIR / filename
    plt.tight_layout()
    plt.savefig(artifact_path, dpi=300, bbox_inches="tight", facecolor='w', edgecolor='w')
    plt.close()
    print(f"Preserved Artifact: {artifact_path}")


def visualize_aggregate_computational_power(data: pd.DataFrame) -> None:
    """
    This ensures that as the system scales up, the underlying engine keeps on
    running and producing power linearly, without hitting a structural bottleneck.
    """
    plt.figure(figsize=(12, 8))

    plt.plot(
        data["Number of GPUs"],
        data["Achieved aggregate petaFLOP/s"],
        marker="o",
        markersize=10,
        linewidth=3,
        alpha=0.85,
    )

    for _, state in data.iterrows():
        plt.annotate(
            f'{state["Number of parameters (billion)"]:g}B',
            xy=(
                state["Number of GPUs"],
                state["Achieved aggregate petaFLOP/s"],
            ),
            xytext=(8, 8),
            textcoords="offset points",
            fontsize=10,
            fontweight='bold',
        )

    plt.title("Evolution of Scale: Aggregate Computational Power", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Number of Computational Nodes (GPUs)", fontsize=12)
    plt.ylabel("Achieved Aggregate petaFLOP/s", fontsize=12)
    plt.grid(True, alpha=0.5, linestyle='--')

    preserve_visual_artifact("weak_scaling_aggregate_petaflops_vs_gpus.png")


def visualize_per_node_efficiency(data: pd.DataFrame) -> None:
    """
    We map the theoretical limits against the achieved reality to see if the
    individual nodes drop into a lower energy state of efficiency as the system grows.
    """
    fig, ax_primary = plt.subplots(figsize=(12, 8))

    ax_primary.plot(
        data["Number of parameters (billion)"],
        data["Achieved teraFLOP/s per GPU"],
        marker="o",
        markersize=10,
        linewidth=3,
        label="Achieved teraFLOP/s per Node",
        alpha=0.85,
    )

    ax_primary.set_xlabel("System Complexity (billions of parameters)", fontsize=12)
    ax_primary.set_ylabel("Achieved teraFLOP/s per Node", fontsize=12)
    ax_primary.grid(True, alpha=0.5, linestyle='--')

    ax_secondary = ax_primary.twinx()

    ax_secondary.plot(
        data["Number of parameters (billion)"],
        data["Percentage of theoretical peak FLOP/s"],
        marker="s",
        markersize=10,
        linestyle="--",
        linewidth=3,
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

    plt.title("System Complexity vs Per-Node Efficiency", fontsize=16, fontweight='bold', pad=15)

    preserve_visual_artifact("weak_scaling_per_gpu_throughput_and_efficiency.png")


def visualize_parallelism_topology(data: pd.DataFrame) -> None:
    """
    A representation of how the system coordinates its tensor and pipeline
    parallelism—the internal structural distribution of the model.
    """
    plt.figure(figsize=(12, 8))

    plt.plot(
        data["Number of parameters (billion)"],
        data["Tensor model-parallel size"],
        marker="o",
        markersize=10,
        linewidth=3,
        label="Tensor parallel size",
        alpha=0.85,
    )

    plt.plot(
        data["Number of parameters (billion)"],
        data["Pipeline model-parallel size"],
        marker="s",
        markersize=10,
        linewidth=3,
        label="Pipeline parallel size",
        alpha=0.85,
    )

    plt.title("Architectural Topology: Parallelism Constraints", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("System Complexity (billions of parameters)", fontsize=12)
    plt.ylabel("Degree of Parallelism", fontsize=12)
    plt.grid(True, alpha=0.5, linestyle='--')
    plt.legend(loc="upper left", frameon=True, shadow=True)

    preserve_visual_artifact("weak_scaling_parallelism_configuration.png")


def visualize_structural_evolution(data: pd.DataFrame) -> None:
    """
    Evolution of scientific ideas is constrained by the representational systems.
    Here we plot the growth of the internal structural representations.
    """
    fig, ax_primary = plt.subplots(figsize=(12, 8))

    ax_primary.plot(
        data["Number of parameters (billion)"],
        data["Hidden size"],
        marker="o",
        markersize=10,
        linewidth=3,
        label="Internal Dimension (Hidden size)",
        alpha=0.85,
    )

    ax_primary.set_xlabel("System Complexity (billions of parameters)", fontsize=12)
    ax_primary.set_ylabel("Internal Dimension", fontsize=12)
    ax_primary.grid(True, alpha=0.5, linestyle='--')

    ax_secondary = ax_primary.twinx()

    ax_secondary.plot(
        data["Number of parameters (billion)"],
        data["Attention heads"],
        marker="s",
        markersize=10,
        linestyle="--",
        linewidth=3,
        label="Attention Mechanisms",
        color="#E24A33",
        alpha=0.85,
    )

    ax_secondary.plot(
        data["Number of parameters (billion)"],
        data["Number of layers"],
        marker="^",
        markersize=10,
        linestyle=":",
        linewidth=3,
        label="Structural Depth (Layers)",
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

    plt.title("Evolution of Representational Structure", fontsize=16, fontweight='bold', pad=15)

    preserve_visual_artifact("weak_scaling_architecture_growth.png")


def synthesize_semantic_label(state: pd.Series) -> str:
    """
    Build abstract conceptual labels to identify points in the methodological space.
    """
    complexity = state["Number of parameters (billion)"]
    nodes = int(state["Number of GPUs"])
    microbatch = int(state["Microbatch size"])

    return f"{complexity:g}B | {nodes} Nodes | μB={microbatch}"


def visualize_temporal_cost_comparison(data: pd.DataFrame) -> None:
    """
    Compare the temporal cost of methodologies. Some approaches that at one time
    were assumed to be computationally efficient turned out to be false when
    scaled to this degree.
    """
    ordered_states = data.sort_values(
        by=[
            "Scheme",
            "Number of parameters (billion)",
            "Number of GPUs",
        ]
    ).copy()

    ordered_states["Semantic Label"] = ordered_states.apply(
        synthesize_semantic_label,
        axis=1,
    )

    spatial_positions = range(len(ordered_states))

    plt.figure(figsize=(15, 9))

    bars = plt.bar(
        spatial_positions,
        ordered_states["Training time for 300B tokens (days)"],
        edgecolor='black',
        linewidth=1.5,
        alpha=0.9
    )

    for bar, scheme in zip(bars, ordered_states["Scheme"]):
        if "PTD" in scheme:
            bar.set_hatch("//")
            bar.set_color("#E24A33")
            bar.set_edgecolor("black")
        else:
            bar.set_color("#348ABD")
            bar.set_edgecolor("black")

    plt.title("Temporal Cost Comparison: ZeRO-3 vs PTD Methodology", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Methodological Configuration", fontsize=12)
    plt.ylabel("Temporal Cost for 300B Tokens (days)", fontsize=12)
    plt.xticks(
        ticks=list(spatial_positions),
        labels=ordered_states["Semantic Label"],
        rotation=45,
        ha="right",
        fontsize=10,
    )
    plt.grid(True, axis="y", alpha=0.5, linestyle='--')

    zero3_legend = plt.Rectangle((0, 0), 1, 1, facecolor="#348ABD", edgecolor="black", label="ZeRO-3 Approach")
    ptd_legend = plt.Rectangle((0, 0), 1, 1, facecolor="#E24A33", hatch="//", edgecolor="black", label="PTD Methodology")

    plt.legend(handles=[zero3_legend, ptd_legend], loc="upper left", frameon=True, shadow=True)

    preserve_visual_artifact("ptd_vs_zero3_training_time_days.png")


def visualize_methodology_throughput(data: pd.DataFrame) -> None:
    """
    A layer of intermediation makes certain things more efficient. Here we
    visualize the raw throughput differences between the structural paradigms.
    """
    ordered_states = data.sort_values(
        by=[
            "Scheme",
            "Number of parameters (billion)",
            "Number of GPUs",
        ]
    ).copy()

    ordered_states["Semantic Label"] = ordered_states.apply(
        synthesize_semantic_label,
        axis=1,
    )

    spatial_positions = range(len(ordered_states))

    plt.figure(figsize=(15, 9))

    bars = plt.bar(
        spatial_positions,
        ordered_states["Achieved teraFLOP/s per GPU"],
        edgecolor='black',
        linewidth=1.5,
        alpha=0.9
    )

    for bar, scheme in zip(bars, ordered_states["Scheme"]):
        if "PTD" in scheme:
            bar.set_hatch("//")
            bar.set_color("#E24A33")
            bar.set_edgecolor("black")
        else:
            bar.set_color("#348ABD")
            bar.set_edgecolor("black")

    plt.title("Computational Efficiency: ZeRO-3 vs PTD Methodology", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Methodological Configuration", fontsize=12)
    plt.ylabel("Achieved teraFLOP/s per Node", fontsize=12)
    plt.xticks(
        ticks=list(spatial_positions),
        labels=ordered_states["Semantic Label"],
        rotation=45,
        ha="right",
        fontsize=10,
    )
    plt.grid(True, axis="y", alpha=0.5, linestyle='--')

    zero3_legend = plt.Rectangle((0, 0), 1, 1, facecolor="#348ABD", edgecolor="black", label="ZeRO-3 Approach")
    ptd_legend = plt.Rectangle((0, 0), 1, 1, facecolor="#E24A33", hatch="//", edgecolor="black", label="PTD Methodology")

    plt.legend(handles=[zero3_legend, ptd_legend], loc="upper right", frameon=True, shadow=True)

    preserve_visual_artifact("ptd_vs_zero3_throughput_per_gpu.png")


def visualize_computational_frontier(data: pd.DataFrame) -> None:
    """
    When we have properties described in different ways, the question is how do you
    arrange them in a kind of space? This frontier space allows us to see which
    methodology provides the most optimal path—like a sequence of lily pads that
    can be jumped one to the next to get to the desired computational truth.
    """
    plt.figure(figsize=(12, 8))

    for _, state in data.iterrows():
        if "PTD" in state["Scheme"]:
            marker = "s"
            color = "#E24A33"
        else:
            marker = "o"
            color = "#348ABD"

        plt.scatter(
            state["Achieved teraFLOP/s per GPU"],
            state["Training time for 300B tokens (days)"],
            marker=marker,
            c=color,
            s=150,
            edgecolors='black',
            linewidths=1.5,
            alpha=0.85,
        )

        plt.annotate(
            f'{state["Number of parameters (billion)"]:g}B / '
            f'{int(state["Number of GPUs"])} Nodes',
            xy=(
                state["Achieved teraFLOP/s per GPU"],
                state["Training time for 300B tokens (days)"],
            ),
            xytext=(10, -5),
            textcoords="offset points",
            fontsize=9,
            fontweight='bold',
        )

    zero3_handle = plt.Line2D([], [], marker="o", color="w", markerfacecolor="#348ABD", markeredgecolor="black", markersize=12, label="ZeRO-3 Approach")
    ptd_handle = plt.Line2D([], [], marker="s", color="w", markerfacecolor="#E24A33", markeredgecolor="black", markersize=12, label="PTD Methodology")

    plt.title("The Edge of Computational Irreducibility: Throughput vs Temporal Cost", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Achieved teraFLOP/s per Node", fontsize=12)
    plt.ylabel("Temporal Cost for 300B Tokens (days)", fontsize=12)
    plt.grid(True, alpha=0.5, linestyle='--')
    plt.legend(handles=[zero3_handle, ptd_handle], loc="upper right", frameon=True, shadow=True)

    preserve_visual_artifact("ptd_vs_zero3_throughput_time_frontier.png")


def main() -> None:
    """
    Orchestrate the parsing of our computational history and the generation of artifacts.
    """
    ensure_artifact_directory()

    scaling_history = ingest_scaling_history()
    methodology_history = ingest_methodology_history()

    print("\nCrystallizing thoughts into visual artifacts...")
    print("-" * 72)

    visualize_aggregate_computational_power(scaling_history)
    visualize_per_node_efficiency(scaling_history)
    visualize_parallelism_topology(scaling_history)
    visualize_structural_evolution(scaling_history)

    visualize_temporal_cost_comparison(methodology_history)
    visualize_methodology_throughput(methodology_history)
    visualize_computational_frontier(methodology_history)

    print("\nExploration complete.")
    print(f"Artifacts preserved in: {ARTIFACT_DIR}")


if __name__ == "__main__":
    main()