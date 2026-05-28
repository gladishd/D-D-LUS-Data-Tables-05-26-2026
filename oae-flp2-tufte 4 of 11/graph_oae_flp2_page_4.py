#!/usr/bin/env python3
"""
OAE / FLP2 Systemic Invariants & Temporal Boundaries Visualizer

This script processes the execution histories of the Aloha retransmission collapse
and the formal resolution properties of Shannon Slots. It translates these qualitative
and structural invariants into a consistent visual namespace, exploring the
thermodynamic limitations of unbounded retries and the necessity of synthetic causality.

Place this script in the continuous integration folder alongside:
    oae_flp2_page_4_of_11_figure_caption.csv
    oae_flp2_page_4_of_11_shannon_slot_properties.csv

Then run:
    python graph_oae_flp2_page_4.py

Materialized Artifacts:
    oae_flp2_page_4_summary_card.png
    oae_flp2_page_4_shannon_slot_properties.png
"""

from __future__ import annotations

import textwrap
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# Establish a consistent aesthetic order for all visualizations, reflecting
# the need for a holistic approach to determinism and presentation.
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams.update({
    'font.family': 'sans-serif',
    'figure.facecolor': '#f8f9fa',
    'axes.facecolor': '#ffffff',
    'text.color': '#2c3e50',
    'axes.labelcolor': '#34495e',
})

SCRIPT_DIR = Path(__file__).resolve().parent

FIGURE_CAPTION_HISTORY = SCRIPT_DIR / "oae_flp2_page_4_of_11_figure_caption.csv"
SHANNON_SLOT_HISTORY = SCRIPT_DIR / "oae_flp2_page_4_of_11_shannon_slot_properties.csv"

SUMMARY_ARTIFACT = SCRIPT_DIR / "oae_flp2_page_4_summary_card.png"
PROPERTIES_ARTIFACT = SCRIPT_DIR / "oae_flp2_page_4_shannon_slot_properties.png"


def integrate_data_histories(path: Path) -> pd.DataFrame:
    """
    Reads a CSV file to establish a continuous integration of data histories
    into a consistent operational namespace.
    """
    if not path.exists():
        raise FileNotFoundError(
            f"Could not establish temporal order. Missing required history: {path.name}"
        )

    return pd.read_csv(path)


def output_ontological_summary(name: str, df: pd.DataFrame) -> None:
    """
    Analyzes the shape and structure of the dataset to ensure we aren't
    building our subsequent ontological definitions on quicksand.
    """
    print("\n" + "=" * 80)
    print(f"ONTOLOGY EXTRACT: {name}")
    print("=" * 80)
    print("Dimensionality (Shape):", df.shape)
    print("Abstract Data Types (Columns):", df.columns.tolist())
    print("\nInitial Temporal State:")
    print(df.head())
    print("\nEntropy / Missing values:")
    print(df.isnull().sum())


def enforce_semantic_boundaries(text: object, width: int = 72) -> str:
    """
    Wraps long textual states into strict visual limits, ensuring
    hierarchical emergence is preserved on the resulting UI canvas.
    """
    if pd.isna(text):
        return ""

    return "\n".join(textwrap.wrap(str(text), width=width))


def materialize_semantic_boundary(
    ax,
    x: float,
    y: float,
    width: float,
    height: float,
    title: str,
    body: str,
    title_size: int = 12,
    body_size: int = 9,
    edgecolor: str = "#bdc3c7",
    facecolor: str = "#ffffff"
) -> None:
    """
    Constructs a semantic boundary (text box) in axis coordinates, representing
    a defined invariant or conceptual boundary in the visualization.
    """
    box = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle="round,pad=0.03,rounding_size=0.04",
        linewidth=1.5,
        edgecolor=edgecolor,
        facecolor=facecolor,
        alpha=0.95,
        zorder=2
    )
    ax.add_patch(box)

    # Hierarchical emergence of the title
    ax.text(
        x + 0.03,
        y + height - 0.05,
        title,
        ha="left",
        va="top",
        fontsize=title_size,
        fontweight="bold",
        color="#2980b9",
        zorder=3
    )

    # Subordinate ontological description
    ax.text(
        x + 0.03,
        y + height - 0.12,
        body,
        ha="left",
        va="top",
        fontsize=body_size,
        linespacing=1.35,
        color="#34495e",
        zorder=3
    )


