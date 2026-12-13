"""Plot helpers. Callers pass an explicit title.

Fusion and proxy-paired runs must put ``PROXY, NOT EVIDENCE`` in the title.
This module does not invent that label for them.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def save_scatter(
    x,
    y,
    path: str | Path,
    *,
    title: str,
    xlabel: str,
    ylabel: str,
    sizes=None,
) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(x, y, s=sizes if sizes is not None else 40)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)


def save_pareto(
    duty,
    score,
    path: str | Path,
    *,
    title: str,
    ylabel: str,
    markers: dict[str, tuple[float, float]] | None = None,
) -> None:
    """Duty-cycle curve. ``markers`` are named reference points such as always-on."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(duty, score, marker="o", linestyle="none")
    if markers:
        for name, (mx, my) in markers.items():
            ax.scatter([mx], [my], marker="s")
            ax.annotate(name, (mx, my))
    ax.set_title(title)
    ax.set_xlabel("vision duty cycle")
    ax.set_ylabel(ylabel)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
