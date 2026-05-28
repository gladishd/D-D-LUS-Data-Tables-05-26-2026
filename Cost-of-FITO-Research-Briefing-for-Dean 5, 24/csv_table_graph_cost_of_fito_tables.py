#!/usr/bin/env python3
"""
Computational Artifact Explorer: Cost-of-FITO Dynamics

The ability to generate data to do experiments, computational or otherwise, far outstrips
the ability to understand what's going on. Visualizing them helps make those thoughts
more concrete so we can build on them in a more effective way.

Place this script in the same immediate computational space as:
    cost_of_fito_page_24_physical_media.csv
    cost_of_fito_page_5_atomicity_sensitivity.csv
    cost_of_fito_page_24_energy_power_claims.csv
    cost_of_fito_page_24_header_overhead_64b_payload.csv
    cost_of_fito_page_24_failure_loss_metrics_unsourced.csv
    cost_of_fito_page_24_oae_quantitative_claims.csv

Outputs preserved computational artifacts into:
    computational_artifacts/
"""

from pathlib import Path
import re

import pandas as pd
import matplotlib.pyplot as plt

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

BASE_DIR = Path(__file__).resolve().parent

# We are used to the idea that there are solid objects where they kind of just sit there.
# This directory will house our solid, unchanging visual artifacts.
ARTIFACT_DIR = BASE_DIR / "computational_artifacts"
ARTIFACT_DIR.mkdir(exist_ok=True)

PHYSICAL_MEDIA_RECORD = BASE_DIR / "cost_of_fito_page_24_physical_media.csv"
ATOMICITY_RECORD = BASE_DIR / "cost_of_fito_page_5_atomicity_sensitivity.csv"
ENERGY_POWER_RECORD = BASE_DIR / "cost_of_fito_page_24_energy_power_claims.csv"
HEADER_OVERHEAD_RECORD = BASE_DIR / "cost_of_fito_page_24_header_overhead_64b_payload.csv"
FAILURE_LOSS_RECORD = BASE_DIR / "cost_of_fito_page_24_failure_loss_metrics_unsourced.csv"
OAE_CLAIMS_RECORD = BASE_DIR / "cost_of_fito_page_24_oae_quantitative_claims.csv"


# =============================================================================
# Shared Ingestion / Abstraction Logic
# =============================================================================

def ingest_computational_record(path):
    """
    Read a historical record and verbalize its basic diagnostics.
    Verbalizing these underlying statistics sort of helps me make those thoughts
    more concrete so I can build on them in a more effective way.
    """
    if not path.exists():
        raise FileNotFoundError(f"Missing computational record: {path}")

    data = pd.read_csv(path)

    print("\n" + "=" * 80)
    print(f"Crystallizing Dataset: {path.name}")
    print("=" * 80)
    print("Dimensional Shape:", data.shape)
    print("Abstract Metrics:", data.columns.tolist())
    print("\nInitial foundational rows:")
    print(data.head())
    print("\nMissing structural values:")
    print(data.isnull().sum())

    return data


def preserve_visual_artifact(filename):
    """
    Solidify the active matplotlib figure into an archival artifact.
    """
    output_path = ARTIFACT_DIR / filename

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, facecolor='w', edgecolor='w', bbox_inches="tight")
    plt.close()

    print(f"Preserved visual artifact: {output_path}")


def distill_first_scalar(value):
    """
    Data is often couched in very practical terms containing human-readable strings.
    We must strip away these practicalities to view the numerical values abstractly.

    Examples:
        '<= 0.368'       -> 0.368
        '< 100 ns'       -> 100
        '6.3%'           -> 6.3
    """
    if pd.isna(value):
        return None

    text = str(value).replace(",", "")
    match = re.search(r"[-+]?\d*\.?\d+", text)

    if match is None:
        return None

    return float(match.group(0))


def distill_all_scalars(value):
    """Extract all numeric entities from a mixed text field."""
    if pd.isna(value):
        return []

    text = str(value).replace(",", "")
    matches = re.findall(r"[-+]?\d*\.?\d+", text)

    return [float(match) for match in matches]


def distill_percentage(value):
    """Extract a percentage value as an abstract scalar."""
    return distill_first_scalar(value)


def distill_probability_bound(value):
    """Extract Pr_atomic numeric upper bound from practical strings."""
    return distill_first_scalar(value)


def distill_latency_ns(value):
    """Extract abstract latency bounds in nanoseconds."""
    return distill_first_scalar(value)