def visualize_aloha_thermodynamic_collapse(caption_df: pd.DataFrame, output_path: Path) -> None:
    """
    Render the single-row figure-caption table as an explanatory Plotly card.

    The universe is likely in a vast number of partial orders; this qualitative
    card visualizes the breakdown of consensus when temporal order fails and
    retransmission loops consume the channel.
    """
    actor_state = caption_df.iloc[0]

    page = actor_state.get("page", "")
    figure_or_caption = actor_state.get("figure_or_caption", "")
    source = actor_state.get("source", "")
    legend = actor_state.get("legend", "")
    claim = actor_state.get("claim", "")

    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(
        0.5,
        0.94,
        "Synthetic Causality Failure: Aloha Retransmission Catastrophe",
        ha="center",
        va="center",
        fontsize=18,
        fontweight="bold",
        color="#c0392b"
    )

    ax.text(
        0.5,
        0.895,
        f"Temporal Frame: {page}   |   Source Origin: {source}",
        ha="center",
        va="center",
        fontsize=10,
        color="#7f8c8d"
    )

    materialize_semantic_boundary(
        ax=ax,
        x=0.07,
        y=0.66,
        width=0.86,
        height=0.17,
        title="Figure / Caption",
        body=enforce_semantic_boundaries(figure_or_caption, width=95),
        title_size=12,
        body_size=10,
    )

    materialize_semantic_boundary(
        ax=ax,
        x=0.07,
        y=0.43,
        width=0.86,
        height=0.17,
        title="Legend",
        body=enforce_semantic_boundaries(legend, width=95),
        title_size=12,
        body_size=10,
    )

    materialize_semantic_boundary(
        ax=ax,
        x=0.07,
        y=0.12,
        width=0.86,
        height=0.25,
        title="Systemic Claim",
        body=enforce_semantic_boundaries(claim, width=90),
        title_size=12,
        body_size=10,
        edgecolor="#e74c3c",
        facecolor="#fdfdfd"
    )

    ax.text(
        0.5,
        0.045,
        "Interpretive frame: The thermodynamic limitations of data movement are breached when "
        "unbounded retry feedback consumes the very execution channel it attempts to recover.",
        ha="center",
        va="center",
        fontsize=9,
        style="italic",
        color="#e67e22"
    )

    fig.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close(fig)


def visualize_shannon_slot_invariants(properties_df: pd.DataFrame, output_path: Path) -> None:
    """
    Visualize Shannon-slot properties as a causal-state diagram.

    Each node represents a strict semantic invariant required for consensus:
      1. Bilateral resolution
      2. Bounded completion
      3. Informative silence

    The plot renders them as a left-to-right synthetic causality pipeline.
    """
    df = properties_df.copy()
    df["item"] = pd.to_numeric(df["item"], errors="coerce")

    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(
        0.5,
        0.94,
        "Consensus Protocol Bounds: From Ambiguous Contention to Bilateral Resolution",
        ha="center",
        va="center",
        fontsize=17,
        fontweight="bold",
        color="#2c3e50"
    )

    box_width = 0.27
    box_height = 0.42
    y = 0.34
    x_positions = [0.03, 0.365, 0.70]

    # Establish a color progression to visualize hierarchical emergence
    color_progression = ["#e74c3c", "#f39c12", "#27ae60"]

    for index, (_, row) in enumerate(df.iterrows()):
        x = x_positions[index]
        item = row.get("item", index + 1)
        prop = row.get("property", "")
        description = row.get("description", "")
        state_or_bound = row.get("state_or_bound", "")

        title = f"{int(item)}. {prop}"
        body = (
            f"{enforce_semantic_boundaries(description, width=38)}\n\n"
            f"State / bound:\n{enforce_semantic_boundaries(state_or_bound, width=38)}"
        )

        materialize_semantic_boundary(
            ax=ax,
            x=x,
            y=y,
            width=box_width,
            height=box_height,
            title=title,
            body=body,
            title_size=11,
            body_size=9,
            edgecolor=color_progression[index % len(color_progression)]
        )

        if index < len(x_positions) - 1:
            arrow = FancyArrowPatch(
                (x + box_width + 0.01, y + box_height / 2),
                (x_positions[index + 1] - 0.01, y + box_height / 2),
                arrowstyle="simple,head_width=8,head_length=10",
                mutation_scale=15,
                linewidth=1.2,
                color="#7f8c8d",
                zorder=1
            )
            ax.add_patch(arrow)

    # Theoretical context annotations below the causal pipeline
    ax.text(
        0.165,
        0.24,
        "Pseudo-entanglement collapses to a shared outcome",
        ha="center",
        va="center",
        fontsize=9,
        style="italic",
        color="#7f8c8d"
    )

    ax.text(
        0.50,
        0.24,
        "Forward time execution is bounded by Δ",
        ha="center",
        va="center",
        fontsize=9,
        style="italic",
        color="#7f8c8d"
    )

    ax.text(
        0.835,
        0.24,
        "Silence is a deterministic state, not an epistemic void",
        ha="center",
        va="center",
        fontsize=9,
        style="italic",
        color="#7f8c8d"
    )

    ax.text(
        0.5,
        0.09,
        (
            "Systemic reading: The Shannon slot replaces unbounded FITO ambiguity with a "
            "strictly bounded, bilateral state transition."
        ),
        ha="center",
        va="center",
        fontsize=11,
        fontweight="bold",
        color="#34495e"
    )

    fig.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    """
    Initializes the non-blocking read of data stores and coordinates the orchestration
    of all deterministic output artifacts representing the OAE / FLP2 states.
    """
    caption_state = integrate_data_histories(FIGURE_CAPTION_HISTORY)
    properties_state = integrate_data_histories(SHANNON_SLOT_HISTORY)

    output_ontological_summary(FIGURE_CAPTION_HISTORY.name, caption_state)
    output_ontological_summary(SHANNON_SLOT_HISTORY.name, properties_state)

    visualize_aloha_thermodynamic_collapse(caption_state, SUMMARY_ARTIFACT)
    visualize_shannon_slot_invariants(properties_state, PROPERTIES_ARTIFACT)

    print("\n" + "=" * 80)
    print("SYSTEMIC ALIGNMENT COMPLETE")
    print("=" * 80)
    print(f"Artifact materialized: {SUMMARY_ARTIFACT.name}")
    print(f"Artifact materialized: {PROPERTIES_ARTIFACT.name}")


if __name__ == "__main__":
    main()