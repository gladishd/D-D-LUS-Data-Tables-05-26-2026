#!/usr/bin/env python3
"""
Computational Artifact Explorer: Cost-of-FITO Dynamics (Scripted Implementation)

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

COMPUTATIONAL_RECORDS = {
    "physical_media": BASE_DIR / "cost_of_fito_page_24_physical_media.csv",
    "atomicity": BASE_DIR / "cost_of_fito_page_5_atomicity_sensitivity.csv",
    "energy_power": BASE_DIR / "cost_of_fito_page_24_energy_power_claims.csv",
    "header_overhead": BASE_DIR / "cost_of_fito_page_24_header_overhead_64b_payload.csv",
    "failure_loss": BASE_DIR / "cost_of_fito_page_24_failure_loss_metrics_unsourced.csv",
    "oae_claims": BASE_DIR / "cost_of_fito_page_24_oae_quantitative_claims.csv",
}

# =============================================================================
# Shared Ingestion / Abstraction Logic
# =============================================================================

def ingest_computational_record(path: Path) -> pd.DataFrame:
    """
    Read a historical record and verbalize its basic diagnostics.
    Verbalizing these underlying statistics sort of helps me make those thoughts
    more concrete so I can build on them in a more effective way.
    """
    if not path.exists():
        raise FileNotFoundError(f"Missing computational record: {path}")

    df = pd.read_csv(path)

    print("\n" + "=" * 80)
    print(f"Crystallizing Dataset: {path.name}")
    print("=" * 80)
    print("Dimensional Shape:", df.shape)
    print("Abstract Metrics:", df.columns.tolist())
    print("\nInitial foundational rows:")
    print(df.head())
    print("\nMissing structural values:")
    print(df.isnull().sum())

    return df


def preserve_visual_artifact(filename: str) -> None:
    """Solidify the active matplotlib figure into an archival artifact."""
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
        '<= 0.368'      -> 0.368
        '< 100 ns'      -> 100
        '6.3%'          -> 6.3
        '1.6 Tb/s'      -> 1.6
        '100, 400, 800' -> 100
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


def distill_energy_target(value):
    """
    Convert practical energy strings into an abstract pJ/bit target.

    '< 2 pJ/bit' -> 2.0
    'sub-pJ'     -> 1.0 (as a conceptual visual upper-bound proxy)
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

    '200 Gb/s'          -> 200
    '1.6 Tb/s per lane' -> 1600
    '100 GbE ...'       -> 100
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

