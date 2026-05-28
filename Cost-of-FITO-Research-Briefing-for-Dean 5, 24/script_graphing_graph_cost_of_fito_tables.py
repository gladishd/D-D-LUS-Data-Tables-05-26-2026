#!/usr/bin/env python3
"""
Systemic Cost of FITO & Orchestration Visualizer

This script processes the execution histories of the First-In, Time-Out (FITO)
ambiguity and its associated costs. It translates raw operational metrics into a
consistent visual namespace, exploring the thermodynamic limitations of data movement,
the necessity of atomicity, and the overhead of establishing temporal order in
distributed systems.

Place this file in the continuous integration folder alongside:
    cost_of_fito_page_24_physical_media.csv
    cost_of_fito_page_5_atomicity_sensitivity.csv
    cost_of_fito_page_24_energy_power_claims.csv
    cost_of_fito_page_24_header_overhead_64b_payload.csv
    cost_of_fito_page_24_failure_loss_metrics_unsourced.csv
    cost_of_fito_page_24_oae_quantitative_claims.csv
"""

from pathlib import Path
import re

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

SCRIPT_DIR = Path(__file__).resolve().parent
ARTIFACT_NAMESPACE_DIR = SCRIPT_DIR / "cost_of_fito_plots"
ARTIFACT_NAMESPACE_DIR.mkdir(parents=True, exist_ok=True)

PHYSICAL_MEDIA_HISTORY = SCRIPT_DIR / "cost_of_fito_page_24_physical_media.csv"
ATOMICITY_HISTORY = SCRIPT_DIR / "cost_of_fito_page_5_atomicity_sensitivity.csv"
ENERGY_POWER_HISTORY = SCRIPT_DIR / "cost_of_fito_page_24_energy_power_claims.csv"
HEADER_OVERHEAD_HISTORY = SCRIPT_DIR / "cost_of_fito_page_24_header_overhead_64b_payload.csv"
FAILURE_LOSS_HISTORY = SCRIPT_DIR / "cost_of_fito_page_24_failure_loss_metrics_unsourced.csv"
OAE_CLAIMS_HISTORY = SCRIPT_DIR / "cost_of_fito_page_24_oae_quantitative_claims.csv"


def integrate_data_histories(path: Path) -> pd.DataFrame:
    """
    Reads a CSV file to establish a continuous integration of data histories
    into a consistent operational namespace. We analyze the structure to ensure
    we aren't building our subsequent ontological definitions on quicksand.
    """
    if not path.exists():
        raise FileNotFoundError(f"Could not establish temporal order. Missing required history: {path}")

    state_history = pd.read_csv(path)

    print("\n" + "=" * 80)
    print(f"Ontology Extract: {path.name}")
    print("=" * 80)
    print("Dimensionality (Shape):", state_history.shape)
    print("Abstract Data Types (Columns):", state_history.columns.tolist())
    print("\nInitial Temporal State:")
    print(state_history.head())
    print("\nEntropy / Missing states:")
    print(state_history.isnull().sum())

    return state_history


def commit_visual_artifact(filename: str) -> None:
    """
    Commits the visual representation of our partial orders to disk.
    """
    output_path = ARTIFACT_NAMESPACE_DIR / filename
    plt.tight_layout()
    plt.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close()
    print(f"Artifact materialized: {output_path}")


def distill_deterministic_value(value: any) -> float | None:
    """
    Extracts the first strictly deterministic numeric value from mixed strings.
    By separating syntactic sugar from computational semantics, we prevent
    intrinsically weird reads during downstream visual generation.
    """
    if pd.isna(value):
        return None

    text_state = str(value).replace(",", "")
    match = re.search(r"[-+]?\d*\.?\d+", text_state)

    if match is None:
        return None

    return float(match.group(0))


