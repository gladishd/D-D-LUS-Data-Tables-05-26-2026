#!/usr/bin/env python3
"""
Computational Artifact Explorer: Latency & Transmission Dynamics

The ability to generate data to do experiments, computational or otherwise, far outstrips
the ability to understand what's going on. Visualizing them helps make those thoughts
more concrete so we can build on them in a more effective way.

Place this script in the same immediate computational space as:
    faq_latency_page_3_cellular_fabric_latency.csv
    faq_latency_page_28_cable_propagation_delay.csv
    faq_latency_page_29_ethernet_frame_format.csv
    faq_latency_page_29_packet_transmission_times.csv

Outputs preserved computational artifacts into:
    computational_artifacts/
"""

from pathlib import Path

import pandas as pd
import matplotlib
import matplotlib.pyplot as plt

# We operate in a headless state, crystallizing artifacts directly to disk.
matplotlib.use("Agg")

# =============================================================================
# Representational System Configuration
# =============================================================================

# Evolution of scientific ideas is constrained by the representational systems.
# We elevate our visual aesthetics to make the underlying structural truths more obvious.
plt.style.use('ggplot')
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['axes.prop_cycle'] = plt.cycler(
    color=['#348ABD', '#E24A33', '#988ED5', '#777777', '#FBC15E', '#8EBA42', '#FFB5B8']
)

# =============================================================================
# Topological Path Configuration
# =============================================================================

SCRIPT_DIR = Path(__file__).parent.resolve()

# We are used to the idea that there are solid objects where they kind of just sit there.
# This directory will house our solid, unchanging visual artifacts.
ARTIFACT_DIR = SCRIPT_DIR / "computational_artifacts"
ARTIFACT_DIR.mkdir(exist_ok=True)

RECORDS = {
    "page_3": SCRIPT_DIR / "faq_latency_page_3_cellular_fabric_latency.csv",
    "page_28": SCRIPT_DIR / "faq_latency_page_28_cable_propagation_delay.csv",
    "page_29_frame": SCRIPT_DIR / "faq_latency_page_29_ethernet_frame_format.csv",
    "page_29_transmission": SCRIPT_DIR / "faq_latency_page_29_packet_transmission_times.csv",
}


# =============================================================================
# Shared Ingestion / Abstraction Logic
# =============================================================================

def ingest_structural_record(csv_path: Path) -> pd.DataFrame:
    """Load a historical record from the computational universe."""
    if not csv_path.exists():
        raise FileNotFoundError(
            f"Could not find the historical record {csv_path.name}. "
            f"Ensure it resides in our immediate computational space: {SCRIPT_DIR}"
        )
    return pd.read_csv(csv_path)


def verbalize_computational_state(name: str, state_df: pd.DataFrame) -> None:
    """
    Verbalizing these underlying statistics sort of helps me make those thoughts
    more concrete so I can build on them in a more effective way.
    """
    print("\n" + "=" * 90)
    print(f"CRYSTALLIZING DATASET: {name}")
    print("=" * 90)

    print("Dimensional Shape of the space:", state_df.shape)
    print("Abstract Metrics:", state_df.columns.tolist())

    print("\nInitial foundational rows:")
    print(state_df.head())

    print("\nSummary statistics of the representational system:")
    print(state_df.describe(include="all"))

    print("\nMissing structural values:")
    print(state_df.isnull().sum())


def abstract_practical_measurements(state_df: pd.DataFrame, dimensions: list[str]) -> pd.DataFrame:
    """
    Data is often couched in very practical terms, containing human-readable artifacts.
    We must strip away these practicalities to view the numerical values abstractly.
    """
    abstracted_df = state_df.copy()
    for dimension in dimensions:
        abstracted_df[dimension] = pd.to_numeric(abstracted_df[dimension], errors="coerce")
    return abstracted_df


def abstract_percent_measurement(state_df: pd.DataFrame, dimension: str) -> pd.DataFrame:
    """Convert percent strings such as '52.3%' into abstract numeric percent values."""
    abstracted_df = state_df.copy()
    abstracted_df[dimension] = (
        abstracted_df[dimension]
        .astype(str)
        .str.replace("%", "", regex=False)
        .replace("nan", pd.NA)
    )
    abstracted_df[dimension] = pd.to_numeric(abstracted_df[dimension], errors="coerce")
    return abstracted_df


