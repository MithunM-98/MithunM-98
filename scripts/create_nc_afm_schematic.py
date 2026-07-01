#!/usr/bin/env python3
"""Generate a publication-quality NC-AFM qPlus schematic with CO tip."""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Arc, Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Wedge
from matplotlib import patheffects as pe

OUT_DIR = Path(__file__).resolve().parents[1] / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Presentation-friendly palette
COLORS = {
    "bg": "#ffffff",
    "fork": "#4a6fa5",
    "fork_dark": "#2f4f73",
    "mount": "#6b7c8f",
    "tip": "#8a9ba8",
    "carbon": "#2b2b2b",
    "oxygen": "#d94f4f",
    "bond": "#555555",
    "sample_bulk": "#c8d0d8",
    "sample_top": "#9aa8b5",
    "atom": "#5c6d7a",
    "laser": "#e63946",
    "laser_glow": "#ffccd0",
    "force_attr": "#2a9d8f",
    "force_rep": "#e76f51",
    "text": "#1a1a1a",
    "accent": "#264653",
}


def add_label(ax, x, y, text, size=11, ha="center", va="center", weight="normal", color=None):
    ax.text(
        x,
        y,
        text,
        fontsize=size,
        ha=ha,
        va=va,
        fontweight=weight,
        color=color or COLORS["text"],
        family="sans-serif",
        zorder=20,
    )


def draw_qplus_fork(ax):
    """qPlus sensor: one fixed prong, one free prong with tip."""
    mount = FancyBboxPatch(
        (-4.8, 5.6),
        2.0,
        1.4,
        boxstyle="round,pad=0.08,rounding_size=0.15",
        facecolor=COLORS["mount"],
        edgecolor=COLORS["fork_dark"],
        linewidth=1.4,
        zorder=5,
    )
    ax.add_patch(mount)
    add_label(ax, -3.8, 6.3, "fixed\nmount", size=9, color="white", weight="bold")

    # Base block connecting prongs
    base = Polygon(
        [(-2.6, 5.2), (3.8, 5.2), (3.8, 4.5), (-2.6, 4.5)],
        closed=True,
        facecolor=COLORS["fork_dark"],
        edgecolor=COLORS["fork_dark"],
        zorder=4,
    )
    ax.add_patch(base)

    # Fixed prong (left)
    fixed = FancyBboxPatch(
        (-2.2, 2.0),
        0.55,
        2.5,
        boxstyle="round,pad=0.02,rounding_size=0.08",
        facecolor=COLORS["fork"],
        edgecolor=COLORS["fork_dark"],
        linewidth=1.2,
        zorder=6,
    )
    ax.add_patch(fixed)

    # Free prong (right) - oscillating arm
    free = FancyBboxPatch(
        (1.0, 2.0),
        0.55,
        2.5,
        boxstyle="round,pad=0.02,rounding_size=0.08",
        facecolor=COLORS["fork"],
        edgecolor=COLORS["fork_dark"],
        linewidth=1.2,
        zorder=6,
    )
    ax.add_patch(free)

    # Electrode pads on base (piezoelectric readout)
    pad_l = FancyBboxPatch(
        (-1.8, 4.55),
        0.9,
        0.35,
        boxstyle="round,pad=0.02,rounding_size=0.05",
        facecolor="#d4a94a",
        edgecolor="#8a6d1d",
        linewidth=0.8,
        zorder=7,
    )
    pad_r = FancyBboxPatch(
        (1.3, 4.55),
        0.9,
        0.35,
        boxstyle="round,pad=0.02,rounding_size=0.05",
        facecolor="#d4a94a",
        edgecolor="#8a6d1d",
        linewidth=0.8,
        zorder=7,
    )
    ax.add_patch(pad_l)
    ax.add_patch(pad_r)
    add_label(ax, 0.2, 4.95, "quartz tuning fork (qPlus)", size=10, weight="bold", color=COLORS["fork_dark"])
    add_label(ax, -1.35, 4.72, "electrode", size=7.5, color=COLORS["text"])
    add_label(ax, 1.75, 4.72, "electrode", size=7.5, color=COLORS["text"])

    # Tip shaft on free prong
    tip_x = 1.27
    tip_shaft = FancyBboxPatch(
        (tip_x - 0.12, 0.55),
        0.24,
        1.45,
        boxstyle="round,pad=0.01,rounding_size=0.04",
        facecolor=COLORS["tip"],
        edgecolor=COLORS["fork_dark"],
        linewidth=1.0,
        zorder=8,
    )
    ax.add_patch(tip_shaft)

    # Apex metal cluster
    apex = Circle((tip_x, 0.42), 0.16, facecolor="#707b85", edgecolor=COLORS["fork_dark"], linewidth=1.0, zorder=9)
    ax.add_patch(apex)

    return tip_x, 0.42