def distill_all_deterministic_values(value: any) -> list[float]:
    """
    Extracts all numeric boundaries from a complex semantic state.
    """
    if pd.isna(value):
        return []

    text_state = str(value).replace(",", "")
    matches = re.findall(r"[-+]?\d*\.?\d+", text_state)

    return [float(match) for match in matches]


def extract_probability_bound(value: any) -> float | None:
    return distill_deterministic_value(value)


def extract_percentage(value: any) -> float | None:
    return distill_deterministic_value(value)


def extract_latency_temporal_bound(value: any) -> float | None:
    return distill_deterministic_value(value)


def extract_thermodynamic_cost(value: any) -> float | None:
    """
    Reconciles energy limits per bit.
    """
    if pd.isna(value):
        return None

    text_state = str(value).strip().lower()

    if "sub-pj" in text_state:
        return 1.0

    return distill_deterministic_value(value)


def reconcile_linearizable_throughput(value: any) -> float | None:
    """
    Reconciles disparate throughput namespaces into a consistent Gbit/s measurement.
    """
    if pd.isna(value):
        return None

    text_state = str(value)
    numeric_bound = distill_deterministic_value(text_state)

    if numeric_bound is None:
        return None

    if "Tb" in text_state or "Tb/s" in text_state:
        return numeric_bound * 1000

    if "Gb" in text_state or "Gb/s" in text_state or "GbE" in text_state or "Gbit" in text_state:
        return numeric_bound

    return None


def visualize_physical_media_topology(state_history: pd.DataFrame) -> None:
    """
    Materializes a clean, structural representation of the physical layer assumptions.
    """
    fig, ax = plt.subplots(figsize=(9, 3.2))
    ax.axis("off")

    table = ax.table(
        cellText=state_history.values,
        colLabels=state_history.columns,
        loc="center",
        cellLoc="left",
    )

    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 1.8)

    # Style the headers to reflect hierarchical emergence
    for (row, col), cell in table.get_celld().items():
        if row == 0:
            cell.set_text_props(weight='bold', color='white')
            cell.set_facecolor('#2980b9')
        else:
            cell.set_facecolor('#fdfdfd' if row % 2 == 0 else '#f2f7fa')
            cell.set_edgecolor('#bdc3c7')

    plt.title("Physical Media Ontology & Bounds", pad=20)
    commit_visual_artifact("physical_media_summary_table.png")


def visualize_atomicity_entanglement(state_history: pd.DataFrame) -> None:
    """
    Visualizes the probability bounds of atomicity as the number of coupled steps increases.
    This illustrates the inherent difficulty in establishing temporal order across N actors.
    """
    deterministic_state = state_history.copy()

    deterministic_state["q"] = pd.to_numeric(deterministic_state["q"], errors="coerce")
    deterministic_state["n"] = pd.to_numeric(deterministic_state["n"], errors="coerce")
    deterministic_state["Pr_atomic_numeric"] = deterministic_state["Pr_atomic"].apply(extract_probability_bound)

    plt.figure(figsize=(11, 7))
    color_cycle = ['#e74c3c', '#2ecc71', '#3498db', '#9b59b6', '#f39c12']

    for idx, (q_value, group) in enumerate(deterministic_state.groupby("q")):
        group = group.sort_values("n")

        plt.plot(
            group["n"],
            group["Pr_atomic_numeric"],
            marker="o",
            markersize=8,
            linewidth=2.5,
            color=color_cycle[idx % len(color_cycle)],
            label=f"Tolerance (q) = {q_value:g}",
        )

        for _, row in group.iterrows():
            plt.annotate(
                str(row["Pr_atomic"]),
                xy=(row["n"], row["Pr_atomic_numeric"]),
                xytext=(8, 8),
                textcoords="offset points",
                fontsize=9,
                fontweight='medium',
            )

    plt.title("Atomicity Breakdown: Probability Upper Bound vs Coupled System Complexity")
    plt.xlabel("System Complexity (n): Number of Required Coupled Steps")
    plt.ylabel("Atomicity Probability Upper Bound (Pr_atomic)")
    plt.ylim(0, 1.05)

    ax = plt.gca()
    ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    plt.grid(True, alpha=0.4, linestyle='--')
    plt.legend(title="Execution Tolerance (q)", loc="lower left")

    commit_visual_artifact("atomicity_sensitivity_pr_atomic_vs_n.png")


