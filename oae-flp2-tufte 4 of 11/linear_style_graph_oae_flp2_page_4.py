# OAE / FLP2 Page 4 Computational Artifact Generator
#
# Place this file in the same folder as the historical records:
#
#   oae_flp2_page_4_of_11_figure_caption.csv
#   oae_flp2_page_4_of_11_shannon_slot_properties.csv
#
# Then run:
#
#   python graph_oae_flp2_page_4_linear_style.py

import os
import textwrap

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression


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

def ensure_artifact_directory():
    """Ensure the space for our historical visual records exists."""
    os.makedirs(ARTIFACT_DIR, exist_ok=True)


def verify_historical_record(file_path):
    """Fail early if a required record from the computational universe is missing."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Could not find {file_path}. "
            "Ensure it resides in the same folder as this script."
        )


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


def crystallize_text_representation(value, width=65):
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
# Artifact 1: Aloha retransmission catastrophe caption card
# =============================================================================

def crystallize_aloha_caption_artifact():
    """
    Graph the single-row Aloha retransmission caption table.

    The things that were in sort of the Babylonian exercises were always couched
    in very practical terms. Here, instead of forcing a fake numerical regression
    onto practical data, the script renders the qualitative abstract claim as a
    solid figure card.
    """
    verify_historical_record(FIGURE_CAPTION_RECORD)
    data = pd.read_csv(FIGURE_CAPTION_RECORD)
    verbalize_computational_state(FIGURE_CAPTION_RECORD, data)

    state = data.iloc[0]

    page = state["page"]
    title = state["figure_or_caption"]
    source = state["source"]
    legend = state["legend"]
    claim = state["claim"]

    fig, ax = plt.subplots(figsize=(13, 7))
    ax.axis("off")

    ax.text(
        0.5, 0.90,
        "OAE / FLP2 Page 4",
        ha="center", va="center",
        fontsize=18, fontweight="bold",
        transform=ax.transAxes,
        color="#348ABD"
    )

    ax.text(
        0.5, 0.80,
        title,
        ha="center", va="center",
        fontsize=16, fontweight="bold",
        transform=ax.transAxes,
    )

    card_text = (
        f"Page: {page}\n\n"
        f"Source: {source}\n\n"
        f"Legend: {crystallize_text_representation(legend, width=75)}\n\n"
        f"Claim:\n{crystallize_text_representation(claim, width=88)}"
    )

    ax.text(
        0.05, 0.63,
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
        0.5, 0.10,
        "Interpretation: Retransmission feedback consumes the channel it attempts to recover.",
        ha="center", va="center",
        fontsize=11, style="italic",
        transform=ax.transAxes,
        color="#777777"
    )

    output_path = os.path.join(
        ARTIFACT_DIR,
        "oae_flp2_page_4_aloha_retransmission_caption_card.png",
    )

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, facecolor='w', edgecolor='w', bbox_inches="tight")
    plt.close()

    print(f"Preserved visual artifact: {output_path}")


# =============================================================================
# Artifact 2: Shannon Slot properties as categorical bar chart
# =============================================================================

def visualize_shannon_slot_invariants():
    """
    Graph Shannon Slot properties as categorical invariants.

    Each row is a defined semantic property. The y-value is fixed at 1 because
    the table is abstractly definitional rather than a set of practical measurements.
    """
    verify_historical_record(SHANNON_SLOT_RECORD)
    data = pd.read_csv(SHANNON_SLOT_RECORD)
    verbalize_computational_state(SHANNON_SLOT_RECORD, data)

    # Establish the definitional invariant state
    data["defined_invariant"] = 1

    plt.figure(figsize=(13, 8))

    bars = plt.bar(
        data["property"],
        data["defined_invariant"],
        color="#348ABD",
        edgecolor="black",
        linewidth=1.2,
        alpha=0.9
    )

    plt.title("Abstract Formalism: Shannon Slot Properties", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Structural Property", fontsize=12)
    plt.ylabel("Defined Invariant State", fontsize=12)
    plt.ylim(0, 1.45)
    plt.grid(True, axis="y", alpha=0.4, linestyle='--')

    for bar, description, state_or_bound in zip(
        bars,
        data["description"],
        data["state_or_bound"],
    ):
        annotation = (
            f"{crystallize_text_representation(description, width=34)}\n\n"
            f"State / Bound:\n{crystallize_text_representation(state_or_bound, width=30)}"
        )

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.04,
            annotation,
            ha="center", va="bottom",
            fontsize=9,
            bbox=dict(facecolor='white', alpha=0.8, edgecolor='none', pad=2)
        )

    plt.xticks(rotation=20, ha="right", fontsize=11)

    output_path = os.path.join(
        ARTIFACT_DIR,
        "oae_flp2_page_4_shannon_slot_properties_bar.png",
    )

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, facecolor='w', edgecolor='w', bbox_inches="tight")
    plt.close()

    print(f"Preserved visual artifact: {output_path}")


# =============================================================================
# Artifact 3: Linear-regression-style fit over property order
# =============================================================================

def visualize_linear_property_space():
    """
    Apply the linear-regression visual logic from the reference project.

    How do you put sort of things that are described in different ways... how do
    you arrange them in a kind of space? The source table has an ordered item column:
        1. Bilateral resolution
        2. Bounded completion
        3. Informative silence

    The regression line is not claiming a physical law; it is a visual ordering
    device showing the progression through this conceptual space.
    """
    verify_historical_record(SHANNON_SLOT_RECORD)
    data = pd.read_csv(SHANNON_SLOT_RECORD)

    data["item"] = pd.to_numeric(data["item"], errors="coerce")
    data = data.dropna(subset=["item"]).copy()

    # Define coordinates in our structural space
    structural_x = data[["item"]].values

    # Each property is a required component of the invariant, mapped to 1.0
    invariant_y = np.ones(len(data))

    regressor = LinearRegression()
    regressor.fit(structural_x, invariant_y)

    projected_y = regressor.predict(structural_x)

    plt.figure(figsize=(12, 7))

    plt.scatter(
        structural_x,
        invariant_y,
        s=150,
        color="#E24A33",
        edgecolors="black",
        linewidths=1.5,
        alpha=0.9,
        label="Shannon Slot Concept",
    )

    plt.plot(
        structural_x,
        projected_y,
        linewidth=2.5,
        color="#348ABD",
        linestyle="--",
        label="Ordinal Progression Path",
    )

    for x_value, y_value, property_name in zip(
        data["item"],
        invariant_y,
        data["property"],
    ):
        plt.text(
            x_value,
            y_value + 0.025,
            property_name,
            ha="center", va="bottom",
            fontsize=10,
            fontweight="bold"
        )

    plt.title("Topological Progression: Linear-Style Shannon Slot Ordering", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Conceptual Order", fontsize=12)
    plt.ylabel("Semantic Invariant", fontsize=12)
    plt.ylim(0.90, 1.15)
    plt.xticks(data["item"])
    plt.grid(True, alpha=0.4, linestyle='--')
    plt.legend(loc="lower right", frameon=True, shadow=True)

    output_path = os.path.join(
        ARTIFACT_DIR,
        "oae_flp2_page_4_shannon_slot_linear_style.png",
    )

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, facecolor='w', edgecolor='w', bbox_inches="tight")
    plt.close()

    print(f"Preserved visual artifact: {output_path}")


# =============================================================================
# Artifact 4: Shannon Slot properties as table figure
# =============================================================================

def visualize_shannon_slot_state_bounds():
    """Create a pristine table-style artifact for the Shannon Slot states."""
    verify_historical_record(SHANNON_SLOT_RECORD)
    data = pd.read_csv(SHANNON_SLOT_RECORD)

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
        lambda value: crystallize_text_representation(value, width=40)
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
        cellLoc="left",
        colLoc="left",
        loc="center",
    )

    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2.5)

    # Add styling to the table headers to distinguish them visually
    for (row, col), cell in table.get_celld().items():
        if row == 0:
            cell.set_text_props(fontweight='bold', color='white')
            cell.set_facecolor('#348ABD')

    plt.title(
        "Abstract Formalism: Shannon Slot State & Boundary Summary",
        fontsize=16, fontweight='bold', pad=20,
    )

    output_path = os.path.join(
        ARTIFACT_DIR,
        "oae_flp2_page_4_shannon_slot_state_bounds_table.png",
    )

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, facecolor='w', edgecolor='w', bbox_inches="tight")
    plt.close()

    print(f"Preserved visual artifact: {output_path}")


# =============================================================================
# Main Orchestration
# =============================================================================

def main():
    """Run the complete exploration and generation pipeline."""
    print("\n" + "=" * 80)
    print("Computational Universe Explorer: OAE / FLP2 Property Generator")
    print("=" * 80)

    ensure_artifact_directory()

    crystallize_aloha_caption_artifact()
    visualize_shannon_slot_invariants()
    visualize_linear_property_space()
    visualize_shannon_slot_state_bounds()

    print("\n" + "=" * 80)
    print("Exploration complete. All thoughts crystallized successfully.")
    print(f"Solid artifacts housed in: {ARTIFACT_DIR}/")
    print("=" * 80)


if __name__ == "__main__":
    main()