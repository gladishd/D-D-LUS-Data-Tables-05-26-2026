# OAE / FLP2 Page 4 Computational Artifact Generator
#
# Place this file in the same computational space as the historical records:
#
#   oae_flp2_page_4_of_11_figure_caption.csv
#   oae_flp2_page_4_of_11_shannon_slot_properties.csv
#
# Then execute:
#
#   python graph_oae_flp2_page_4_tables.py

import os
import textwrap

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

FIGURE_CAPTION_RECORD = "oae_flp2_page_4_of_11_figure_caption.csv"
SHANNON_SLOT_RECORD = "oae_flp2_page_4_of_11_shannon_slot_properties.csv"

# We are used to the idea that there are solid objects where they kind of just sit there.
# This directory will house our solid, unchanging visual artifacts.
ARTIFACT_DIR = "computational_artifacts"


# =============================================================================
# Shared Ingestion / Abstraction Logic
# =============================================================================

def verbalize_computational_state(file_name, data):
    """
    Verbalizing these underlying statistics sort of helps me make those thoughts
    more concrete so I can build on them in a more effective way.
    """
    print("\n" + "=" * 90)
    print(f"🔹 Crystallizing Dataset: {file_name}")
    print("=" * 90)

    print("🔹 Dimensional Shape of the space:", data.shape)
    print("🔹 Abstract Metrics:", data.columns.tolist())

    print("\nInitial foundational rows:")
    print(data.head())

    print("\nSummary Statistics of the representational system:")
    print(data.describe(include="all"))

    print("\nMissing structural values:")
    print(data.isnull().sum())


def crystallize_text_representation(value, width=38):
    """Wrap long categorical text so it fits securely inside visual artifacts."""
    if pd.isna(value):
        return ""

    return "\n".join(
        textwrap.wrap(
            str(value),
            width=width,
            break_long_words=False,
        )
    )


# =============================================================================
# Artifact Generation
# =============================================================================

def visualize_shannon_slot_invariants(data):
    """
    Graph the Shannon Slot properties as a categorical bar chart.

    Since the table is abstractly definitional rather than a set of practical measurements,
    the y-axis is simply an invariant state marker: each property is present once.
    """
    plot_state = data.copy()
    plot_state["defined_invariant"] = 1

    plt.figure(figsize=(13, 8))

    bars = plt.bar(
        plot_state["property"],
        plot_state["defined_invariant"],
        color="#348ABD",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    plt.title("Abstract Formalism: Shannon Slot Properties", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Structural Property", fontsize=12)
    plt.ylabel("Defined Invariant State", fontsize=12)
    plt.ylim(0, 1.35)
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    for bar, description, state_or_bound in zip(
        bars,
        plot_state["description"],
        plot_state["state_or_bound"],
    ):
        label = (
            f"{crystallize_text_representation(description, width=34)}\n\n"
            f"State / Bound: {crystallize_text_representation(state_or_bound, width=28)}"
        )

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.03,
            label,
            ha="center",
            va="bottom",
            fontsize=9,
            bbox=dict(facecolor='white', alpha=0.8, edgecolor='none', pad=2)
        )

    plt.xticks(rotation=20, ha="right", fontsize=11)
    plt.tight_layout()

    output_path = os.path.join(
        ARTIFACT_DIR,
        "oae_flp2_page_4_shannon_slot_properties.png",
    )

    plt.savefig(output_path, dpi=300, facecolor='w', edgecolor='w', bbox_inches="tight")
    print(f"Preserved visual artifact: {output_path}")
    plt.close()


def visualize_shannon_slot_state_bounds(data):
    """
    Save a pristine table-style visualization of the Shannon Slot properties.

    This is often more faithful than a numeric chart because the source table
    is conceptual: it strictly defines resolution, completion, and silence semantics.
    """
    table_data = data[
        [
            "item",
            "property",
            "state_or_bound",
        ]
    ].copy()

    table_data["property"] = table_data["property"].map(
        lambda value: crystallize_text_representation(value, width=24)
    )

    table_data["state_or_bound"] = table_data["state_or_bound"].map(
        lambda value: crystallize_text_representation(value, width=32)
    )

    fig, ax = plt.subplots(figsize=(13, 5))
    ax.axis("off")

    table = ax.table(
        cellText=table_data.values,
        colLabels=[
            "Structural Item",
            "Abstract Property",
            "State or Boundary Condition",
        ],
        loc="center",
        cellLoc="left",
        colLoc="left",
    )

    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2.5)

    # Apply structural styling to the header row to distinguish the definitional boundary
    for (row, col), cell in table.get_celld().items():
        if row == 0:
            cell.set_text_props(fontweight='bold', color='white')
            cell.set_facecolor('#348ABD')

    plt.title(
        "Abstract Formalism: Shannon Slot State & Boundary Summary",
        fontsize=16, fontweight='bold', pad=20,
    )

    plt.tight_layout()

    output_path = os.path.join(
        ARTIFACT_DIR,
        "oae_flp2_page_4_shannon_slot_state_bounds_table.png",
    )

    plt.savefig(output_path, dpi=300, facecolor='w', edgecolor='w', bbox_inches="tight")
    print(f"Preserved visual artifact: {output_path}")
    plt.close()