def visualize_thermodynamic_data_movement(state_history: pd.DataFrame) -> None:
    """
    Visualizes the header overhead required for basic protocol resolution.
    This represents the literal thermodynamic cost of maintaining logical state.
    """
    deterministic_state = state_history.copy()

    deterministic_state["Header overhead numeric"] = deterministic_state["Header overhead"].apply(extract_percentage)
    deterministic_state = deterministic_state.sort_values("Header overhead numeric", ascending=True)

    plt.figure(figsize=(11, 7))

    bars = plt.barh(
        deterministic_state["Protocol"],
        deterministic_state["Header overhead numeric"],
        color="#34495e",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85
    )

    for bar, value in zip(bars, deterministic_state["Header overhead"]):
        plt.text(
            bar.get_width() + 1.5,
            bar.get_y() + bar.get_height() / 2,
            str(value),
            va="center",
            fontsize=10,
            fontweight='bold',
            color="#2c3e50"
        )

    plt.title("Thermodynamic Limitations: Protocol Header Overhead (64-byte Payload)")
    plt.xlabel("Data Movement Tax: Header Overhead (%)")
    plt.ylabel("Semantic Protocol Definition")
    plt.grid(True, axis="x", alpha=0.4, linestyle='--')

    commit_visual_artifact("header_overhead_64b_payload.png")


def visualize_entropic_loss_boundaries(state_history: pd.DataFrame) -> None:
    """
    Charts the claimed failure shares, illustrating the background entropy
    inherent in continuous system operation.
    """
    deterministic_state = state_history.copy()
    deterministic_state["Value numeric"] = deterministic_state["Value"].apply(extract_percentage)

    percent_state = deterministic_state[
        deterministic_state["Value"].astype(str).str.contains("%", regex=False)
    ].copy()

    percent_state = percent_state.sort_values("Value numeric", ascending=True)

    plt.figure(figsize=(11, 7))

    bars = plt.barh(
        percent_state["Metric"],
        percent_state["Value numeric"],
        color="#e67e22",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85
    )

    for bar, value in zip(bars, percent_state["Value"]):
        plt.text(
            bar.get_width() + 1.5,
            bar.get_y() + bar.get_height() / 2,
            str(value),
            va="center",
            fontsize=10,
            fontweight='bold'
        )

    plt.title("Background Entropy: Failure & Loss Metrics (Unsourced Claims)")
    plt.xlabel("Systemic Failure Share (%)")
    plt.ylabel("Loss Modality")
    plt.xlim(0, 105)
    plt.grid(True, axis="x", alpha=0.4, linestyle='--')

    commit_visual_artifact("failure_loss_metrics_unsourced_percentages.png")


def output_crc_scope_ontology(state_history: pd.DataFrame) -> None:
    """
    Renders the specific claims around CRC boundaries.
    """
    crc_state = state_history[
        state_history["Metric"].astype(str).str.contains("CRC", case=False, regex=False)
    ]

    if crc_state.empty:
        return

    fig, ax = plt.subplots(figsize=(10, 2.8))
    ax.axis("off")

    table = ax.table(
        cellText=crc_state.values,
        colLabels=crc_state.columns,
        loc="center",
        cellLoc="left",
    )

    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 1.8)

    for (row, col), cell in table.get_celld().items():
        if row == 0:
            cell.set_text_props(weight='bold', color='white')
            cell.set_facecolor('#7f8c8d')
        else:
            cell.set_facecolor('#fdfdfd')
            cell.set_edgecolor('#bdc3c7')

    plt.title("Semantic Boundary: End-to-end CRC Scope Claim", pad=15)
    commit_visual_artifact("failure_loss_crc_scope_note.png")