def draw_co_molecule(ax, tip_x, tip_y):
    """CO orientation: C bonded to tip apex, O pointing toward sample."""
    c_x, c_y = tip_x, tip_y - 0.20
    o_x, o_y = tip_x, c_y - 0.55

    # C-O bond
    ax.plot([c_x, o_x], [c_y, o_y], color=COLORS["bond"], linewidth=2.8, solid_capstyle="round", zorder=10)

    # Carbon (at tip)
    c_atom = Circle((c_x, c_y), 0.13, facecolor=COLORS["carbon"], edgecolor="black", linewidth=0.8, zorder=11)
    ax.add_patch(c_atom)
    add_label(ax, c_x + 0.35, c_y + 0.05, "C", size=12, weight="bold", ha="left")

    # Oxygen (toward sample)
    o_atom = Circle((o_x, o_y), 0.15, facecolor=COLORS["oxygen"], edgecolor="#8b1e1e", linewidth=0.8, zorder=11)
    ax.add_patch(o_atom)
    add_label(ax, o_x + 0.35, o_y, "O", size=12, weight="bold", ha="left", color=COLORS["oxygen"])

    add_label(
        ax,
        tip_x + 1.05,
        tip_y - 0.35,
        "CO tip\n(C–down)",
        size=10,
        ha="left",
        weight="bold",
        color=COLORS["accent"],
    )

    return o_x, o_y


def draw_laser(ax):
    """Laser beam monitoring free prong oscillation (schematic)."""
    laser_body = FancyBboxPatch(
        (5.2, 3.0),
        1.5,
        0.75,
        boxstyle="round,pad=0.05,rounding_size=0.12",
        facecolor="#333333",
        edgecolor="black",
        linewidth=1.0,
        zorder=12,
    )
    ax.add_patch(laser_body)

    # Laser aperture
    aperture = Wedge((5.35, 3.38), 0.18, 250, 290, facecolor=COLORS["laser"], edgecolor=COLORS["laser"], zorder=13)
    ax.add_patch(aperture)
    add_label(ax, 5.95, 3.75, "laser", size=10, weight="bold")

    # Beam path with glow
    beam_y = 3.35
    for lw, alpha, color in [(7, 0.15, COLORS["laser_glow"]), (3.5, 0.55, COLORS["laser"]), (1.2, 1.0, "#ff6b6b")]:
        ax.plot([4.8, 1.7], [beam_y, 3.15], color=color, linewidth=lw, alpha=alpha, solid_capstyle="round", zorder=3)

    # Detector
    detector = FancyBboxPatch(
        (-1.0, 2.55),
        0.9,
        0.55,
        boxstyle="round,pad=0.04,rounding_size=0.08",
        facecolor="#444",
        edgecolor="black",
        linewidth=1.0,
        zorder=12,
    )
    ax.add_patch(detector)
    add_label(ax, -0.55, 2.82, "detector", size=8.5, color="white", weight="bold")

    # Reflection point on free prong
    ax.scatter([1.27], [3.1], s=45, color=COLORS["laser"], edgecolors="white", linewidth=0.6, zorder=14)


def draw_oscillation_arrow(ax):
    """Indicate qPlus in-plane resonance oscillation."""
    arc = Arc((1.27, 3.25), 1.2, 0.9, angle=0, theta1=200, theta2=340, color=COLORS["accent"], linewidth=1.6, zorder=15)
    ax.add_patch(arc)
    arrow = FancyArrowPatch(
        (0.75, 3.05),
        (0.55, 3.25),
        arrowstyle="-|>",
        mutation_scale=12,
        linewidth=1.6,
        color=COLORS["accent"],
        zorder=15,
    )
    ax.add_patch(arrow)
    add_label(ax, 2.35, 3.55, r"$f_0$ oscillation", size=10, ha="left", color=COLORS["accent"], weight="bold")


def draw_sample(ax):
    """Sample surface with adatom."""
    # Bulk
    bulk = Polygon(
        [(-4.5, -2.2), (6.5, -2.2), (6.5, -0.55), (-4.5, -0.55)],
        closed=True,
        facecolor=COLORS["sample_bulk"],
        edgecolor=COLORS["fork_dark"],
        linewidth=1.2,
        zorder=1,
    )
    ax.add_patch(bulk)

    # Top terraces
    terrace = Polygon(
        [(-4.5, -0.55), (6.5, -0.55), (6.5, -0.2), (-4.5, -0.2)],
        closed=True,
        facecolor=COLORS["sample_top"],
        edgecolor="none",
        zorder=2,
    )
    ax.add_patch(terrace)

    # Surface atoms (2D lattice hint)
    for i, x in enumerate([-3.6, -2.4, -1.2, 0.0, 1.2, 2.4, 3.6, 4.8]):
        y = -0.05 if i % 2 == 0 else -0.22
        atom = Circle((x, y), 0.11, facecolor=COLORS["atom"], edgecolor="#3d4a54", linewidth=0.6, zorder=3)
        ax.add_patch(atom)

    # Target adatom under CO
    adatom = Circle((1.27, -0.12), 0.16, facecolor="#3a4f5c", edgecolor="black", linewidth=0.9, zorder=4)
    ax.add_patch(adatom)
    add_label(ax, 1.27, -0.55, "sample adatom", size=9.5, weight="bold")

    add_label(ax, -3.9, -1.35, "sample", size=11, weight="bold", color=COLORS["accent"], ha="left")