def distill_energy_target(value):
    """
    Extract energy-per-bit target.
    'sub-pJ' is conceptually represented as 1.0 as a conservative visual upper bound.
    """
    if pd.isna(value):
        return None

    text = str(value).strip().lower()

    if "sub-pj" in text:
        return 1.0

    return distill_first_scalar(value)


def distill_throughput_gbps(value):
    """
    Convert practical throughput strings into an abstract Gbit/s measurement.
    """
    if pd.isna(value):
        return None

    text = str(value)
    number = distill_first_scalar(text)

    if number is None:
        return None

    if "Tb" in text or "Tb/s" in text:
        return number * 1000

    if "Gb" in text or "Gb/s" in text or "GbE" in text or "Gbit" in text:
        return number

    return None


# =============================================================================
# Artifact Generation Logic
# =============================================================================

def visualize_physical_media_state(data):
    """
    Render qualitative physical-media rows as a pristine table artifact.
    """
    fig, ax = plt.subplots(figsize=(9, 3))
    ax.axis("off")

    table = ax.table(
        cellText=data.values,
        colLabels=data.columns,
        loc="center",
        cellLoc="left",
    )

    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 1.8)

    # Style the definitional boundary (headers)
    for (row, col), cell in table.get_celld().items():
        if row == 0:
            cell.set_text_props(fontweight='bold', color='white')
            cell.set_facecolor('#348ABD')

    plt.title("Abstract Formalism: Physical Media Summary", fontsize=14, fontweight='bold', pad=15)
    preserve_visual_artifact("physical_media_summary_table.png")