def visualize_thermodynamic_efficiency_claims(state_history: pd.DataFrame) -> None:
    """
    Plots the absolute thermodynamic cost of operating the synthetic logic.
    """
    deterministic_state = state_history.copy()

    energy_state = deterministic_state[
        deterministic_state["Value"].astype(str).str.contains("pJ", case=False, regex=False)
    ].copy()

    if energy_state.empty:
        return

    energy_state["Energy pJ per bit"] = energy_state["Value"].apply(extract_thermodynamic_cost)

    plt.figure(figsize=(11, 7))

    bars = plt.bar(
        energy_state["Claim"],
        energy_state["Energy pJ per bit"],
        color="#27ae60",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85,
        width=0.6
    )

    for bar, value in zip(bars, energy_state["Value"]):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.05,
            str(value),
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight='bold'
        )

    plt.title("Thermodynamic Operations: Energy-per-bit Claims")
    plt.xlabel("System Component")
    plt.ylabel("Visual Upper Target (pJ/bit)")
    plt.xticks(rotation=15, ha="center")
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    commit_visual_artifact("energy_per_bit_claims.png")


def visualize_forward_time_security_bounds(state_history: pd.DataFrame) -> None:
    """
    Plots the necessary forward time execution required to establish secure states.
    """
    deterministic_state = state_history.copy()

    latency_state = deterministic_state[
        deterministic_state["Value"].astype(str).str.contains("ns", case=False, regex=False)
    ].copy()

    if latency_state.empty:
        return

    latency_state["Latency ns"] = latency_state["Value"].apply(extract_latency_temporal_bound)

    plt.figure(figsize=(10, 6.5))

    bars = plt.bar(
        latency_state["Claim"],
        latency_state["Latency ns"],
        color="#8e44ad",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85,
        width=0.5
    )

    for bar, value in zip(bars, latency_state["Value"]):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1,
            str(value),
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight='bold'
        )

    plt.title("Temporal Order Limits: Security Overhead Latency")
    plt.xlabel("Security Constraint")
    plt.ylabel("Forward Execution Bound (ns)")
    plt.xticks(rotation=0, ha="center")
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    commit_visual_artifact("security_overhead_latency_claim.png")


def visualize_oae_temporal_bounds(state_history: pd.DataFrame) -> None:
    """
    Visualizes the bounded forward time execution claims for the OAE architecture.
    """
    deterministic_state = state_history.copy()

    latency_state = deterministic_state[
        deterministic_state["Value"].astype(str).str.contains("ns", case=False, regex=False)
    ].copy()

    if latency_state.empty:
        return

    latency_state["Latency ns"] = latency_state["Value"].apply(extract_latency_temporal_bound)
    latency_state = latency_state.sort_values("Latency ns", ascending=True)

    plt.figure(figsize=(11, 6.5))

    bars = plt.barh(
        latency_state["Claim"],
        latency_state["Latency ns"],
        color="#2980b9",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85
    )

    for bar, value in zip(bars, latency_state["Value"]):
        plt.text(
            bar.get_width() + 2,
            bar.get_y() + bar.get_height() / 2,
            str(value),
            va="center",
            fontsize=10,
            fontweight='bold'
        )

    plt.title("OAE Execution Boundaries: Latency Claims")
    plt.xlabel("Forward Time Execution Bound (ns)")
    plt.ylabel("Operational Component Claim")
    plt.grid(True, axis="x", alpha=0.4, linestyle='--')

    commit_visual_artifact("oae_latency_claims_ns.png")


