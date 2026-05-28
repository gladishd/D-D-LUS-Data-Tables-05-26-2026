#!/usr/bin/env python3
"""
OAE / FLP2 Systemic Invariants & Temporal Boundaries Visualizer

This script processes the execution histories of the Aloha retransmission collapse
and the formal resolution properties of Shannon Slots. It translates these qualitative
and structural invariants into a consistent visual namespace, exploring the
thermodynamic limitations of unbounded retries and the necessity of synthetic causality.

Place this script in the same folder as:
    oae_flp2_page_4_of_11_figure_caption.csv
    oae_flp2_page_4_of_11_shannon_slot_properties.csv

Then run:
    python3 pandas_plotly_graph_oae_flp2_page_4_tables.py
"""

import textwrap
from pathlib import Path
from typing import Any

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio


# Establish a consistent aesthetic order for all visual manifestations.
pio.templates.default = "plotly_white"

SYSTEMIC_FONT = {
    "family": "sans-serif",
    "size": 14,
    "color": "#2c3e50",
}

COLOR_PALETTE = [
    "#3498db",
    "#e74c3c",
    "#2ecc71",
    "#9b59b6",
    "#f1c40f",
    "#34495e",
]

SCRIPT_DIR = Path(__file__).parent.resolve()
ARTIFACT_NAMESPACE_DIR = SCRIPT_DIR / "plots"
ARTIFACT_NAMESPACE_DIR.mkdir(exist_ok=True)

FIGURE_CAPTION_HISTORY = (
    SCRIPT_DIR
    / "oae_flp2_page_4_of_11_figure_caption.csv"
)

SHANNON_SLOT_HISTORY = (
    SCRIPT_DIR
    / "oae_flp2_page_4_of_11_shannon_slot_properties.csv"
)


def integrate_data_histories(file_path: Path) -> pd.DataFrame:
    """
    Reads a CSV file to establish a continuous integration of data histories
    into a consistent operational namespace.

    We avoid intrinsically weird reads by ensuring the local physical path exists
    before attempting ingestion.
    """
    if not file_path.exists():
        raise FileNotFoundError(
            "Could not establish temporal order. "
            f"Missing required history: {file_path.name}. "
            "Ensure it resides in the continuous integration folder alongside "
            f"this script: {SCRIPT_DIR}"
        )

    return pd.read_csv(file_path)


def output_ontological_summary(
    file_name: str,
    state_history: pd.DataFrame,
) -> None:
    """
    Analyzes the shape and structure of the dataset before graph construction.
    """
    print("\n" + "=" * 90)
    print(f"Ontology Extract: {file_name}")
    print("=" * 90)

    print("Dimensionality (Shape):", state_history.shape)
    print("Abstract Data Types (Columns):", state_history.columns.tolist())

    print("\nInitial Temporal State:")
    print(state_history.head())

    print("\nThermodynamic & Systemic Summaries:")
    print(state_history.describe(include="all"))

    print("\nEntropy / Missing values:")
    print(state_history.isnull().sum())


def enforce_semantic_boundaries(
    value: Any,
    width: int = 60,
) -> str:
    """
    Wraps long textual states into strict visual limits, ensuring hierarchical
    emergence is preserved on the resulting UI canvas.
    """
    if pd.isna(value):
        return ""

    return "<br>".join(
        textwrap.wrap(
            str(value),
            width=width,
            break_long_words=False,
        )
    )


def write_html_artifact(
    fig: go.Figure,
    filename: str,
) -> None:
    """
    Materializes an interactive Plotly artifact into the local plots namespace.
    """
    output_path = ARTIFACT_NAMESPACE_DIR / filename
    fig.write_html(output_path)
    print(f"Artifact materialized: {output_path}")


