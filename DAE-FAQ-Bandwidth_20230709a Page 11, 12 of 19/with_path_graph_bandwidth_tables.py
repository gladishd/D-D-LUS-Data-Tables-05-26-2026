#!/usr/bin/env python3
"""
Computational Bandwidth Explorer

The ability to generate data to do experiments, computational or otherwise, far outstrips
the ability to understand what's going on. Visualizing them helps make those thoughts
more concrete so we can build on them in a more effective way.

Place this script in the same immediate computational space as:
    page_11_cellular_fabric_clos_bandwidth_comparison.csv
    page_12_clos_functional_bandwidth.csv

Outputs preserved computational artifacts into:
    computational_artifacts/
"""

from pathlib import Path

import pandas as pd

import matplotlib
# We operate in a headless state, crystallizing artifacts directly to disk
matplotlib.use("Agg")

import matplotlib.pyplot as plt

# ============================================================================
# REPRESENTATIONAL SYSTEM CONFIGURATION
# ============================================================================

# Evolution of scientific ideas is constrained by the representational systems.
# We elevate our visual aesthetics to make the underlying structural truths more obvious.
plt.style.use('ggplot')
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['axes.prop_cycle'] = plt.cycler(
    color=['#348ABD', '#E24A33', '#988ED5', '#777777', '#FBC15E', '#8EBA42', '#FFB5B8']
)

# ============================================================================
# TOPOLOGICAL PATH CONFIGURATION
# ============================================================================

SCRIPT_DIR = Path(__file__).parent.resolve()

PAGE_11_RECORD = SCRIPT_DIR / "page_11_cellular_fabric_clos_bandwidth_comparison.csv"
PAGE_12_RECORD = SCRIPT_DIR / "page_12_clos_functional_bandwidth.csv"

# We are used to the idea that there are solid objects where they kind of just sit there.
# This directory will house our solid, unchanging visual artifacts.
ARTIFACT_DIR = SCRIPT_DIR / "computational_artifacts"
ARTIFACT_DIR.mkdir(exist_ok=True)


# ============================================================================
# SHARED INGESTION / ABSTRACTION LOGIC
# ============================================================================

def ingest_structural_record(csv_path: Path) -> pd.DataFrame:
    """Load a historical record from the computational universe."""
    if not csv_path.exists():
        raise FileNotFoundError(
            f"Could not find {csv_path.name}. "
            f"Ensure it resides in the same folder as this script: {SCRIPT_DIR}"
        )

    return pd.read_csv(csv_path)


def verbalize_computational_state(name: str, state_df: pd.DataFrame) -> None:
    """
    Verbalizing these underlying statistics sort of helps me make those thoughts
    more concrete so I can build on them in a more effective way.
    """
    print("\n" + "=" * 80)
    print(f"CRYSTALLIZING DATASET: {name}")
    print("=" * 80)

    print("Dimensional Shape:", state_df.shape)
    print("Abstract Metrics:", state_df.columns.tolist())

    print("\nInitial foundational rows:")
    print(state_df.head())

    print("\nSummary statistics of the space:")
    print(state_df.describe(include="all"))

    print("\nMissing structural values:")
    print(state_df.isnull().sum())


def abstract_practical_measurements(state_df: pd.DataFrame, dimensions: list[str]) -> pd.DataFrame:
    """
    Data is often couched in very practical terms, containing human-readable artifacts.
    We must strip away these practicalities to view the numerical values abstractly.
    """
    abstracted_state = state_df.copy()

    for dimension in dimensions:
        abstracted_state[dimension] = pd.to_numeric(
            abstracted_state[dimension],
            errors="coerce",
        )

    return abstracted_state


def synthesize_semantic_label(dimension_name: str) -> str:
    """Convert machine-readable structural metrics into meaningful semantic labels."""
    semantic_mappings = {
        "total_cellular_fabric_bw_tbits": "Cellular Fabric Topology",
        "clos_2_slice_bw_tbits_2_port_servers": "Clos: 2-Slice / 2-Port Servers",
        "clos_4_slice_bw_tbits_4_port_servers": "Clos: 4-Slice / 4-Port Servers",
        "clos_8_slice_bw_tbits_8_port_servers": "Clos: 8-Slice / 8-Port Servers",
        "server_to_tor_bw_slice_1_tbits": "Server-to-ToR Slice 1",
        "server_to_tor_bw_slice_2_tbits": "Server-to-ToR Slice 2",
        "server_to_tor_bw_slice_3_tbits": "Server-to-ToR Slice 3",
        "server_to_tor_bw_slice_4_tbits": "Server-to-ToR Slice 4",
        "total_functional_link_bw_gbits": "Total Functional Link Bandwidth",
    }

    return semantic_mappings.get(
        dimension_name,
        dimension_name.replace("_", " ").title(),
    )


