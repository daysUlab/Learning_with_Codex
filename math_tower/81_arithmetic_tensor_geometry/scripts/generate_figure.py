#!/usr/bin/env python3
"""Generate figures for the Arithmetic Tensor Geometry textbook."""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "figures"


def generate_fig_02_product_formula() -> None:
    # x = 12/5 = 2^2 * 3^1 * 5^{-1}
    labels = ["∞ (usual)", "p = 2", "p = 3", "p = 5"]
    values = [
        math.log2(12 / 5),
        math.log2(1 / 4),
        math.log2(1 / 3),
        math.log2(5),
    ]
    colors = ["#2b6cb0" if v >= 0 else "#c53030" for v in values]

    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    bars = ax.bar(labels, values, color=colors, width=0.55, edgecolor="#222222")
    ax.axhline(0.0, color="#222222", linewidth=1.0)
    ax.set_ylabel("log2 |12/5|_v")
    ax.set_title("Product Formula Balance for x = 12/5 (Sum = 0)")
    ax.set_ylim(-2.6, 2.8)
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    for bar, v in zip(bars, values):
        va = "bottom" if v >= 0 else "top"
        offset = 0.08 if v >= 0 else -0.08
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            v + offset,
            f"{v:+.2f}",
            ha="center",
            va=va,
            fontsize=9,
        )

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig_02_product_formula.png", dpi=180)
    plt.close(fig)


def generate_fig_03_2adic_tree() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.6))

    # Left: Real line segment [0, 1]
    ax1.plot([0, 1], [0, 0], color="#2b6cb0", linewidth=2.5)
    for x in [0, 0.25, 0.5, 0.75, 1.0]:
        ax1.plot([x, x], [-0.08, 0.08], color="#222222", linewidth=1.2)
        ax1.text(x, -0.22, f"{x:g}", ha="center", va="top", fontsize=9)
    ax1.set_xlim(-0.1, 1.1)
    ax1.set_ylim(-0.5, 0.5)
    ax1.axis("off")
    ax1.set_title("Real Line R (Archimedean)")

    # Right: Binary tree for Z_2 (mod 2, mod 4, mod 8)
    positions: dict[tuple[int, int], tuple[float, float]] = {(0, 0): (0.5, 0.9)}
    for depth in range(1, 4):
        n_nodes = 2**depth
        y = 0.9 - depth * 0.26
        for idx in range(n_nodes):
            x = (idx + 0.5) / n_nodes
            positions[(depth, idx)] = (x, y)
            parent = (depth - 1, idx // 2)
            px, py = positions[parent]
            ax2.plot([px, x], [py, y], color="#2f855a", linewidth=1.5)

    for (depth, idx), (x, y) in positions.items():
        ax2.scatter([x], [y], color="#2f855a", s=35, zorder=3)
        if depth == 3:
            ax2.text(x, y - 0.07, f"{idx}", ha="center", va="top", fontsize=8)

    ax2.text(0.5, 0.96, "Z_2", ha="center", va="bottom", fontsize=9, fontweight="bold")
    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(0.0, 1.05)
    ax2.axis("off")
    ax2.set_title("2-adic Integers Z_2 (Ultrametric Tree)")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig_03_2adic_tree.png", dpi=180)
    plt.close(fig)


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    generate_fig_02_product_formula()
    generate_fig_03_2adic_tree()
    print(f"Generated figures in {FIG_DIR}")


if __name__ == "__main__":
    main()
