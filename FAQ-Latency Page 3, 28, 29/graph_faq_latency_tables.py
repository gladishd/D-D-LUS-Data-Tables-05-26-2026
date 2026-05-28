#!/usr/bin/env python3
"""
Systemic Latency & Bandwidth Execution Visualizer

This script processes the execution histories of network topologies, translating
raw latency metrics into a consistent namespace. It explores the physical limits
of data movement (the speed of light in media), the synthetic causality of
Ethernet frame overhead, and the aggregate thermodynamic efficiency of the cluster
as concurrent actors scale.

Place this file in the continuous integration folder alongside:
    faq_latency_page_3_cellular_fabric_latency.csv
    faq_latency_page_28_cable_propagation_delay.csv
    faq_latency_page_29_ethernet_frame_format.csv
    faq_latency_page_29_packet_transmission_times.csv
"""

import os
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
    'legend.framealpha': 0.95,
    'figure.facecolor': '#f8f9fa',
    'axes.facecolor': '#ffffff',
    'text.color': '#2c3e50',
    'axes.labelcolor': '#34495e',
})

FABRIC_LATENCY_HISTORY = "faq_latency_page_3_cellular_fabric_latency.csv"
CABLE_PROPAGATION_HISTORY = "faq_latency_page_28_cable_propagation_delay.csv"
ETHERNET_FRAME_HISTORY = "faq_latency_page_29_ethernet_frame_format.csv"
PACKET_TRANSMISSION_HISTORY = "faq_latency_page_29_packet_transmission_times.csv"

ARTIFACT_NAMESPACE_DIR = "plots"


def output_ontological_summary(name: str, state_history: pd.DataFrame) -> None:
    """
    Loads the continuous history of data into a consistent namespace.
    We analyze the shape and structure to ensure we aren't building our
    subsequent ontological definitions on quicksand.
    """
    print(f"\n{'=' * 80}")
    print(f"Ontology Extract: {name}")
    print(f"{'=' * 80}")
    print("🔹 Dimensionality (Shape):", state_history.shape)
    print("🔹 Abstract Data Types (Columns):", state_history.columns.tolist())
    print("\nInitial Temporal State:")
    print(state_history.head())


def reconcile_to_deterministic_numeric(state_history: pd.DataFrame, columns: list) -> pd.DataFrame:
    """
    Reconciles sets of abstract data types into strictly deterministic numeric values.
    """
    deterministic_state = state_history.copy()
    for column in columns:
        deterministic_state[column] = pd.to_numeric(deterministic_state[column], errors="coerce")
    return deterministic_state


def reconcile_percentage_to_numeric(state_history: pd.DataFrame, column: str) -> pd.DataFrame:
    """
    Reconciles percentage strings into strictly deterministic numeric values.
    """
    deterministic_state = state_history.copy()
    deterministic_state[column] = pd.to_numeric(
        deterministic_state[column].astype(str).str.replace("%", "", regex=False),
        errors="coerce"
    )
    return deterministic_state


def synthesize_semantic_label(column_name: str) -> str:
    """
    Constructs a semantic label for the orchestration models.
    """
    semantic_map = {
        "minimum_latency_ns_switches_plus_cables": "Minimum Systemic Latency",
        "average_latency_ns_switches_plus_cables": "Average Systemic Latency",
        "maximum_latency_ns_switches_plus_cables": "Maximum Systemic Latency",
        "minimum_hops_cable_length_m": "Minimum Propagation Distance",
        "average_hops_loglogn_cable_length_m": "Average Propagation Distance",
        "maximum_hops_logn_cable_length_m": "Maximum Propagation Distance",
        "minimum_hops_transit": "Minimum Transit Hops",
        "average_hops_transit_loglogn": "Average Transit Hops",
        "maximum_hops_transit_logn": "Maximum Transit Hops",
        "time_on_wire_25_gbps_ns": "25 Gbit/s Link",
        "time_on_wire_50_gbps_ns": "50 Gbit/s Link",
        "time_on_wire_100_gbps_ns": "100 Gbit/s Link",
        "time_on_wire_200_gbps_ns": "200 Gbit/s Link",
        "time_on_wire_400_gbps_ns": "400 Gbit/s Link",
        "total_bits": "Bits (Pre-Encoding)",
        "bits_after_encoding": "Bits (Post-Encoding)",
        "copper_value": "Copper Medium",
        "fiber_value": "Fiber Medium",
        "free_space_value": "Free Space Medium",
    }
    return semantic_map.get(column_name, column_name.replace("_", " ").title())


def commit_visual_artifact(filename: str) -> None:
    """
    Commits the visual representation of our partial orders to disk.
    """
    os.makedirs(ARTIFACT_NAMESPACE_DIR, exist_ok=True)
    output_path = os.path.join(ARTIFACT_NAMESPACE_DIR, filename)
    plt.tight_layout()
    plt.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close()
    print(f"✅ Artifact materialized: {output_path}")


def plot_systemic_velocity_frontier(data: pd.DataFrame, x_column: str, y_columns: list, title: str, xlabel: str, ylabel: str, output_file: str) -> None:
    """
    Explores the frontier of forward time execution versus serializable throughput.
    """
    plt.figure(figsize=(12, 7))
    color_cycle = ['#2c3e50', '#e74c3c', '#2980b9', '#27ae60', '#8e44ad']

    for idx, column in enumerate(y_columns):
        if column in data.columns:
            plt.plot(
                data[x_column],
                data[column],
                marker="o",
                markersize=7,
                linewidth=2.5,
                color=color_cycle[idx % len(color_cycle)],
                label=synthesize_semantic_label(column)
            )

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True, alpha=0.4, linestyle='--')
    plt.legend(loc="upper left")
    commit_visual_artifact(output_file)