# ============================================================================
# VISUALIZATION LOGIC
# ============================================================================

def preserve_continuous_visual_artifact(
    state_df: pd.DataFrame,
    x_dimension: str,
    y_dimensions: list[str],
    title: str,
    x_label: str,
    y_label: str,
    output_filename: str,
) -> Path:
    """
    How do you put sort of things that are described in different ways... how do you
    arrange them in a kind of space? We use a continuous line plot for this space.
    """
    artifact_path = ARTIFACT_DIR / output_filename

    plt.figure(figsize=(13, 8))

    for y_dim in y_dimensions:
        plt.plot(
            state_df[x_dimension],
            state_df[y_dim],
            marker="o",
            markersize=9,
            linewidth=2.5,
            alpha=0.85,
            label=synthesize_semantic_label(y_dim),
        )

    plt.title(title, fontsize=16, fontweight='bold', pad=15)
    plt.xlabel(x_label, fontsize=12)
    plt.ylabel(y_label, fontsize=12)
    plt.grid(True, alpha=0.4, linestyle='--')
    plt.legend(loc="upper left", frameon=True, shadow=True)
    plt.tight_layout()

    plt.savefig(artifact_path, dpi=300, facecolor='w', edgecolor='w', bbox_inches="tight")
    plt.close()

    print(f"Preserved continuous artifact: {artifact_path}")
    return artifact_path


def preserve_discrete_visual_artifact(
    state_df: pd.DataFrame,
    x_dimension: str,
    y_dimensions: list[str],
    title: str,
    x_label: str,
    y_label: str,
    output_filename: str,
) -> Path:
    """Create and save a grouped bar plot for discrete computational states."""
    artifact_path = ARTIFACT_DIR / output_filename

    plot_state = state_df[[x_dimension] + y_dimensions].copy()
    plot_state = plot_state.dropna(subset=[x_dimension])
    plot_state = plot_state.set_index(x_dimension)

    ax = plot_state.plot(
        kind="bar",
        figsize=(15, 8),
        width=0.85,
        edgecolor='black',
        linewidth=1.2,
        alpha=0.9
    )

    ax.set_title(title, fontsize=16, fontweight='bold', pad=15)
    ax.set_xlabel(x_label, fontsize=12)
    ax.set_ylabel(y_label, fontsize=12)
    ax.grid(True, axis="y", alpha=0.4, linestyle='--')
    plt.xticks(rotation=0)

    handles, labels = ax.get_legend_handles_labels()
    ax.legend(
        handles,
        [synthesize_semantic_label(label) for label in labels],
        title="Structural Topology",
        loc="upper left",
        frameon=True,
        shadow=True
    )

    plt.tight_layout()
    plt.savefig(artifact_path, dpi=300, facecolor='w', edgecolor='w', bbox_inches="tight")
    plt.close()

    print(f"Preserved discrete artifact: {artifact_path}")
    return artifact_path


# ============================================================================
# ARCHITECTURAL COORDINATION GRAPHING
# ============================================================================

def visualize_architectural_coordination_page_11() -> None:
    """
    It is a very non-trivial thing to deal with the coordination between those
    different places where computation is going on. Here we compare the total
    Cellular Fabric bandwidth against various Clos topologies.
    """
    computational_state = ingest_structural_record(PAGE_11_RECORD)

    numeric_dimensions = [
        "servers_per_rack_n",
        "racks_per_row_m",
        "total_servers_n_times_m",
        "fraction_packets_functional",
        "total_cellular_fabric_bw_tbits",
        "clos_2_slice_bw_tbits_2_port_servers",
        "clos_4_slice_bw_tbits_4_port_servers",
        "clos_8_slice_bw_tbits_8_port_servers",
    ]

    computational_state = abstract_practical_measurements(computational_state, numeric_dimensions)

    verbalize_computational_state(PAGE_11_RECORD.name, computational_state)

    target_dimensions = [
        "total_cellular_fabric_bw_tbits",
        "clos_2_slice_bw_tbits_2_port_servers",
        "clos_4_slice_bw_tbits_4_port_servers",
        "clos_8_slice_bw_tbits_8_port_servers",
    ]

    clean_state = computational_state.dropna(
        subset=[
            "servers_per_rack_n",
            "total_cellular_fabric_bw_tbits",
        ]
    )

    preserve_continuous_visual_artifact(
        state_df=clean_state,
        x_dimension="servers_per_rack_n",
        y_dimensions=target_dimensions,
        title="Architectural Coordination: Cellular Fabric vs. Clos Bandwidth",
        x_label="System Complexity (Servers per Rack)",
        y_label="Aggregate Bandwidth (Tbit/s)",
        output_filename="page_11_cellular_vs_clos_continuous.png",
    )

    preserve_discrete_visual_artifact(
        state_df=clean_state,
        x_dimension="servers_per_rack_n",
        y_dimensions=target_dimensions,
        title="Discrete States: Cellular Fabric vs. Clos Bandwidth",
        x_label="System Complexity (Servers per Rack)",
        y_label="Aggregate Bandwidth (Tbit/s)",
        output_filename="page_11_cellular_vs_clos_discrete.png",
    )