def visualize_atomicity_sensitivity_space(data):
    """
    How do you arrange things described in different ways into a kind of space?
    Plot Pr_atomic upper bound versus n, grouped by structural parameter q.
    """
    df = data.copy()

    df["q"] = pd.to_numeric(df["q"], errors="coerce")
    df["n"] = pd.to_numeric(df["n"], errors="coerce")
    df["Pr_atomic_numeric"] = df["Pr_atomic"].apply(distill_probability_bound)

    plt.figure(figsize=(11, 7))

    for q_value, group in df.groupby("q"):
        group = group.sort_values("n")

        plt.plot(
            group["n"],
            group["Pr_atomic_numeric"],
            marker="o",
            markersize=9,
            linewidth=2.5,
            alpha=0.85,
            label=f"q = {q_value:g}",
        )

        for _, row in group.iterrows():
            plt.annotate(
                str(row["Pr_atomic"]),
                xy=(row["n"], row["Pr_atomic_numeric"]),
                xytext=(6, 6),
                textcoords="offset points",
                fontsize=9,
                fontweight='bold',
            )

    plt.title("Atomicity Sensitivity Space: Pr_atomic Upper Bound vs Topology n", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("n (Number of Required Coupled Steps)", fontsize=12)
    plt.ylabel("Pr_atomic Upper Bound", fontsize=12)
    plt.ylim(0, 1.05)
    plt.grid(True, alpha=0.4, linestyle='--')
    plt.legend(title="Parameter q", loc="best", frameon=True, shadow=True)

    preserve_visual_artifact("atomicity_sensitivity_pr_atomic_vs_n.png")


def visualize_structural_header_overhead(data):
    """Plot abstract header overhead across different protocols."""
    df = data.copy()

    df["Header overhead numeric"] = df["Header overhead"].apply(distill_percentage)
    df = df.sort_values("Header overhead numeric", ascending=True)

    plt.figure(figsize=(11, 7))

    bars = plt.barh(
        df["Protocol"],
        df["Header overhead numeric"],
        color="#348ABD",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    for bar, value in zip(bars, df["Header overhead"]):
        plt.text(
            bar.get_width() + 1,
            bar.get_y() + bar.get_height() / 2,
            str(value),
            va="center",
            fontsize=10,
            fontweight='bold',
        )

    plt.title("Structural Efficiency: Header Overhead for 64-byte Payload", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Header Overhead (%)", fontsize=12)
    plt.ylabel("Protocol Framework", fontsize=12)
    plt.grid(True, axis="x", alpha=0.4, linestyle='--')

    preserve_visual_artifact("header_overhead_64b_payload.png")


def visualize_unsourced_failure_metrics(data):
    """
    Plot only percentage-based unsourced failure/loss claims.
    """
    df = data.copy()

    df["Value numeric"] = df["Value"].apply(distill_percentage)

    percent_df = df[
        df["Value"].astype(str).str.contains("%", regex=False)
    ].copy()

    percent_df = percent_df.sort_values("Value numeric", ascending=True)

    plt.figure(figsize=(11, 7))

    bars = plt.barh(
        percent_df["Metric"],
        percent_df["Value numeric"],
        color="#E24A33",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    for bar, value in zip(bars, percent_df["Value"]):
        plt.text(
            bar.get_width() + 1.5,
            bar.get_y() + bar.get_height() / 2,
            str(value),
            va="center",
            fontsize=10,
            fontweight='bold',
        )

    plt.title("Topological Failure/Loss Metrics (Unsourced Limits)", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Claimed Failure Share (%)", fontsize=12)
    plt.ylabel("Metric Paradigm", fontsize=12)
    plt.xlim(0, 100)
    plt.grid(True, axis="x", alpha=0.4, linestyle='--')

    preserve_visual_artifact("failure_loss_metrics_unsourced_percentages.png")


def visualize_crc_scope_boundary(data):
    """
    Render the CRC-scope claim separately as an abstract boundary.
    '> 2^32' is not directly comparable to the percentage rows.
    """
    crc_rows = data[
        data["Metric"].astype(str).str.contains("CRC", case=False, regex=False)
    ]

    if crc_rows.empty:
        return

    fig, ax = plt.subplots(figsize=(9, 2.5))
    ax.axis("off")

    table = ax.table(
        cellText=crc_rows.values,
        colLabels=crc_rows.columns,
        loc="center",
        cellLoc="left",
    )

    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 1.8)

    for (row, col), cell in table.get_celld().items():
        if row == 0:
            cell.set_text_props(fontweight='bold', color='white')
            cell.set_facecolor('#348ABD')

    plt.title("Abstract Boundary: End-to-end CRC Scope Claim", fontsize=14, fontweight='bold', pad=15)
    preserve_visual_artifact("failure_loss_crc_scope_note.png")


def visualize_energy_efficiency_claims(data):
    """Plot distilled energy-per-bit claims."""
    df = data.copy()

    energy_df = df[
        df["Value"].astype(str).str.contains("pJ", case=False, regex=False)
    ].copy()

    if energy_df.empty:
        return

    energy_df["Energy pJ per bit"] = energy_df["Value"].apply(distill_energy_target)

    plt.figure(figsize=(11, 7))

    bars = plt.bar(
        energy_df["Claim"],
        energy_df["Energy pJ per bit"],
        color="#988ED5",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    for bar, value in zip(bars, energy_df["Value"]):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.05,
            str(value),
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight='bold',
            bbox=dict(facecolor='white', alpha=0.7, edgecolor='none', pad=2)
        )

    plt.title("Computational Efficiency: Energy-per-bit Claims", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Structural Claim", fontsize=12)
    plt.ylabel("Visual Upper Target (pJ/bit)", fontsize=12)
    plt.xticks(rotation=20, ha="right", fontsize=11)
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    preserve_visual_artifact("energy_per_bit_claims.png")


def visualize_security_latency_overhead(data):
    """Plot security-overhead latency bounds in the abstract space."""
    df = data.copy()

    latency_df = df[
        df["Value"].astype(str).str.contains("ns", case=False, regex=False)
    ].copy()

    if latency_df.empty:
        return

    latency_df["Latency ns"] = latency_df["Value"].apply(distill_latency_ns)

    plt.figure(figsize=(10, 6))

    bars = plt.bar(
        latency_df["Claim"],
        latency_df["Latency ns"],
        color="#FBC15E",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    for bar, value in zip(bars, latency_df["Value"]):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 2,
            str(value),
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight='bold',
        )

    plt.title("Architectural Overhead: Security Latency Claim", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Structural Claim", fontsize=12)
    plt.ylabel("Latency Bound (ns)", fontsize=12)
    plt.xticks(rotation=0, fontsize=11)
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    preserve_visual_artifact("security_overhead_latency_claim.png")


def visualize_abstract_latency_claims(data):
    """Plot OAE latency bounds arranged in our topological space."""
    df = data.copy()

    latency_df = df[
        df["Value"].astype(str).str.contains("ns", case=False, regex=False)
    ].copy()

    if latency_df.empty:
        return

    latency_df["Latency ns"] = latency_df["Value"].apply(distill_latency_ns)
    latency_df = latency_df.sort_values("Latency ns", ascending=True)

    plt.figure(figsize=(11, 6))

    bars = plt.barh(
        latency_df["Claim"],
        latency_df["Latency ns"],
        color="#8EBA42",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    for bar, value in zip(bars, latency_df["Value"]):
        plt.text(
            bar.get_width() + 2,
            bar.get_y() + bar.get_height() / 2,
            str(value),
            va="center",
            fontsize=10,
            fontweight='bold',
        )

    plt.title("Topological Bounds: OAE Latency Claims", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Latency Bound (ns)", fontsize=12)
    plt.ylabel("Structural Claim", fontsize=12)
    plt.grid(True, axis="x", alpha=0.4, linestyle='--')

    preserve_visual_artifact("oae_latency_claims_ns.png")


def visualize_computational_throughput_claims(data):
    """Plot single-value throughput / line-rate claims extracted to abstract scalar space."""
    df = data.copy()

    df["Throughput Gbit/s"] = df["Value"].apply(distill_throughput_gbps)

    throughput_df = df.dropna(subset=["Throughput Gbit/s"]).copy()
    throughput_df = throughput_df.sort_values("Throughput Gbit/s", ascending=True)

    if throughput_df.empty:
        return

    plt.figure(figsize=(11, 7))

    bars = plt.barh(
        throughput_df["Claim"],
        throughput_df["Throughput Gbit/s"],
        color="#348ABD",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    for bar, value in zip(bars, throughput_df["Value"]):
        plt.text(
            bar.get_width() + 15,
            bar.get_y() + bar.get_height() / 2,
            str(value),
            va="center",
            fontsize=10,
            fontweight='bold',
        )

    plt.title("Computational Power: OAE Throughput / Line-rate Claims", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Throughput or Line-rate Reference (Gbit/s)", fontsize=12)
    plt.ylabel("Structural Claim", fontsize=12)
    plt.grid(True, axis="x", alpha=0.4, linestyle='--')

    preserve_visual_artifact("oae_throughput_claims_gbps.png")


def visualize_supported_link_topologies(data):
    """Plot supported link rates defining the operational boundaries."""
    df = data.copy()

    link_rows = df[
        df["Claim"].astype(str).str.contains("Supported link rates", case=False, regex=False)
    ]

    if link_rows.empty:
        return

    value = link_rows.iloc[0]["Value"]
    rates = distill_all_scalars(value)

    if not rates:
        return

    labels = [f"{int(rate)}G" for rate in rates]

    plt.figure(figsize=(10, 6))

    bars = plt.bar(
        labels,
        rates,
        color="#E24A33",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    for bar, rate in zip(bars, rates):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 10,
            f"{int(rate)}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight='bold',
        )

    plt.title("Operational Boundaries: Supported OAE Link Rates", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Lane Topology", fontsize=12)
    plt.ylabel("Capacity (Gbit/s)", fontsize=12)
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    preserve_visual_artifact("oae_supported_link_rates_gbps.png")


# =============================================================================
# Main Orchestration
# =============================================================================

def main():
    """Run the complete exploration and generation pipeline."""
    print("\n" + "=" * 80)
    print("Computational Universe Explorer: Cost-of-FITO Dynamics")
    print("=" * 80)

    # Ingest historical records
    physical_media = ingest_computational_record(PHYSICAL_MEDIA_RECORD)
    atomicity = ingest_computational_record(ATOMICITY_RECORD)
    energy_power = ingest_computational_record(ENERGY_POWER_RECORD)
    header_overhead = ingest_computational_record(HEADER_OVERHEAD_RECORD)
    failure_loss = ingest_computational_record(FAILURE_LOSS_RECORD)
    oae_claims = ingest_computational_record(OAE_CLAIMS_RECORD)

    print("\n" + "=" * 80)
    print("Crystallizing artifacts into solid visual forms...")
    print("=" * 80)

    # Generate artifacts
    visualize_physical_media_state(physical_media)
    visualize_atomicity_sensitivity_space(atomicity)
    visualize_energy_efficiency_claims(energy_power)
    visualize_security_latency_overhead(energy_power)
    visualize_structural_header_overhead(header_overhead)
    visualize_unsourced_failure_metrics(failure_loss)
    visualize_crc_scope_boundary(failure_loss)
    visualize_abstract_latency_claims(oae_claims)
    visualize_computational_throughput_claims(oae_claims)
    visualize_supported_link_topologies(oae_claims)

    print("\n" + "=" * 80)
    print("Exploration complete. All thoughts crystallized successfully.")
    print(f"Solid artifacts housed in: {ARTIFACT_DIR}/")
    print("=" * 80)


if __name__ == "__main__":
    main()