def crystallize_aloha_caption_artifact(data):
    """
    Save the single figure-caption row as a visual summary card.

    The things that were in sort of the Babylonian exercises were always couched
    in very practical terms. Here, instead of forcing a fake numerical regression
    onto practical qualitative data, the script renders the abstract claim as a
    solid figure card.
    """
    row = data.iloc[0]

    title = f"{row['figure_or_caption']}"
    source = f"Source: {row['source']}"
    legend = f"Legend: {row['legend']}"
    claim = f"Claim: {row['claim']}"

    card_text = (
        f"{source}\n\n"
        f"{crystallize_text_representation(legend, width=85)}\n\n"
        f"{crystallize_text_representation(claim, width=95)}"
    )

    fig, ax = plt.subplots(figsize=(13, 6))
    ax.axis("off")

    ax.text(
        0.5, 0.88,
        title,
        ha="center", va="center",
        fontsize=16, fontweight="bold",
        transform=ax.transAxes,
    )

    ax.text(
        0.05, 0.70,
        card_text,
        ha="left", va="top",
        fontsize=12,
        transform=ax.transAxes,
        bbox={
            "boxstyle": "round,pad=1.2",
            "facecolor": "#F9F9F9",
            "edgecolor": "#348ABD",
            "linewidth": 2,
            "alpha": 0.95,
        },
    )

    ax.text(
        0.5, 0.08,
        "Interpretive frame: Retransmission feedback consumes the channel it attempts to recover.",
        ha="center", va="center",
        fontsize=11, style="italic",
        transform=ax.transAxes,
        color="#777777"
    )

    plt.tight_layout()

    output_path = os.path.join(
        ARTIFACT_DIR,
        "oae_flp2_page_4_aloha_retransmission_caption_card.png",
    )

    plt.savefig(output_path, dpi=300, facecolor='w', edgecolor='w', bbox_inches="tight")
    print(f"Preserved visual artifact: {output_path}")
    plt.close()


# =============================================================================
# Orchestration
# =============================================================================

def explore_figure_caption_table():
    """Load and visualize the Aloha retransmission catastrophe caption space."""
    data = pd.read_csv(FIGURE_CAPTION_RECORD)
    verbalize_computational_state(FIGURE_CAPTION_RECORD, data)
    crystallize_aloha_caption_artifact(data)


def explore_shannon_slot_properties_table():
    """Load and visualize the abstract Shannon Slot properties space."""
    data = pd.read_csv(SHANNON_SLOT_RECORD)
    verbalize_computational_state(SHANNON_SLOT_RECORD, data)
    visualize_shannon_slot_invariants(data)
    visualize_shannon_slot_state_bounds(data)


def main():
    """Run the complete exploration and generation pipeline."""
    print("\n" + "=" * 80)
    print("Computational Universe Explorer: OAE / FLP2 Property Generator")
    print("=" * 80)

    required_records = [
        FIGURE_CAPTION_RECORD,
        SHANNON_SLOT_RECORD,
    ]

    for record_name in required_records:
        if not os.path.exists(record_name):
            raise FileNotFoundError(
                f"Could not find {record_name}. "
                "Ensure all historical records are in our immediate computational space."
            )

    os.makedirs(ARTIFACT_DIR, exist_ok=True)

    explore_figure_caption_table()
    explore_shannon_slot_properties_table()

    print("\n" + "=" * 80)
    print("Exploration complete. All thoughts crystallized successfully.")
    print(f"Solid artifacts housed in: {ARTIFACT_DIR}/")
    print("=" * 80)


if __name__ == "__main__":
    main()