def plot_hierarchical_bandwidth_distribution(data: pd.DataFrame, x_column: str, y_columns: list, title: str, xlabel: str, ylabel: str, output_file: str) -> None:
    """
    Creates a discrete visualization of data movement boundaries.
    """
    plot_state = data[[x_column] + y_columns].dropna(subset=[x_column]).set_index(x_column)
    color_cycle = ['#34495e', '#c0392b', '#3498db', '#2ecc71', '#9b59b6']

    ax = plot_state.plot(kind="bar", figsize=(14, 7), width=0.82, color=color_cycle[:len(y_columns)], edgecolor="black")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True, axis="y", alpha=0.4, linestyle='--')

    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles, [synthesize_semantic_label(l) for l in labels], title="Topology", loc="upper left")
    plt.xticks(rotation=0)
    commit_visual_artifact(output_file)


def graph_fabric_latency_histories() -> None:
    """
    Visualizes the thermodynamic latency of the fabric across scaling actor counts.
    """
    data = pd.read_csv(FABRIC_LATENCY_HISTORY)
    cols = ["servers_per_rack_n", "minimum_hops_cable_length_m", "average_hops_loglogn_cable_length_m",
            "maximum_hops_logn_cable_length_m", "minimum_hops_transit", "average_hops_transit_loglogn",
            "maximum_hops_transit_logn", "minimum_latency_ns_switches_plus_cables",
            "average_latency_ns_switches_plus_cables", "maximum_latency_ns_switches_plus_cables"]
    data = reconcile_to_deterministic_numeric(data, cols)

    plot_systemic_velocity_frontier(data, "servers_per_rack_n",
        ["minimum_latency_ns_switches_plus_cables", "average_latency_ns_switches_plus_cables", "maximum_latency_ns_switches_plus_cables"],
        "Page 3: Systemic Latency Boundaries vs. Scaling", "Concurrent Actors per Rack", "Latency (ns)", "page_3_cellular_fabric_latency.png")

    plot_systemic_velocity_frontier(data, "servers_per_rack_n",
        ["minimum_hops_cable_length_m", "average_hops_loglogn_cable_length_m", "maximum_hops_logn_cable_length_m"],
        "Page 3: Physical Media Propagation vs. Scaling", "Concurrent Actors per Rack", "Cable Length (m)", "page_3_cable_length.png")

    plot_systemic_velocity_frontier(data, "servers_per_rack_n",
        ["minimum_hops_transit", "average_hops_transit_loglogn", "maximum_hops_transit_logn"],
        "Page 3: Synthetic Causality (Transit Hops) vs. Scaling", "Concurrent Actors per Rack", "Transit Hops", "page_3_transit_hops.png")


def graph_physical_propagation_delays() -> None:
    """
    Visualizes the physical propagation delay imposed by the transmission medium.
    """
    data = reconcile_to_deterministic_numeric(pd.read_csv(CABLE_PROPAGATION_HISTORY), ["length_m", "free_space_value", "copper_value", "fiber_value"])

    link_data = data[data["section"].isin(["Clos", "Cellular Fabric"])].copy()
    link_data["display"] = link_data["section"] + ": " + link_data["item"]

    plot_hierarchical_bandwidth_distribution(link_data, "display", ["copper_value", "fiber_value"],
        "Page 28: Propagation Delay Topology", "Link Type", "Propagation Delay (ns)", "page_28_cable_propagation_delay.png")


def graph_ethernet_frame_ontologies() -> None:
    """
    Visualizes the overhead structure of the Ethernet frame.
    """
    data = reconcile_percentage_to_numeric(reconcile_to_deterministic_numeric(pd.read_csv(ETHERNET_FRAME_HISTORY), ["bytes", "bits"]), "percent_of_total")
    comp_data = data[~data["field"].isin(["Total", "Overhead"])].copy()

    plot_hierarchical_bandwidth_distribution(comp_data, "field", ["bytes"],
        "Page 29: Ethernet Frame Composition", "Frame Field", "Bytes", "page_29_ethernet_frame_bytes.png")


def graph_packet_transmission_temporal_bounds() -> None:
    """
    Visualizes the temporal boundaries of packet transmission across link speeds.
    """
    data = reconcile_to_deterministic_numeric(pd.read_csv(PACKET_TRANSMISSION_HISTORY),
        ["packet_size_bytes", "time_on_wire_25_gbps_ns", "time_on_wire_50_gbps_ns", "time_on_wire_100_gbps_ns", "time_on_wire_200_gbps_ns", "time_on_wire_400_gbps_ns"])

    plot_systemic_velocity_frontier(data, "packet_size_bytes",
        ["time_on_wire_25_gbps_ns", "time_on_wire_50_gbps_ns", "time_on_wire_100_gbps_ns", "time_on_wire_200_gbps_ns", "time_on_wire_400_gbps_ns"],
        "Page 29: Temporal Boundary: Packet Time on Wire", "Packet Size (bytes)", "Time on Wire (ns)", "page_29_packet_time_on_wire_line.png")


def main() -> None:
    """
    Orchestrates the generation of all visual manifestations of the system metrics.
    """
    graph_fabric_latency_histories()
    graph_physical_propagation_delays()
    graph_ethernet_frame_ontologies()
    graph_packet_transmission_temporal_bounds()

    print("\nSystemic alignment complete. Artifacts continuously integrated into:", ARTIFACT_NAMESPACE_DIR)


if __name__ == "__main__":
    main()