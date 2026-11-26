"""Draw the supplied 25 November news brief as a deterministic square PNG."""

from __future__ import annotations

import os
from pathlib import Path
import textwrap

# Keep matplotlib's font cache in a writable, project-local directory.
ROOT = Path(__file__).resolve().parent
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".cache" / "matplotlib"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

SIZE = 1024
DPI = 128
SUMMARY = (
    "G20 uneasy truce in Johannesburg, Congo peace deal signed, "
    "COP31 talks stall, AI caps reach markets"
)
STORIES = (
    (
        "DIPLOMACY",
        "G20 closes in Johannesburg with declaration signed after early US boycott drama",
        "South Africa hands summit to the US for 2026",
        "#1f4e79",
    ),
    (
        "PEACE",
        "Congo and Rwanda sign Washington peace framework, first minerals deals move",
        "Monitoring mission deploys to the border",
        "#2e7d32",
    ),
    (
        "CLIMATE",
        "COP31 in Antalya stalls on fossil-fuel transition timeline",
        "Island states push for binding 2035 phase-out",
        "#8a6d1a",
    ),
    (
        "ECONOMY",
        "AI compute caps tighten; chip prices slide as markets reset",
        "Central banks signal slower cuts into 2027",
        "#6a1b9a",
    ),
)


def render(destination: Path) -> None:
    """Use a fixed pixel coordinate system and bundled DejaVu Sans fonts."""
    with plt.rc_context({"font.family": "DejaVu Sans", "text.antialiased": True}):
        fig = plt.figure(figsize=(SIZE / DPI, SIZE / DPI), dpi=DPI)
        fig.patch.set_facecolor("#f5f2ea")
        ax = fig.add_axes((0, 0, 1, 1))
        ax.set(xlim=(0, SIZE), ylim=(SIZE, 0))
        ax.set_axis_off()
        text_artists = []

        def label(x, y, content, pixels, *, color="#152128", weight="normal", **kw):
            artist = ax.text(
                x, y, content, fontsize=pixels * 72 / DPI, color=color,
                fontweight=weight, va="top", ha="left", linespacing=1.22,
                **kw,
            )
            text_artists.append(artist)
            return artist

        label(48, 37, "THE DAILY BRIEF  /  WORLD EDITION", 15, weight="bold")
        label(45, 74, "World in four stories.", 55, weight="bold")
        label(48, 144, "25 NOVEMBER 2026", 18)
        ax.plot((48, 976), (182, 182), color="#152128", linewidth=1.2)

        for index, (tag, headline, context, color) in enumerate(STORIES):
            x = 48 + (index % 2) * 476
            y = 206 + (index // 2) * 326
            ax.add_patch(Rectangle((x, y), 452, 302, color=color, linewidth=0))
            label(x + 24, y + 23, f"0{index + 1}  /  {tag}", 15,
                  color="white", weight="bold")
            title = label(
                x + 24, y + 65,
                textwrap.fill(headline, width=26, break_long_words=False,
                              break_on_hyphens=False),
                25, color="white", weight="bold",
            )
            ax.plot((x + 24, x + 428), (y + 232, y + 232),
                    color="white", alpha=0.4, linewidth=0.7)
            detail = label(
                x + 24, y + 248,
                textwrap.fill(context, width=37, break_long_words=False,
                              break_on_hyphens=False),
                18, color="white",
            )
            # Measure actual rendered type, rather than assuming a wrap fits.
            fig.canvas.draw()
            renderer = fig.canvas.get_renderer()
            title_box = title.get_window_extent(renderer)
            detail_box = detail.get_window_extent(renderer)
            if title_box.width > 404 or title_box.height > 155:
                raise ValueError(f"Headline does not fit card {index + 1}")
            if detail_box.width > 404 or detail_box.height > 49:
                raise ValueError(f"Context does not fit card {index + 1}")

        label(48, 878, "IN ONE SENTENCE", 14, weight="bold", color="#57616a")
        label(48, 910, textwrap.fill(SUMMARY, width=86), 21)

        fig.canvas.draw()
        renderer = fig.canvas.get_renderer()
        for artist in text_artists:
            bounds = artist.get_window_extent(renderer)
            if min(bounds.x0, bounds.y0) < 0 or max(bounds.x1, bounds.y1) > SIZE:
                raise ValueError("Text extends beyond the poster")
        destination.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(destination, format="png", dpi=DPI,
                    facecolor=fig.get_facecolor(),
                    metadata={"Software": "make.fun square news poster"})
        plt.close(fig)


def main() -> None:
    local = ROOT / "entry.png"
    render(local)
    print(f"Rendered {local} ({SIZE} x {SIZE})", flush=True)
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"
    if destination.resolve() != local.resolve():
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(local.read_bytes())
    print(f"Output {destination}", flush=True)


if __name__ == "__main__":
    main()