def visualize_aloha_thermodynamic_collapse(
    state_history: pd.DataFrame,
) -> None:
    """
    Render the single-row figure-caption table as an explanatory Plotly card.

    The qualitative card visualizes the breakdown of consensus when temporal
    order fails and retransmission loops consume the channel.
    """
    if state_history.empty:
        raise ValueError("Figure-caption history is empty; cannot render card.")

    actor_state = state_history.iloc[0]

    title = str(actor_state["figure_or_caption"])
    source = str(actor_state["source"])
    legend = str(actor_state["legend"])
    claim = str(actor_state["claim"])

    fig = go.Figure()

    fig.add_annotation(
        x=0.5,
        y=0.88,
        text=f"<b>{enforce_semantic_boundaries(title, 80)}</b>",
        showarrow=False,
        font={
            "size": 24,
            "color": "#c0392b",
        },
        align="center",
    )

    fig.add_annotation(
        x=0.5,
        y=0.55,
        text=(
            "<span style='color:#7f8c8d'><b>Source:</b></span> "
            f"{enforce_semantic_boundaries(source, 80)}<br><br>"
            "<span style='color:#7f8c8d'><b>Legend:</b></span> "
            f"{enforce_semantic_boundaries(legend, 80)}<br><br>"
            "<span style='color:#7f8c8d'><b>Claim:</b></span> "
            f"{enforce_semantic_boundaries(claim, 90)}"
        ),
        showarrow=False,
        font={
            "size": 15,
            "color": "#2c3e50",
        },
        align="left",
        bordercolor="rgba(44, 62, 80, 0.2)",
        borderwidth=2,
        borderpad=25,
        bgcolor="#fdfdfd",
    )

    fig.add_annotation(
        x=0.5,
        y=0.12,
        text=(
            "<i>Interpretive frame: The thermodynamic limitations of data "
            "movement are breached when unbounded retry feedback consumes the "
            "very execution channel it attempts to recover.</i>"
        ),
        showarrow=False,
        font={
            "size": 14,
            "color": "#e67e22",
        },
        align="center",
    )

    fig.update_xaxes(
        visible=False,
        range=[0, 1],
    )

    fig.update_yaxes(
        visible=False,
        range=[0, 1],
    )

    fig.update_layout(
        title={
            "text": "Synthetic Causality Failure: Aloha Retransmission Catastrophe",
            "font": {
                "size": 18,
                "color": "#34495e",
            },
        },
        width=1100,
        height=650,
        margin={
            "l": 60,
            "r": 60,
            "t": 80,
            "b": 60,
        },
        plot_bgcolor="#f8f9fa",
        paper_bgcolor="#f8f9fa",
        font=SYSTEMIC_FONT,
    )

    write_html_artifact(
        fig,
        "oae_flp2_page_4_aloha_retransmission_caption_card.html",
    )


def visualize_shannon_slot_invariants(
    state_history: pd.DataFrame,
) -> None:
    """
    Render Shannon Slot properties as a categorical presence chart.

    Each row represents a strict semantic invariant required for consensus.
    The magnitude is fixed, visualizing the presence of necessary resolution
    constraints rather than a measured scalar.
    """
    plot_state = state_history.copy()
    plot_state["presence"] = 1

    plot_state["annotation"] = plot_state.apply(
        lambda row: (
            f"<b>{row['property']}</b><br>"
            f"{enforce_semantic_boundaries(row['description'], 70)}<br><br>"
            "<b>State / Bound:</b> "
            f"{enforce_semantic_boundaries(row['state_or_bound'], 55)}"
        ),
        axis=1,
    )

    fig = px.bar(
        plot_state,
        x="property",
        y="presence",
        text="property",
        color="property",
        color_discrete_sequence=COLOR_PALETTE,
        hover_data={
            "item": True,
            "description": True,
            "state_or_bound": True,
            "presence": False,
            "annotation": False,
        },
        title="Consensus Protocol Bounds: Shannon Slot Formal Properties",
        labels={
            "property": "Systemic Boundary",
            "presence": "Defined Invariant Presence",
        },
    )

    fig.update_traces(
        textposition="outside",
        textfont={
            "size": 13,
            "color": "#2c3e50",
        },
        hovertemplate=(
            "<span style='font-size:16px'><b>%{x}</b></span><br><br>"
            "<i>Description:</i> %{customdata[1]}<br><br>"
            "<i>State / Bound:</i> <b>%{customdata[2]}</b>"
            "<extra></extra>"
        ),
        marker_line_color="rgb(8,48,107)",
        marker_line_width=1.5,
        opacity=0.9,
    )

    fig.update_yaxes(
        range=[0, 1.4],
        showgrid=True,
        gridcolor="#ecf0f1",
    )

    fig.update_layout(
        width=1100,
        height=650,
        xaxis_tickangle=-15,
        margin={
            "l": 60,
            "r": 60,
            "t": 80,
            "b": 120,
        },
        showlegend=False,
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        font=SYSTEMIC_FONT,
    )

    write_html_artifact(
        fig,
        "oae_flp2_page_4_shannon_slot_properties_bar.html",
    )