def draw_force_interaction(ax, o_x, o_y, adatom_y=-0.12):
    """van der Waals attraction + Pauli repulsion near contact."""
    adatom_x = 1.27
    gap_y = (o_y + adatom_y) / 2

    # Interaction zone shading
    zone = mpatches.FancyBboxPatch(
        (o_x - 0.55, adatom_y + 0.05),
        1.1,
        o_y - adatom_y - 0.05,
        boxstyle="round,pad=0.02,rounding_size=0.08",
        facecolor="#2a9d8f",
        edgecolor="none",
        alpha=0.12,
        zorder=5,
    )
    ax.add_patch(zone)

    # Attractive force (longer range)
    attr = FancyArrowPatch(
        (o_x, o_y - 0.18),
        (adatom_x, adatom_y + 0.20),
        arrowstyle="<|-|>",
        mutation_scale=14,
        linewidth=2.0,
        color=COLORS["force_attr"],
        shrinkA=8,
        shrinkB=8,
        zorder=16,
    )
    ax.add_patch(attr)
    add_label(ax, o_x + 0.85, gap_y + 0.22, "attractive\nforce", size=9, ha="left", color=COLORS["force_attr"], weight="bold")

    # Repulsive force (short range, near Pauli)
    rep = FancyArrowPatch(
        (adatom_x, adatom_y + 0.18),
        (o_x, o_y - 0.05),
        arrowstyle="<|-|>",
        mutation_scale=12,
        linewidth=1.8,
        color=COLORS["force_rep"],
        shrinkA=6,
        shrinkB=6,
        zorder=16,
    )
    ax.add_patch(rep)
    add_label(ax, o_x + 0.85, gap_y - 0.32, "repulsive\nforce", size=9, ha="left", color=COLORS["force_rep"], weight="bold")

    # Frequency shift annotation
    ax.annotate(
        "",
        xy=(4.2, 1.0),
        xytext=(4.2, 2.2),
        arrowprops=dict(arrowstyle="-|>", color=COLORS["accent"], lw=1.8),
        zorder=17,
    )
    add_label(ax, 4.55, 1.6, r"$\Delta f \propto F_z$", size=12, ha="left", weight="bold", color=COLORS["accent"])
    add_label(ax, 4.55, 1.15, "force gradient", size=9.5, ha="left", color=COLORS["text"])

    # z-distance bracket
    ax.annotate(
        "",
        xy=(-0.55, -0.12),
        xytext=(-0.55, o_y),
        arrowprops=dict(arrowstyle="<->", color=COLORS["text"], lw=1.3),
    )
    add_label(ax, -0.85, (o_y - 0.12) / 2, r"$z$", size=11, ha="center", weight="bold")


def draw_legend_box(ax):
    box = FancyBboxPatch(
        (-4.6, -3.65),
        11.0,
        1.15,
        boxstyle="round,pad=0.12,rounding_size=0.15",
        facecolor="#f4f6f8",
        edgecolor="#b7c1ca",
        linewidth=1.0,
        zorder=0,
    )
    ax.add_patch(box)
    add_label(
        ax,
        0.9,
        -3.08,
        "NC-AFM (qPlus): CO-functionalized tip oscillates above the surface; "
        r"tip–sample forces shift the resonance frequency ($\Delta f$)",
        size=10.2,
        ha="center",
        color=COLORS["text"],
    )


def create_schematic():
    fig, ax = plt.subplots(figsize=(12, 7), dpi=300)
    fig.patch.set_facecolor(COLORS["bg"])
    ax.set_facecolor(COLORS["bg"])
    ax.set_xlim(-5.2, 7.0)
    ax.set_ylim(-3.8, 7.2)
    ax.set_aspect("equal")
    ax.axis("off")

    draw_sample(ax)
    tip_x, tip_y = draw_qplus_fork(ax)
    o_x, o_y = draw_co_molecule(ax, tip_x, tip_y)
    draw_force_interaction(ax, o_x, o_y)
    draw_laser(ax)
    draw_oscillation_arrow(ax)
    draw_legend_box(ax)

    add_label(ax, 0.9, 6.75, "Non-contact AFM with qPlus sensor and CO tip", size=16, weight="bold", color=COLORS["accent"])

    plt.tight_layout(pad=0.2)

    svg_path = OUT_DIR / "nc_afm_qplus_schematic.svg"
    pdf_path = OUT_DIR / "nc_afm_qplus_schematic.pdf"
    png_path = OUT_DIR / "nc_afm_qplus_schematic.png"

    fig.savefig(svg_path, format="svg", bbox_inches="tight", facecolor=COLORS["bg"])
    fig.savefig(pdf_path, format="pdf", bbox_inches="tight", facecolor=COLORS["bg"])
    fig.savefig(png_path, format="png", bbox_inches="tight", facecolor=COLORS["bg"], dpi=300)
    plt.close(fig)

    return svg_path, pdf_path, png_path


if __name__ == "__main__":
    paths = create_schematic()
    for p in paths:
        print(f"Wrote {p}")