def visualize_abstract_table_state(df: pd.DataFrame, title: str, filename: str, figsize=(9, 3.5)) -> None:
    """Render a qualitative state space as a pristine table artifact."""
    fig, ax = plt.subplots(figsize=figsize)
    ax.axis("off")

    table = ax.table(
        cellText=df.values,
        colLabels=df.columns,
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

    plt.title(title, fontsize=14, fontweight='bold', pad=15)
    preserve_visual_artifact(filename)


def visualize_atomicity_sensitivity_space(df: pd.DataFrame) -> None:
    """
    How do you arrange things described in different ways into a kind of space?
    Plot Pr_atomic upper bound versus topology n, grouped by structural parameter q.
    """
    data = df.copy()

    data["q"] = pd.to_numeric(data["q"], errors="coerce")
    data["n"] = pd.to_numeric(data["n"], errors="coerce")
    data["Pr_atomic_numeric"] = data["Pr_atomic"].apply(distill_first_scalar)

    plt.figure(figsize=(11, 7))

    for q_value, group in data.groupby("q"):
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


def visualize_structural_header_overhead(df: pd.DataFrame) -> None:
    """Plot abstract header overhead across different protocols."""
    data = df.copy()

    data["Header overhead numeric"] = data["Header overhead"].apply(distill_first_scalar)
    data = data.sort_values("Header overhead numeric", ascending=True)

    plt.figure(figsize=(11, 7))

    bars = plt.barh(
        data["Protocol"],
        data["Header overhead numeric"],
        color="#348ABD",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    for bar, label in zip(bars, data["Header overhead"]):
        plt.text(
            bar.get_width() + 1,
            bar.get_y() + bar.get_height() / 2,
            str(label),
            va="center",
            fontsize=10,
            fontweight='bold',
        )

    plt.title("Structural Efficiency: Header Overhead for 64-byte Payload", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Header Overhead (%)", fontsize=12)
    plt.ylabel("Protocol Framework", fontsize=12)
    plt.grid(True, axis="x", alpha=0.4, linestyle='--')

    preserve_visual_artifact("header_overhead_64b_payload.png")


def visualize_unsourced_failure_metrics(df: pd.DataFrame) -> None:
    """Plot percentage-based unsourced failure/loss claims and boundary states."""
    data = df.copy()

    percent_data = data[
        data["Value"].astype(str).str.contains("%", regex=False)
    ].copy()

    percent_data["Value numeric"] = percent_data["Value"].apply(distill_first_scalar)
    percent_data = percent_data.sort_values("Value numeric", ascending=True)

    plt.figure(figsize=(11, 7))

    bars = plt.barh(
        percent_data["Metric"],
        percent_data["Value numeric"],
        color="#E24A33",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    for bar, label in zip(bars, percent_data["Value"]):
        plt.text(
            bar.get_width() + 1.5,
            bar.get_y() + bar.get_height() / 2,
            str(label),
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

    crc_data = data[
        data["Metric"].astype(str).str.contains("CRC", case=False, regex=False)
    ].copy()

    if not crc_data.empty:
        visualize_abstract_table_state(
            crc_data,
            "Abstract Boundary: End-to-end CRC Scope Claim",
            "failure_loss_crc_scope_note.png",
            figsize=(10, 2.5),
        )


def visualize_energy_efficiency_and_latency_bounds(df: pd.DataFrame) -> None:
    """Plot energy-per-bit and security-overhead latency claims in their respective spaces."""
    data = df.copy()

    energy_data = data[
        data["Value"].astype(str).str.contains("pJ", case=False, regex=False)
    ].copy()

    if not energy_data.empty:
        energy_data["Energy pJ per bit"] = energy_data["Value"].apply(distill_energy_target)

        plt.figure(figsize=(11, 7))

        bars = plt.bar(
            energy_data["Claim"],
            energy_data["Energy pJ per bit"],
            color="#988ED5",
            edgecolor="black",
            linewidth=1.2,
            alpha=0.9
        )

        for bar, label in zip(bars, energy_data["Value"]):
            plt.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.05,
                str(label),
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

    latency_data = data[
        data["Value"].astype(str).str.contains("ns", case=False, regex=False)
    ].copy()

    if not latency_data.empty:
        latency_data["Latency ns"] = latency_data["Value"].apply(distill_first_scalar)

        plt.figure(figsize=(10, 6))

        bars = plt.bar(
            latency_data["Claim"],
            latency_data["Latency ns"],
            color="#FBC15E",
            edgecolor="black",
            linewidth=1.2,
            alpha=0.9
        )

        for bar, label in zip(bars, latency_data["Value"]):
            plt.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 2,
                str(label),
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


def visualize_topological_latency_bounds(df: pd.DataFrame) -> None:
    """Plot OAE latency bounds arranged in our topological space."""
    data = df.copy()

    latency_data = data[
        data["Value"].astype(str).str.contains("ns", case=False, regex=False)
    ].copy()

    if latency_data.empty:
        return

    latency_data["Latency ns"] = latency_data["Value"].apply(distill_first_scalar)
    latency_data = latency_data.sort_values("Latency ns", ascending=True)

    plt.figure(figsize=(11, 6))

    bars = plt.barh(
        latency_data["Claim"],
        latency_data["Latency ns"],
        color="#8EBA42",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    for bar, label in zip(bars, latency_data["Value"]):
        plt.text(
            bar.get_width() + 2,
            bar.get_y() + bar.get_height() / 2,
            str(label),
            va="center",
            fontsize=10,
            fontweight='bold',
        )

    plt.title("Topological Bounds: OAE Latency Claims", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Latency Bound (ns)", fontsize=12)
    plt.ylabel("Structural Claim", fontsize=12)
    plt.grid(True, axis="x", alpha=0.4, linestyle='--')

    preserve_visual_artifact("oae_latency_claims_ns.png")


def visualize_computational_throughput_claims(df: pd.DataFrame) -> None:
    """Plot single-value throughput / line-rate claims extracted to abstract scalar space."""
    data = df.copy()

    data["Throughput Gbit/s"] = data["Value"].apply(distill_throughput_gbps)
    throughput_data = data.dropna(subset=["Throughput Gbit/s"]).copy()

    if throughput_data.empty:
        return

    throughput_data = throughput_data.sort_values("Throughput Gbit/s", ascending=True)

    plt.figure(figsize=(11, 7))

    bars = plt.barh(
        throughput_data["Claim"],
        throughput_data["Throughput Gbit/s"],
        color="#348ABD",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    for bar, label in zip(bars, throughput_data["Value"]):
        plt.text(
            bar.get_width() + 15,
            bar.get_y() + bar.get_height() / 2,
            str(label),
            va="center",
            fontsize=10,
            fontweight='bold',
        )

    plt.title("Computational Power: OAE Throughput / Line-rate Claims", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Throughput or Line-rate Reference (Gbit/s)", fontsize=12)
    plt.ylabel("Structural Claim", fontsize=12)
    plt.grid(True, axis="x", alpha=0.4, linestyle='--')

    preserve_visual_artifact("oae_throughput_claims_gbps.png")


def visualize_operational_link_boundaries(df: pd.DataFrame) -> None:
    """Plot supported link rates defining the operational boundaries."""
    data = df.copy()

    link_rate_rows = data[
        data["Claim"].astype(str).str.contains(
            "Supported link rates",
            case=False,
            regex=False,
        )
    ]

    if link_rate_rows.empty:
        return

    raw_value = link_rate_rows.iloc[0]["Value"]
    rates = distill_all_scalars(raw_value)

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

def main() -> None:
    """Run the complete exploration and generation pipeline."""

    # Ingest historical records
    physical_media = ingest_computational_record(COMPUTATIONAL_RECORDS["physical_media"])
    atomicity = ingest_computational_record(COMPUTATIONAL_RECORDS["atomicity"])
    energy_power = ingest_computational_record(COMPUTATIONAL_RECORDS["energy_power"])
    header_overhead = ingest_computational_record(COMPUTATIONAL_RECORDS["header_overhead"])
    failure_loss = ingest_computational_record(COMPUTATIONAL_RECORDS["failure_loss"])
    oae_claims = ingest_computational_record(COMPUTATIONAL_RECORDS["oae_claims"])

    print("\n" + "=" * 80)
    print("Crystallizing artifacts into solid visual forms...")
    print("=" * 80)

    # Generate visual artifacts
    visualize_abstract_table_state(
        physical_media,
        "Abstract Formalism: Physical Media Summary",
        "physical_media_summary_table.png",
        figsize=(9, 3.5),
    )

    visualize_atomicity_sensitivity_space(atomicity)
    visualize_energy_efficiency_and_latency_bounds(energy_power)
    visualize_structural_header_overhead(header_overhead)
    visualize_unsourced_failure_metrics(failure_loss)
    visualize_topological_latency_bounds(oae_claims)
    visualize_computational_throughput_claims(oae_claims)
    visualize_operational_link_boundaries(oae_claims)

    print("\n" + "=" * 80)
    print("Exploration complete. All thoughts crystallized successfully.")
    print(f"Solid artifacts housed in: {ARTIFACT_DIR}/")
    print("=" * 80)


if __name__ == "__main__":
    main()