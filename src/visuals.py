"""Pitch visuals (Week 4). Uses mplsoccer if installed, else plain matplotlib."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import pandas as pd

ZONE_XY = {  # rough (x, y) on a 120x80 pitch; loser attacks left->right
    "def_third": (20, 40), "mid_third": (60, 40),
    "outside_box": (95, 40), "box": (108, 40),
}


def _draw_pitch():
    try:
        from mplsoccer import Pitch
        pitch = Pitch(pitch_color="#3a8d3a", line_color="white")
        fig, ax = pitch.draw(figsize=(10, 6.5))
        return fig, ax
    except ImportError:
        fig, ax = plt.subplots(figsize=(10, 6.5))
        ax.add_patch(patches.Rectangle((0, 0), 120, 80, color="#3a8d3a"))
        ax.axvline(60, color="white")
        ax.set_xlim(0, 120); ax.set_ylim(0, 80); ax.axis("off")
        return fig, ax


def plot_turning_point(df: pd.DataFrame, window: tuple, out="outputs/charts/turning_point.png") -> str:
    start, end = window
    chunk = df[(df["minute"] >= start) & (df["minute"] < end)]
    fig, ax = _draw_pitch()
    for i, row in enumerate(chunk.itertuples()):
        x, y = ZONE_XY.get(row.zone, (60, 40))
        y += (i % 5 - 2) * 6                       # spread dots so they don't overlap
        ax.scatter(x, y, s=200 + row.xg * 1500, alpha=0.8, zorder=3)
        ax.text(x, y + 3, f"{row.minute}' {row.event}", color="white", ha="center", fontsize=8, zorder=4)
    ax.set_title(f"Turning point: minutes {start}-{end}", color="black")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=120, bbox_inches="tight")
    plt.close(fig)
    return out
