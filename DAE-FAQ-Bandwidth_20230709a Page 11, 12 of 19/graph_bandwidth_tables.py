#!/usr/bin/env python3
"""
Systemic Fabric & Bandwidth Execution Visualizer

This script processes the execution histories of network topologies, translating
raw bandwidth metrics into a consistent namespace. It explores the physical limits
of data movement, the synthetic causality of Clos networks, and the aggregate
thermodynamic efficiency of the cluster as concurrent actors scale.

Place this file in the continuous integration folder alongside:
    page_11_cellular_fabric_clos_bandwidth_comparison.csv
    page_12_clos_functional_bandwidth.csv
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
})

DATA_MOVEMENT_LIMITS_FILE = "page_11_cellular_fabric_clos_bandwidth_comparison.csv"
CLOS_SYNTHETIC_CAUSALITY_FILE = "page_12_clos_functional_bandwidth.csv"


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

    print("\nThermodynamic & Systemic Summaries:")
    print(state_history.describe(include="all"))

    print("\nEntropy / Missing Values:")
    print(state_history.isnull().sum())


def reconcile_to_deterministic_numeric(state_history: pd.DataFrame, columns: list) -> pd.DataFrame:
    """
    Reconciles sets of abstract data types into strictly deterministic numeric values.

    By separating syntactic sugar from computational semantics (handling blanks
    and note rows), we prevent intrinsically weird reads during the continuous
    integration of data histories.
    """
    deterministic_state = state_history.copy()

    for column in columns:
        deterministic_state[column] = pd.to_numeric(
            deterministic_state[column],
            errors="coerce"
        )

    return deterministic_state


def synthesize_semantic_label(column_name: str) -> str:
    """
    Constructs a semantic label for the orchestration models. This allows us to
    map raw categorical data into a more understandable hierarchical emergence.
    """
    semantic_map = {
        "total_cellular_fabric_bw_tbits": "Cellular Fabric Data Path",
        "clos_2_slice_bw_tbits_2_port_servers": "Clos Topology: 2-Slice / 2-Port Nodes",
        "clos_4_slice_bw_tbits_4_port_servers": "Clos Topology: 4-Slice / 4-Port Nodes",
        "clos_8_slice_bw_tbits_8_port_servers": "Clos Topology: 8-Slice / 8-Port Nodes",
        "server_to_tor_bw_slice_1_tbits": "Node-to-ToR Boundary (Slice 1)",
        "server_to_tor_bw_slice_2_tbits": "Node-to-ToR Boundary (Slice 2)",
        "server_to_tor_bw_slice_3_tbits": "Node-to-ToR Boundary (Slice 3)",
        "server_to_tor_bw_slice_4_tbits": "Node-to-ToR Boundary (Slice 4)",
        "total_functional_link_bw_gbits": "Aggregate Linearizable Link Bandwidth",
    }
    return semantic_map.get(column_name, column_name.replace("_", " ").title())


def plot_systemic_velocity_frontier(
    data: pd.DataFrame,
    x_column: str,
    y_columns: list,
    title: str,
    xlabel: str,
    ylabel: str,
    output_file: str,
) -> None:
    """
    Explores the frontier of forward time execution versus serializable throughput.
    Commits the visual representation of the continuous data history to disk.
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
                label=synthesize_semantic_label(column),
            )

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    ax = plt.gca()
    ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    plt.grid(True, alpha=0.4, linestyle='--')
    plt.legend(loc="upper left")
    plt.tight_layout()

    plt.savefig(output_file, dpi=200, bbox_inches="tight")
    plt.close()

    print(f"✅ Artifact materialized: {output_file}")


def plot_hierarchical_bandwidth_distribution(
    data: pd.DataFrame,
    x_column: str,
    y_columns: list,
    title: str,
    xlabel: str,
    ylabel: str,
    output_file: str,
) -> None:
    """
    Creates a discrete visualization of data movement boundaries.
    This illustrates how we negotiate concurrent systems without falling into
    the trap of unbounded synchronization wait times.
    """
    plot_state = data[[x_column] + y_columns].dropna(subset=[x_column])
    plot_state = plot_state.set_index(x_column)

    color_cycle = ['#34495e', '#c0392b', '#3498db', '#2ecc71', '#9b59b6']

    ax = plot_state.plot(
        kind="bar",
        figsize=(14, 7),
        width=0.82,
        color=color_cycle[:len(y_columns)],
        edgecolor="black",
        linewidth=0.8
    )

    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True, axis="y", alpha=0.4, linestyle='--')

    handles, labels = ax.get_legend_handles_labels()
    semantic_labels = [synthesize_semantic_label(label) for label in labels]
    ax.legend(handles, semantic_labels, title="Topological Series", loc="upper left")

    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(output_file, dpi=200, bbox_inches="tight")
    plt.close()

    print(f"✅ Artifact materialized: {output_file}")


