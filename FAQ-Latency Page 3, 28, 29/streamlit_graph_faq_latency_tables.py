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
import plotly.express as px
import plotly.graph_objects as go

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


def abstract_practical_measurements(state_df: pd.DataFrame, dimensions: list[str]) -> pd.DataFrame:
    """Strip away practical artifacts to view numerical values abstractly."""
    abstracted_df = state_df.copy()
    for dimension in dimensions:
        abstracted_df[dimension] = pd.to_numeric(abstracted_df[dimension], errors="coerce")
    return abstracted_df


def abstract_percent_measurement(state_df: pd.DataFrame, dimension: str) -> pd.DataFrame:
    """Convert percent strings into abstract numeric percent values."""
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
    """Convert machine-readable structural metrics into meaningful semantic labels."""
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

def preserve_visual_artifact(fig: go.Figure, output_filename: str) -> None:
    """Solidify the active Plotly figure into an archival HTML artifact."""
    artifact_path = ARTIFACT_DIR / output_filename
    fig.write_html(artifact_path, include_plotlyjs="cdn", full_html=True)
    print(f"Preserved visual artifact: {artifact_path}")


# =============================================================================
# Explorations
# =============================================================================

def visualize_fabric_latency_dynamics() -> None:
    """Explore how system scale influences latency, transit hops, and cable lengths."""
    computational_state = ingest_structural_record(RECORDS["page_3"])

    numeric_dimensions = [
        "servers_per_rack_n", "functional_links",
        "minimum_hops_cable_length_m", "average_hops_loglogn_cable_length_m", "maximum_hops_logn_cable_length_m",
        "minimum_hops_transit", "average_hops_transit_loglogn", "maximum_hops_transit_logn",
        "minimum_latency_ns_switches_plus_cables", "average_latency_ns_switches_plus_cables", "maximum_latency_ns_switches_plus_cables"
    ]
    computational_state = abstract_practical_measurements(computational_state, numeric_dimensions)

    # Latency
    latency_df = computational_state.melt(
        id_vars="servers_per_rack_n",
        value_vars=["minimum_latency_ns_switches_plus_cables", "average_latency_ns_switches_plus_cables", "maximum_latency_ns_switches_plus_cables"],
        var_name="latency_case", value_name="latency_ns"
    )
    fig = px.line(latency_df, x="servers_per_rack_n", y="latency_ns", color="latency_case", markers=True,
                  title="Architectural Coordination: Cellular Fabric Latency vs. Servers per Rack")
    preserve_visual_artifact(fig, "page_3_cellular_fabric_latency.html")

    # Cable Lengths
    cable_df = computational_state.melt(
        id_vars="servers_per_rack_n",
        value_vars=["minimum_hops_cable_length_m", "average_hops_loglogn_cable_length_m", "maximum_hops_logn_cable_length_m"],
        var_name="cable_case", value_name="cable_length_m"
    )
    fig = px.line(cable_df, x="servers_per_rack_n", y="cable_length_m", color="cable_case", markers=True,
                  title="Architectural Topology: Cable Length vs. Servers per Rack")
    preserve_visual_artifact(fig, "page_3_cable_length.html")


def visualize_propagation_dynamics() -> None:
    """Analyze propagation delay across different physical link media."""
    computational_state = ingest_structural_record(RECORDS["page_28"])
    computational_state = abstract_practical_measurements(computational_state, ["length_m", "copper_value", "fiber_value"])

    link_state = computational_state[computational_state["section"].isin(["Clos", "Cellular Fabric"])].copy()
    link_state["display_item"] = link_state["section"] + ": " + link_state["item"]

    fig = px.bar(link_state, x="display_item", y=["copper_value", "fiber_value"], barmode="group",
                 title="Topological Propagation: Delay by Link Type")
    preserve_visual_artifact(fig, "page_28_cable_propagation_delay_by_link.html")


def visualize_frame_format_dynamics() -> None:
    """Explore the structural byte composition of Ethernet frames."""
    computational_state = ingest_structural_record(RECORDS["page_29_frame"])
    computational_state = abstract_practical_measurements(computational_state, ["bytes"])

    component_state = computational_state[~computational_state["field"].isin(["Total", "Overhead"])]
    fig = px.bar(component_state, x="field", y="bytes", title="Structural Composition: Ethernet Frame Format")
    preserve_visual_artifact(fig, "page_29_ethernet_frame_bytes.html")


def visualize_transmission_dynamics() -> None:
    """Explore packet transmission time on wire relative to packet size."""
    computational_state = ingest_structural_record(RECORDS["page_29_transmission"])
    numeric_cols = ["packet_size_bytes", "time_on_wire_25_gbps_ns", "time_on_wire_50_gbps_ns", "time_on_wire_100_gbps_ns", "time_on_wire_200_gbps_ns", "time_on_wire_400_gbps_ns"]
    computational_state = abstract_practical_measurements(computational_state, numeric_cols)

    time_df = computational_state.melt(
        id_vars=["packet_size_bytes"],
        value_vars=["time_on_wire_25_gbps_ns", "time_on_wire_50_gbps_ns", "time_on_wire_100_gbps_ns", "time_on_wire_200_gbps_ns", "time_on_wire_400_gbps_ns"],
        var_name="link_rate", value_name="time_on_wire_ns"
    )

    fig = px.line(time_df, x="packet_size_bytes", y="time_on_wire_ns", color="link_rate", markers=True,
                  title="Dynamic Transmission: Time on Wire vs. Packet Size")
    preserve_visual_artifact(fig, "page_29_packet_time_on_wire_line.html")


def main() -> None:
    """Orchestrate the exploration of latent structural dynamics."""
    print("\n" + "=" * 80)
    print("Computational Universe Explorer: Latency Architecture Generator")
    print("=" * 80)

    visualize_fabric_latency_dynamics()
    visualize_propagation_dynamics()
    visualize_frame_format_dynamics()
    visualize_transmission_dynamics()

    print("\nExploration complete. All thoughts crystallized successfully.")


if __name__ == "__main__":
    main()