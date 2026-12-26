"""Test 3 (static thrust) setup: side and top views. Same frame and sizes as gobilda_stand_views.py, mm.
The board and dowels raise everything by 25 mm. Schematic: the pod and wing are plain outlines."""
import os, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R, Circle, Polygon
chan, wood, acc, grey, cord = "#2f6db5", "#d9b380", "#c0392b", "0.85", "#1f7a4d"
UP = 24.7; SH = 175.5 + UP; CD = 144 + UP          # board 12.7 + dowel 12; shaft and cord heights
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans"})
fig, (a, b) = plt.subplots(2, 1, figsize=(13, 8.4), gridspec_kw=dict(height_ratios=[1, 1.05]), layout="constrained")
box = lambda ax, x0, y0, w, h, c, al=.55, z=2: ax.add_patch(R((x0, y0), w, h, fc=c, ec="k", lw=.8, alpha=al, zorder=z))
a.axhline(0, color="k", lw=2)
a.add_patch(R((-220, 145 + UP), 430, 58, fc=grey, ec="0.6", zorder=1))
for x in (-180, 156): a.add_patch(Circle((x, 6), 6, fc=wood, ec="k", zorder=3))
box(a, -204, 12, 384, 12.7, wood, 1)
for x in (-204, 132): box(a, x, UP, 48, 48, chan, .3)
box(a, -204, UP + 48, 384, 48, chan, .5)
for x in (-18, 102): box(a, x, UP + 48, 48, 120, chan, .85)
box(a, -18, UP + 120, 168, 48, chan, .5)
a.plot([242, 242], [SH - 114, SH + 114], color=acc, lw=5, zorder=4)
a.plot([-880, -18], [CD, CD], color=cord, lw=2.5, zorder=5)
box(a, -1000, CD - 14, 120, 28, "0.75", 1); a.text(-940, CD, "scale", ha="center", va="center", zorder=6)
box(a, -1090, 0, 60, CD + 25, "0.6", 1); a.plot([-1030, -1000], [CD, CD], color="k", lw=2)
box(a, -269, 0, 45, 38, wood, 1)
a.annotate("", (-330, SH + 60), (-190, SH + 60), arrowprops=dict(arrowstyle="-|>", color=acc, lw=2)); a.text(-260, SH + 68, "thrust", color=acc, ha="center")
an = lambda ax, s, xy, t, c="k", ha="center": ax.annotate(s, xy, t, color=c, ha=ha, arrowprops=dict(arrowstyle="-", color=c, lw=.9), zorder=8)
an(a, "clamped anchor", (-1060, 80), (-900, 60)); an(a, "cord at 144 mm on the supports,\nabout 30 mm below the shaft", (-520, CD), (-520, CD + 55), cord)
an(a, "dowels under a flat board,\nnot under the channels", (156, 6), (325, 25)); an(a, "clamped wood stop,\n20 mm ahead of the board", (-247, 32), (-400, 100)); an(a, "prop", (242, SH + 90), (300, SH + 95), acc)
a.text(-150, UP + 148, "pod", color="0.35"); a.set(xlim=(-1110, 430), ylim=(-12, 330), title="Side view", ylabel="height above bench, mm"); a.set_aspect("equal")
box(b, -204, -120, 384, 240, wood, .8, 1)
for x in (-204, 132): box(b, x, -120, 48, 240, chan, .3)
for y in (-84, 84):
    box(b, -204, y - 24, 384, 48, chan, .5); box(b, -18, y - 24, 168, 48, chan, .8, 3)
    b.plot([-18, -820], [y, 0], color=cord, lw=2.5, zorder=5)
b.add_patch(R((-220, -41), 430, 82, fc=grey, ec="0.6", zorder=4)); b.text(-90, 0, "pod", va="center", color="0.35", zorder=6)
b.plot([242, 242], [-114, 114], color=acc, lw=5)
b.plot([-1110, -820], [0, 0], color=cord, lw=2.5); b.text(-1010, 12, "to the scale", color=cord)
an(b, "both cords meet 800 mm or more ahead\nof the supports, so they clear the pod", (-560, 57), (-560, 115), cord)
an(b, "wing support, 84 mm each side of the middle", (60, -84), (30, -146)); an(b, "prop", (242, 80), (320, 85), acc)
b.set(xlim=(-1110, 430), ylim=(-170, 165), title="Top view", xlabel="mm, 0 = wing leading edge (nose to the left)", ylabel="mm"); b.set_aspect("equal")
for x in (a, b): x.spines[["top", "right"]].set_visible(False); x.set_title(x.get_title(), loc="center", pad=8)
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../docs/img/test_stand_thrust.png"), dpi=130)