def synthesize_semantic_label(dimension_name: str) -> str:
    """
    Convert machine-readable structural metrics into meaningful semantic labels.
    It really helps when you have a clear name for a thing you're building.
    """
    semantic_mappings = {
        "minimum_latency_ns_switches_plus_cables": "Minimum Latency",
        "average_latency_ns_switches_plus_cables": "Average Latency",
        "maximum_latency_ns_switches_plus_cables": "Maximum Latency",
        "minimum_hops_cable_length_m": "Minimum Cable Length",
        "average_hops_loglogn_cable_length_m": "Average Cable Length",
        "maximum_hops_logn_cable_length_m": "Maximum Cable Length",
        "minimum_hops_transit": "Minimum Transit Hops",
        "average_hops_transit_loglogn": "Average Transit Hops",
        "maximum_hops_transit_logn": "Maximum Transit Hops",
        "time_on_wire_25_gbps_ns": "25 Gbit/s",
        "time_on_wire_50_gbps_ns": "50 Gbit/s",
        "time_on_wire_100_gbps_ns": "100 Gbit/s",
        "time_on_wire_200_gbps_ns": "200 Gbit/s",
        "time_on_wire_400_gbps_ns": "400 Gbit/s",
        "total_bits": "Bits Before Encoding",
        "bits_after_encoding": "Bits After Encoding",
        "copper_value": "Copper",
        "fiber_value": "Fiber",
        "free_space_value": "Free Space",
    }
    return semantic_mappings.get(
        dimension_name,
        dimension_name.replace("_", " ").title(),
    )


# =============================================================================
# Visual Artifact Preservation
# =============================================================================

def preserve_continuous_visual_artifact(
    state_df: pd.DataFrame,
    x_dimension: str,
    y_dimensions: list[str],
    title: str,
    x_label: str,
    y_label: str,
    output_filename: str,
) -> None:
    """Create and save a multi-series line chart mapping continuous structural growth."""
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
    plt.legend(loc="upper left", frameon=True, shadow=True, fontsize=10)
    plt.tight_layout()

    artifact_path = ARTIFACT_DIR / output_filename
    plt.savefig(artifact_path, dpi=300, facecolor='w', edgecolor='w')
    plt.close()
    print(f"Preserved continuous artifact: {artifact_path}")


def preserve_discrete_visual_artifact(
    state_df: pd.DataFrame,
    x_dimension: str,
    y_dimensions: list[str],
    title: str,
    x_label: str,
    y_label: str,
    output_filename: str,
) -> None:
    """Create and save a grouped bar chart for discrete states of our computational system."""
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
        shadow=True,
    )

    plt.tight_layout()
    artifact_path = ARTIFACT_DIR / output_filename
    plt.savefig(artifact_path, dpi=300, facecolor='w', edgecolor='w')
    plt.close()
    print(f"Preserved discrete artifact: {artifact_path}")