def visualize_cellular_vs_clos_thermodynamics() -> None:
    """
    Visualizes the efficiency of data movement vs arithmetic operations,
    contrasting the Cellular Fabric against Clos topologies as the number
    of concurrent actors per rack scales.
    """
    state_history = pd.read_csv(DATA_MOVEMENT_LIMITS_FILE)

    numeric_columns = [
        "servers_per_rack_n",
        "racks_per_row_m",
        "total_servers_n_times_m",
        "fraction_packets_functional",
        "total_cellular_fabric_bw_tbits",
        "clos_2_slice_bw_tbits_2_port_servers",
        "clos_4_slice_bw_tbits_4_port_servers",
        "clos_8_slice_bw_tbits_8_port_servers",
    ]

    deterministic_state = reconcile_to_deterministic_numeric(state_history, numeric_columns)
    output_ontological_summary(DATA_MOVEMENT_LIMITS_FILE, deterministic_state)

    bandwidth_columns = [
        "total_cellular_fabric_bw_tbits",
        "clos_2_slice_bw_tbits_2_port_servers",
        "clos_4_slice_bw_tbits_4_port_servers",
        "clos_8_slice_bw_tbits_8_port_servers",
    ]

    valid_state = deterministic_state.dropna(
        subset=[
            "servers_per_rack_n",
            "total_cellular_fabric_bw_tbits",
        ]
    )

    plot_systemic_velocity_frontier(
        data=valid_state,
        x_column="servers_per_rack_n",
        y_columns=bandwidth_columns,
        title="Thermodynamic Limits: Cellular Fabric vs. Clos Data Paths",
        xlabel="Concurrent Actors per Rack",
        ylabel="Linearizable Bandwidth (Tbit/s)",
        output_file="page_11_cellular_vs_clos_line_plot.png",
    )

    plot_hierarchical_bandwidth_distribution(
        data=valid_state,
        x_column="servers_per_rack_n",
        y_columns=bandwidth_columns,
        title="Thermodynamic Limits: Cellular Fabric vs. Clos Data Paths",
        xlabel="Concurrent Actors per Rack",
        ylabel="Linearizable Bandwidth (Tbit/s)",
        output_file="page_11_cellular_vs_clos_bar_plot.png",
    )


def visualize_clos_fractional_data_paths() -> None:
    """
    Analyzes the synthetic causality and pseudo entanglement configurations of
    Clos networks by evaluating server-to-ToR slice counts.

    The underlying state machines sometimes contain missing states (e.g. ToR
    switches taking space in the rack). These are safely ignored to preserve
    the integrity of the forward execution visualizations.
    """
    state_history = pd.read_csv(CLOS_SYNTHETIC_CAUSALITY_FILE)

    numeric_columns = [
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

    deterministic_state = reconcile_to_deterministic_numeric(state_history, numeric_columns)
    output_ontological_summary(CLOS_SYNTHETIC_CAUSALITY_FILE, deterministic_state)

    slice_bandwidth_columns = [
        "server_to_tor_bw_slice_1_tbits",
        "server_to_tor_bw_slice_2_tbits",
        "server_to_tor_bw_slice_3_tbits",
        "server_to_tor_bw_slice_4_tbits",
    ]

    valid_state = deterministic_state.dropna(
        subset=[
            "servers_per_rack_n",
            "server_to_tor_bw_slice_1_tbits",
        ]
    )

    plot_systemic_velocity_frontier(
        data=valid_state,
        x_column="servers_per_rack_n",
        y_columns=slice_bandwidth_columns,
        title="Synthetic Causality: Clos Bandwidth by Node-to-ToR Slice Count",
        xlabel="Concurrent Actors per Rack",
        ylabel="Node-to-ToR Bandwidth (Tbit/s)",
        output_file="page_12_clos_functional_bandwidth_line_plot.png",
    )

    plot_hierarchical_bandwidth_distribution(
        data=valid_state,
        x_column="servers_per_rack_n",
        y_columns=slice_bandwidth_columns,
        title="Synthetic Causality: Clos Bandwidth by Node-to-ToR Slice Count",
        xlabel="Concurrent Actors per Rack",
        ylabel="Node-to-ToR Bandwidth (Tbit/s)",
        output_file="page_12_clos_functional_bandwidth_bar_plot.png",
    )

    plot_systemic_velocity_frontier(
        data=valid_state,
        x_column="servers_per_rack_n",
        y_columns=["total_functional_link_bw_gbits"],
        title="Aggregate Execution Envelope: Total Functional Link Bandwidth",
        xlabel="Concurrent Actors per Rack",
        ylabel="Total Functional Link Bandwidth (Gbit/s)",
        output_file="page_12_total_functional_link_bandwidth_line_plot.png",
    )


def main() -> None:
    """
    Initializes the non-blocking read of data stores and coordinates the orchestration
    of all deterministic output artifacts.
    """
    current_namespace = os.getcwd()

    print(f"Establishing temporal order in namespace: {current_namespace}")
    print(f"{'=' * 80}")

    required_dependencies = [
        DATA_MOVEMENT_LIMITS_FILE,
        CLOS_SYNTHETIC_CAUSALITY_FILE,
    ]

    for artifact_name in required_dependencies:
        if not os.path.exists(artifact_name):
            raise FileNotFoundError(
                f"Could not establish temporal order. Missing required history: {artifact_name}. "
                "Ensure it resides in the continuous integration folder alongside this script."
            )

    visualize_cellular_vs_clos_thermodynamics()
    visualize_clos_fractional_data_paths()

    print("\nSystemic alignment complete. All artifacts generated successfully.")


if __name__ == "__main__":
    main()