# ============================================================================
# FUNCTIONAL SPACE GRAPHING
# ============================================================================

def visualize_functional_space_page_12() -> None:
    """
    This table compares Clos functional bandwidth by server-to-ToR slice count.
    We drop the final note row as its abstracted metrics map to NaN.
    """
    computational_state = ingest_structural_record(PAGE_12_RECORD)

    numeric_dimensions = [
        "servers_per_rack_n",
        "racks_per_row_m",
        "total_servers_n_times_m",
        "functional_links_m_tors",
        "total_functional_link_bw_gbits",
        "server_to_tor_bw_slice_1_tbits",
        "server_to_tor_bw_slice_2_tbits",
        "server_to_tor_bw_slice_3_tbits",
        "server_to_tor_bw_slice_4_tbits",
    ]

    computational_state = abstract_practical_measurements(computational_state, numeric_dimensions)

    verbalize_computational_state(PAGE_12_RECORD.name, computational_state)

    slice_dimensions = [
        "server_to_tor_bw_slice_1_tbits",
        "server_to_tor_bw_slice_2_tbits",
        "server_to_tor_bw_slice_3_tbits",
        "server_to_tor_bw_slice_4_tbits",
    ]

    clean_state = computational_state.dropna(
        subset=[
            "servers_per_rack_n",
            "server_to_tor_bw_slice_1_tbits",
        ]
    )

    preserve_continuous_visual_artifact(
        state_df=clean_state,
        x_dimension="servers_per_rack_n",
        y_dimensions=slice_dimensions,
        title="Functional Space: Clos Bandwidth by Slice Topology",
        x_label="System Complexity (Servers per Rack)",
        y_label="Server-to-ToR Bandwidth (Tbit/s)",
        output_filename="page_12_clos_slice_bandwidth_continuous.png",
    )

    preserve_discrete_visual_artifact(
        state_df=clean_state,
        x_dimension="servers_per_rack_n",
        y_dimensions=slice_dimensions,
        title="Discrete States: Clos Bandwidth by Slice Topology",
        x_label="System Complexity (Servers per Rack)",
        y_label="Server-to-ToR Bandwidth (Tbit/s)",
        output_filename="page_12_clos_slice_bandwidth_discrete.png",
    )

    preserve_continuous_visual_artifact(
        state_df=clean_state,
        x_dimension="servers_per_rack_n",
        y_dimensions=["total_functional_link_bw_gbits"],
        title="Aggregate Energy: Total Functional Link Bandwidth",
        x_label="System Complexity (Servers per Rack)",
        y_label="Total Functional Link Bandwidth (Gbit/s)",
        output_filename="page_12_total_functional_link_bandwidth.png",
    )


# ============================================================================
# MAIN ORCHESTRATION
# ============================================================================

def main() -> None:
    """Run the complete exploration pipeline."""
    print("\n" + "=" * 80)
    print("Computational Universe Explorer: Bandwidth Architecture Generator")
    print("=" * 80)
    print(f"Operating space: {SCRIPT_DIR}")
    print(f"Artifact preservation space: {ARTIFACT_DIR}")

    visualize_architectural_coordination_page_11()
    visualize_functional_space_page_12()

    print("\n" + "=" * 80)
    print("Exploration complete. All thoughts crystallized successfully.")
    print(f"Solid artifacts housed in: {ARTIFACT_DIR}")
    print("=" * 80)


if __name__ == "__main__":
    main()