def materialize_shannon_slot_ontology_table(
    state_history: pd.DataFrame,
) -> None:
    """
    Render the Shannon Slot properties as an interactive, readable table.

    This separates the database and application semantics so that the observer
    sees each invariant as a discrete state-bound claim.
    """
    table_state = state_history.copy()

    table_state["description"] = table_state["description"].map(
        lambda value: enforce_semantic_boundaries(value, 80)
    )

    table_state["state_or_bound"] = table_state["state_or_bound"].map(
        lambda value: enforce_semantic_boundaries(value, 60)
    )

    alternating_fill = [
        "#fdfdfd" if index % 2 == 0 else "#f2f7fa"
        for index in range(len(table_state))
    ]

    fig = go.Figure(
        data=[
            go.Table(
                header={
                    "values": [
                        "<b>Identifier</b>",
                        "<b>Systemic Property</b>",
                        "<b>Ontological Description</b>",
                        "<b>Temporal State or Bound</b>",
                    ],
                    "align": "left",
                    "height": 40,
                    "fill_color": "#2980b9",
                    "font": {
                        "color": "white",
                        "size": 14,
                        "family": "sans-serif",
                    },
                },
                cells={
                    "values": [
                        table_state["item"],
                        table_state["property"],
                        table_state["description"],
                        table_state["state_or_bound"],
                    ],
                    "align": "left",
                    "height": 75,
                    "fill_color": [alternating_fill],
                    "font": {
                        "color": "#2c3e50",
                        "size": 13,
                        "family": "sans-serif",
                    },
                    "line_color": "#bdc3c7",
                },
                columnwidth=[70, 180, 560, 300],
            )
        ]
    )

    fig.update_layout(
        title={
            "text": "Hierarchical Emergence: Shannon Slot State & Bound Summary",
            "font": {
                "size": 18,
                "color": "#34495e",
            },
        },
        width=1200,
        height=550,
        margin={
            "l": 40,
            "r": 40,
            "t": 80,
            "b": 40,
        },
        paper_bgcolor="#ffffff",
        font=SYSTEMIC_FONT,
    )

    write_html_artifact(
        fig,
        "oae_flp2_page_4_shannon_slot_state_bounds_table.html",
    )


def visualize_systemic_convergence(
    caption_history: pd.DataFrame,
    slot_history: pd.DataFrame,
) -> None:
    """
    Create one combined figure showing systemic evolution:

    1. Unbounded retransmission catastrophe.
    2. Bilateral resolution.
    3. Bounded completion.
    4. Informative silence.
    """
    if caption_history.empty:
        raise ValueError("Caption history is empty; cannot render convergence view.")

    actor_state = caption_history.iloc[0]

    categories = [
        "Unbounded Retransmission Collapse",
        "Bilateral Resolution",
        "Bounded Completion",
        "Informative Silence",
    ]

    values = [1, 1, 1, 1]

    hover_text = [
        enforce_semantic_boundaries(actor_state["claim"], 90),
    ]

    for _, row in slot_history.iterrows():
        hover_text.append(
            f"{enforce_semantic_boundaries(row['description'], 80)}<br><br>"
            "<b>State / Bound:</b> "
            f"{enforce_semantic_boundaries(row['state_or_bound'], 60)}"
        )

    fig = px.bar(
        x=categories,
        y=values,
        text=categories,
        color=categories,
        color_discrete_sequence=[
            "#c0392b",
            "#16a085",
            "#2980b9",
            "#8e44ad",
        ],
        title=(
            "Forward Time Execution: From Retransmission Collapse "
            "to Deterministic Resolution"
        ),
        labels={
            "x": "Protocol Emergence",
            "y": "Conceptual Presence",
        },
    )

    fig.update_traces(
        textposition="outside",
        textfont={
            "size": 13,
            "color": "#2c3e50",
        },
        customdata=hover_text,
        hovertemplate=(
            "<span style='font-size:16px'><b>%{x}</b></span><br><br>"
            "%{customdata}"
            "<extra></extra>"
        ),
        marker_line_color="black",
        marker_line_width=1.5,
        opacity=0.9,
    )

    fig.update_yaxes(
        range=[0, 1.4],
        showgrid=True,
        gridcolor="#ecf0f1",
    )

    fig.update_layout(
        width=1200,
        height=700,
        xaxis_tickangle=-20,
        margin={
            "l": 60,
            "r": 60,
            "t": 90,
            "b": 150,
        },
        showlegend=False,
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        font=SYSTEMIC_FONT,
    )

    write_html_artifact(
        fig,
        "oae_flp2_page_4_combined_semantic_summary.html",
    )


def main() -> None:
    """
    Initializes the local data reads and coordinates deterministic output
    artifacts representing the OAE / FLP2 states.
    """
    print("\n" + "=" * 90)
    print("Orchestrating visual manifestations of the consensus execution history...")
    print("=" * 90)
    print(f"Execution Namespace: {SCRIPT_DIR}")
    print(f"Artifact Namespace: {ARTIFACT_NAMESPACE_DIR}")

    caption_state = integrate_data_histories(FIGURE_CAPTION_HISTORY)
    slot_state = integrate_data_histories(SHANNON_SLOT_HISTORY)

    output_ontological_summary(
        FIGURE_CAPTION_HISTORY.name,
        caption_state,
    )

    output_ontological_summary(
        SHANNON_SLOT_HISTORY.name,
        slot_state,
    )

    visualize_aloha_thermodynamic_collapse(caption_state)
    visualize_shannon_slot_invariants(slot_state)
    materialize_shannon_slot_ontology_table(slot_state)
    visualize_systemic_convergence(caption_state, slot_state)

    print("\n" + "=" * 90)
    print("Systemic alignment complete. All artifacts generated successfully.")
    print(f"Artifacts continuously integrated into: {ARTIFACT_NAMESPACE_DIR}")
    print("=" * 90)


if __name__ == "__main__":
    main()