def preserve_single_discrete_artifact(
    state_df: pd.DataFrame,
    x_dimension: str,
    y_dimension: str,
    title: str,
    x_label: str,
    y_label: str,
    output_filename: str,
) -> None:
    """Create and save a single-series bar plot."""
    artifact_path = ARTIFACT_DIR / output_filename
    plot_state = state_df[[x_dimension, y_dimension]].dropna().copy()

    plt.figure(figsize=(13, 8))
    plt.bar(
        plot_state[x_dimension].astype(str),
        plot_state[y_dimension],
        color="#348ABD",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    plt.title(title, fontsize=16, fontweight='bold', pad=15)
    plt.xlabel(x_label, fontsize=12)
    plt.ylabel(y_label, fontsize=12)
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')
    plt.xticks(rotation=45, ha="right", fontsize=11)
    plt.tight_layout()

    plt.savefig(artifact_path, dpi=300, facecolor='w', edgecolor='w')
    plt.close()
    print(f"Preserved discrete artifact: {artifact_path}")


# =============================================================================
# Architectural Coordination Exploration
# =============================================================================

def visualize_fabric_latency_dynamics() -> None:
    """Graph latency, cable length, transit hops, and functional links."""
    computational_state = ingest_structural_record(RECORDS["page_3"])

    numeric_dimensions = [
        "servers_per_rack_n",
        "racks_per_row_m",
        "total_servers_n_times_m",
        "functional_links",
        "minimum_hops_cable_length_m",
        "average_hops_loglogn_cable_length_m",
        "maximum_hops_logn_cable_length_m",
        "minimum_hops_transit",
        "average_hops_transit_loglogn",
        "maximum_hops_transit_logn",
        "minimum_latency_ns_switches_plus_cables",
        "average_latency_ns_switches_plus_cables",
        "maximum_latency_ns_switches_plus_cables",
    ]

    computational_state = abstract_practical_measurements(computational_state, numeric_dimensions)
    verbalize_computational_state(RECORDS["page_3"].name, computational_state)

    preserve_continuous_visual_artifact(
        state_df=computational_state,
        x_dimension="servers_per_rack_n",
        y_dimensions=[
            "minimum_latency_ns_switches_plus_cables",
            "average_latency_ns_switches_plus_cables",
            "maximum_latency_ns_switches_plus_cables",
        ],
        title="Architectural Coordination: Cellular Fabric Latency",
        x_label="System Complexity (Servers per Rack)",
        y_label="Latency (ns)",
        output_filename="page_3_cellular_fabric_latency.png",
    )

    preserve_continuous_visual_artifact(
        state_df=computational_state,
        x_dimension="servers_per_rack_n",
        y_dimensions=[
            "minimum_hops_cable_length_m",
            "average_hops_loglogn_cable_length_m",
            "maximum_hops_logn_cable_length_m",
        ],
        title="Architectural Topology: Cable Length Dynamics",
        x_label="System Complexity (Servers per Rack)",
        y_label="Cable Length (m)",
        output_filename="page_3_cable_length.png",
    )

    preserve_continuous_visual_artifact(
        state_df=computational_state,
        x_dimension="servers_per_rack_n",
        y_dimensions=[
            "minimum_hops_transit",
            "average_hops_transit_loglogn",
            "maximum_hops_transit_logn",
        ],
        title="Topological Transit: Hops vs. Complexity",
        x_label="System Complexity (Servers per Rack)",
        y_label="Transit Hops",
        output_filename="page_3_transit_hops.png",
    )

    preserve_continuous_visual_artifact(
        state_df=computational_state,
        x_dimension="servers_per_rack_n",
        y_dimensions=["functional_links"],
        title="System Link Capacity: Functional Links",
        x_label="System Complexity (Servers per Rack)",
        y_label="Functional Link Count",
        output_filename="page_3_functional_links.png",
    )


def visualize_propagation_dynamics() -> None:
    """Graph propagation delay for Clos and Cellular Fabric links."""
    computational_state = ingest_structural_record(RECORDS["page_28"])

    numeric_dimensions = [
        "length_m",
        "free_space_value",
        "copper_value",
        "fiber_value",
    ]

    computational_state = abstract_practical_measurements(computational_state, numeric_dimensions)
    verbalize_computational_state(RECORDS["page_28"].name, computational_state)

    link_state = computational_state[
        computational_state["section"].isin(["Clos", "Cellular Fabric"])
    ].copy()
    link_state["display_item"] = link_state["section"] + ": " + link_state["item"]

    preserve_discrete_visual_artifact(
        state_df=link_state,
        x_dimension="display_item",
        y_dimensions=["copper_value", "fiber_value"],
        title="Topological Propagation: Delay by Link Type",
        x_label="Link Topology",
        y_label="Propagation Delay (ns)",
        output_filename="page_28_cable_propagation_delay_by_link.png",
    )

    preserve_continuous_visual_artifact(
        state_df=link_state.sort_values("length_m"),
        x_dimension="length_m",
        y_dimensions=["copper_value", "fiber_value"],
        title="Structural Propagation: Delay vs. Cable Length",
        x_label="Cable Length (m)",
        y_label="Propagation Delay (ns)",
        output_filename="page_28_delay_vs_length.png",
    )


def visualize_frame_format_dynamics() -> None:
    """Graph Ethernet frame byte and percent composition."""
    computational_state = ingest_structural_record(RECORDS["page_29_frame"])

    computational_state = abstract_practical_measurements(computational_state, ["bytes", "bits"])
    computational_state = abstract_percent_measurement(computational_state, "percent_of_total")
    verbalize_computational_state(RECORDS["page_29_frame"].name, computational_state)

    component_state = computational_state[
        ~computational_state["field"].isin(["Total", "Overhead"])
    ].copy()

    preserve_single_discrete_artifact(
        state_df=component_state,
        x_dimension="field",
        y_dimension="bytes",
        title="Structural Composition: Ethernet Frame Format (Bytes)",
        x_label="Frame Field",
        y_label="Size (Bytes)",
        output_filename="page_29_ethernet_frame_bytes.png",
    )

    preserve_single_discrete_artifact(
        state_df=component_state,
        x_dimension="field",
        y_dimension="percent_of_total",
        title="Structural Composition: Ethernet Frame Format (Percentage)",
        x_label="Frame Field",
        y_label="Percent of Total (%)",
        output_filename="page_29_ethernet_frame_percent.png",
    )


def visualize_transmission_dynamics() -> None:
    """Graph packet transmission time across link speeds."""
    computational_state = ingest_structural_record(RECORDS["page_29_transmission"])

    numeric_dimensions = [
        "total_overhead_bytes",
        "packet_size_bytes",
        "total_bytes",
        "total_bits",
        "bits_after_encoding",
        "encoding_factor",
        "time_on_wire_25_gbps_ns",
        "time_on_wire_50_gbps_ns",
        "time_on_wire_100_gbps_ns",
        "time_on_wire_200_gbps_ns",
        "time_on_wire_400_gbps_ns",
    ]

    computational_state = abstract_practical_measurements(computational_state, numeric_dimensions)
    verbalize_computational_state(RECORDS["page_29_transmission"].name, computational_state)

    time_dimensions = [
        "time_on_wire_25_gbps_ns",
        "time_on_wire_50_gbps_ns",
        "time_on_wire_100_gbps_ns",
        "time_on_wire_200_gbps_ns",
        "time_on_wire_400_gbps_ns",
    ]

    preserve_continuous_visual_artifact(
        state_df=computational_state,
        x_dimension="packet_size_bytes",
        y_dimensions=time_dimensions,
        title="Dynamic Transmission: Time on Wire vs. Packet Size",
        x_label="Packet Size (Bytes)",
        y_label="Time on Wire (ns)",
        output_filename="page_29_packet_time_on_wire_continuous.png",
    )

    preserve_discrete_visual_artifact(
        state_df=computational_state,
        x_dimension="packet_size_bytes",
        y_dimensions=time_dimensions,
        title="Discrete Transmission: Time on Wire by Link Speed",
        x_label="Packet Size (Bytes)",
        y_label="Time on Wire (ns)",
        output_filename="page_29_packet_time_on_wire_discrete.png",
    )

    preserve_continuous_visual_artifact(
        state_df=computational_state,
        x_dimension="packet_size_bytes",
        y_dimensions=["total_bits", "bits_after_encoding"],
        title="Structural Encoding: Bits Before and After Encoding",
        x_label="Packet Size (Bytes)",
        y_label="Bit Count",
        output_filename="page_29_packet_bits_encoding.png",
    )


# =============================================================================
# Main Orchestration
# =============================================================================

def main() -> None:
    """Run the complete exploration and generation pipeline."""
    print("\n" + "=" * 80)
    print("Computational Universe Explorer: Latency Architecture Generator")
    print("=" * 80)
    print(f"Operating space: {SCRIPT_DIR}")
    print(f"Artifact preservation space: {ARTIFACT_DIR}")

    visualize_fabric_latency_dynamics()
    visualize_propagation_dynamics()
    visualize_frame_format_dynamics()
    visualize_transmission_dynamics()

    print("\n" + "=" * 80)
    print("Exploration complete. All thoughts crystallized successfully.")
    print(f"Solid artifacts housed in: {ARTIFACT_DIR}/")
    print("=" * 80)


if __name__ == "__main__":
    main()