def visualize_linearizable_throughput_claims(state_history: pd.DataFrame) -> None:
    """
    Visualizes the aggregate linearizable bandwidth limits of the OAE definitions.
    """
    deterministic_state = state_history.copy()
    deterministic_state["Throughput Gbit/s"] = deterministic_state["Value"].apply(reconcile_linearizable_throughput)

    throughput_state = deterministic_state.dropna(subset=["Throughput Gbit/s"]).copy()
    throughput_state = throughput_state.sort_values("Throughput Gbit/s", ascending=True)

    if throughput_state.empty:
        return

    plt.figure(figsize=(11, 7))

    bars = plt.barh(
        throughput_state["Claim"],
        throughput_state["Throughput Gbit/s"],
        color="#c0392b",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85
    )

    for bar, value in zip(bars, throughput_state["Value"]):
        plt.text(
            bar.get_width() + 15,
            bar.get_y() + bar.get_height() / 2,
            str(value),
            va="center",
            fontsize=10,
            fontweight='bold'
        )

    plt.title("Data Movement Limits: OAE Throughput / Line-rate Claims")
    plt.xlabel("Linearizable Throughput Reference (Gbit/s)")
    plt.ylabel("System Boundary Claim")
    plt.grid(True, axis="x", alpha=0.4, linestyle='--')

    commit_visual_artifact("oae_throughput_claims_gbps.png")


def visualize_physical_causality_lanes(state_history: pd.DataFrame) -> None:
    """
    Translates the defined link rates into explicit throughput lanes.
    """
    deterministic_state = state_history.copy()

    link_state = deterministic_state[
        deterministic_state["Claim"].astype(str).str.contains("Supported link rates", case=False, regex=False)
    ]

    if link_state.empty:
        return

    semantic_value = link_state.iloc[0]["Value"]
    lane_rates = distill_all_deterministic_values(semantic_value)

    if not lane_rates:
        return

    labels = [f"{int(rate)}G Base" for rate in lane_rates]

    plt.figure(figsize=(9, 6))

    bars = plt.bar(
        labels,
        lane_rates,
        color="#16a085",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.85,
        width=0.5
    )

    for bar, rate in zip(bars, lane_rates):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 5,
            f"{int(rate)}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight='bold'
        )

    plt.title("Physical Causality Boundaries: Supported OAE Link Rates")
    plt.xlabel("Physical Transceiver Standard")
    plt.ylabel("Lane Throughput (Gbit/s)")
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    commit_visual_artifact("oae_supported_link_rates_gbps.png")


def main() -> None:
    """
    Initializes the non-blocking read of data stores and coordinates the orchestration
    of all deterministic output artifacts representing the Cost of FITO execution history.
    """
    print("=" * 80)
    print("Orchestrating visual manifestations of the execution history...")
    print("=" * 80)

    physical_media_state = integrate_data_histories(PHYSICAL_MEDIA_HISTORY)
    atomicity_state = integrate_data_histories(ATOMICITY_HISTORY)
    energy_power_state = integrate_data_histories(ENERGY_POWER_HISTORY)
    header_overhead_state = integrate_data_histories(HEADER_OVERHEAD_HISTORY)
    failure_loss_state = integrate_data_histories(FAILURE_LOSS_HISTORY)
    oae_claims_state = integrate_data_histories(OAE_CLAIMS_HISTORY)

    print("\n" + "=" * 80)
    print("Establishing temporal order and generating systematic constraints...")
    print("=" * 80)

    visualize_physical_media_topology(physical_media_state)
    visualize_atomicity_entanglement(atomicity_state)
    visualize_thermodynamic_efficiency_claims(energy_power_state)
    visualize_forward_time_security_bounds(energy_power_state)
    visualize_thermodynamic_data_movement(header_overhead_state)
    visualize_entropic_loss_boundaries(failure_loss_state)
    output_crc_scope_ontology(failure_loss_state)
    visualize_oae_temporal_bounds(oae_claims_state)
    visualize_linearizable_throughput_claims(oae_claims_state)
    visualize_physical_causality_lanes(oae_claims_state)

    print("\nSystemic alignment complete.")
    print(f"Artifacts continuously integrated into: {ARTIFACT_NAMESPACE_DIR}")


if __name__ == "__main__":
    main()