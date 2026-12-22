"""Side and top views of the goBILDA test stand with WhaleShark sections from the repo STLs.
Frame: x along the airplane (0 = wing LE, + aft), y spanwise from the centreline, z height above the bench. mm."""
import os
import numpy as np, trimesh, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

R = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LE, CHORD_Z = 120.4, 34.0          # pod2: wing LE x, chord line y
HC = 180.0                         # chord line height above bench
dz = HC - CHORD_Z                  # pod2 y -> bench height
CH = 48.0                          # goBILDA U-channel section
RAIL_Y = 84.0                      # rail / support centre from centreline
RAIL_X0, RAIL_X1 = -204.0, 180.0   # 384 mm rails
SUP_X0, SUP_X1 = -18.0, 150.0      # 168 mm wing supports
SUP_TOP = 168.0
UPR = [(-18.0, 30.0), (102.0, 150.0)]   # uprights (x span), 120 mm tall
XB = [(-204.0, -156.0), (132.0, 180.0)] # crossbars (x span), 240 mm long
FOAM = 10.0
PROP_X, PROP_R, AXIS_Y = 362.0 - LE, 114.0, 29.5

def sec(path, origin, normal):
    s = trimesh.load(os.path.join(R, path)).section(plane_origin=origin, plane_normal=normal)
    return [] if s is None else s.discrete

grey, chan, foam, acc = "0.45", "#2f6db5", "#e7b54a", "#c0392b"
plt.rcParams.update({"font.size": 10, "font.family": "DejaVu Sans"})

# ---------- side view (looking from the left wing tip) ----------
fig, ax = plt.subplots(figsize=(13, 5.2))
V = np.vstack([trimesh.load(os.path.join(R, q)).vertices for q in ["stl/pod/pod2_Front.stl", "stl/pod/pod2_Middle.stl", "stl/pod/pod2_Rear.stl"]])
bins = np.arange(V[:, 0].min(), V[:, 0].max() + 4, 4)
lo, hi, xs = [], [], []
for a, b in zip(bins[:-1], bins[1:]):
    sel = V[(V[:, 0] >= a) & (V[:, 0] < b)]
    if len(sel):
        xs.append((a + b) / 2 - LE); lo.append(sel[:, 1].min() + dz); hi.append(sel[:, 1].max() + dz)
from scipy.ndimage import minimum_filter1d, maximum_filter1d
lo = minimum_filter1d(np.array(lo), 7); hi = maximum_filter1d(np.array(hi), 7)
ax.fill_between(xs, lo, hi, color="0.88", zorder=0)
ax.plot(xs, lo, color=grey, lw=.9); ax.plot(xs, hi, color=grey, lw=.9)
ax.text(-215, 205, "pod, between the two supports", fontsize=9, color="0.35")
for e in sec("stl/wing/WingL_Base.stl", [0, 0, RAIL_Y - 40.9], [0, 0, 1]):
    ax.plot(e[:, 0], e[:, 1] + HC, color="k", lw=1.2)
ax.plot([PROP_X, PROP_X], [AXIS_Y + dz - PROP_R, AXIS_Y + dz + PROP_R], color=acc, lw=2.5)
ax.annotate("prop disc", (PROP_X, AXIS_Y + dz - PROP_R), (PROP_X + 12, 20), color=acc, arrowprops=dict(arrowstyle="-", color=acc, lw=.7))
ax.axhline(0, color="k", lw=1.5)
for x0, x1 in XB:
    ax.add_patch(Rectangle((x0, 0), x1 - x0, CH, fc=chan, ec="k", alpha=.35))
ax.add_patch(Rectangle((RAIL_X0, CH), RAIL_X1 - RAIL_X0, CH, fc=chan, ec="k", alpha=.55))
for x0, x1 in UPR:
    ax.add_patch(Rectangle((x0, CH), x1 - x0, 120, fc=chan, ec="k", alpha=.8))
ax.add_patch(Rectangle((SUP_X0, SUP_TOP - CH), SUP_X1 - SUP_X0, CH, fc=chan, ec="k", alpha=.55))
ax.add_patch(Rectangle((SUP_X0 + 12, SUP_TOP), SUP_X1 - SUP_X0 - 12, FOAM, fc=foam, ec="k", lw=.5))
ax.add_patch(Rectangle((60, SUP_TOP + FOAM), 85, 6, fc=foam, ec="k", lw=.5))
ax.add_patch(Rectangle((-12, SUP_TOP), 6, 26, fc="0.2", ec="k"))
txt = [((-205, 24), "front crossbar"), ((150, 24), "rear crossbar"), ((-120, 72), "rail 384 mm"),
       ((-5, 128), "wing support 168 mm"), ((-150, 232), "LE stop: two M4 standoffs, foam-wrapped"),
       ((34, 104), "uprights 120 mm"), ((150, 196), "extra foam strip on the rear half")]
for (x, y), t in txt:
    ax.text(x, y, t, fontsize=9)
ax.annotate("", (-9, 196), (-60, 228), arrowprops=dict(arrowstyle="-", lw=.7))
ax.annotate("", (140, 184), (150, 194), arrowprops=dict(arrowstyle="-", lw=.7))
ax.text(PROP_X + 8, AXIS_Y + dz - PROP_R - 4, f"{AXIS_Y + dz - PROP_R:.0f} mm above bench", fontsize=9, color=acc)
ax.text(-230, HC + 3, f"chord line {HC:.0f} mm", fontsize=9, color="0.3")
ax.axhline(HC, color="0.7", lw=.6, ls=":")
ax.annotate("thrust pushes the LE into the stop", (-5, HC), (-215, 270), fontsize=9, arrowprops=dict(arrowstyle="->", lw=.8))
ax.set_xlim(-250, 420); ax.set_ylim(-10, 310); ax.set_aspect("equal")
ax.set_xlabel("mm, 0 = wing leading edge (nose to the left)"); ax.set_yticks([0, 48, 96, 168, 180])
ax.set_title("goBILDA test stand, side view (left rail and support; the right side is a mirror)", loc="left")
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(R, "docs/img/test_stand_gobilda_side.png"), dpi=130, facecolor="white")

# ---------- top view ----------
fig, ax = plt.subplots(figsize=(13, 6.4))
for s in [1, -1]:
    ax.add_patch(Rectangle((RAIL_X0, s * RAIL_Y - CH / 2), RAIL_X1 - RAIL_X0, CH, fc=chan, ec="k", alpha=.35))
    ax.add_patch(Rectangle((SUP_X0, s * RAIL_Y - CH / 2), SUP_X1 - SUP_X0, CH, fc=chan, ec="k", alpha=.6))
    for x0, x1 in UPR:
        yy = s * (RAIL_Y + CH / 2) if s > 0 else -(RAIL_Y + CH / 2) - CH
        ax.add_patch(Rectangle((x0, yy), x1 - x0, CH, fc=chan, ec="k", alpha=.85))
    for x in [-9]:
        for dy in [-8, 8]:
            ax.add_patch(Circle((x, s * RAIL_Y + dy), 3, fc="0.2"))
    ax.plot([45, 45], [s * (RAIL_Y - CH / 2 - 6), s * (RAIL_Y + CH / 2 + 6)], color=acc, lw=3)
for x0, x1 in XB:
    ax.add_patch(Rectangle((x0, -120), x1 - x0, 240, fc=chan, ec="k", alpha=.25))
pod = [trimesh.load(os.path.join(R, p)) for p in ["stl/pod/pod2_Front.stl", "stl/pod/pod2_Middle.stl", "stl/pod/pod2_Rear.stl"]]
for m in pod:
    b = m.bounds
    ax.add_patch(Rectangle((b[0][0] - LE, b[0][2]), b[1][0] - b[0][0], b[1][2] - b[0][2], fc="none", ec=grey, lw=.9))
ax.add_patch(Rectangle((0, -300), 150, 600, fc="none", ec="k", lw=1))
for s in [1, -1]:
    ax.add_patch(Rectangle((54.5, s * 150 - 5), 558, 10, fc="0.85", ec=grey, lw=.6))
ax.plot([PROP_X, PROP_X], [-PROP_R, PROP_R], color=acc, lw=2.5)
ann = [((-200, -150), "front crossbar 240 mm"), ((120, -150), "rear crossbar 240 mm"), ((-195, 112), "rail 384 mm, 168 mm centres"),
       ((-15, 42), "wing support"), ((-15, 142), "uprights (outside)"), ((52, 66), "strap at the spar line"),
       ((5, -290), "wing (Base, 150 mm chord)"), ((330, 128), "prop disc"), ((180, 158), "boom")]
for (x, y), t in ann:
    ax.text(x, y, t, fontsize=9)
ax.set_xlim(-250, 420); ax.set_ylim(-310, 310); ax.set_aspect("equal")
ax.set_xlabel("mm, 0 = wing leading edge (nose to the left)"); ax.set_ylabel("mm from centreline")
ax.set_title("goBILDA test stand, top view", loc="left")
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(R, "docs/img/test_stand_gobilda_top.png"), dpi=130, facecolor="white")
print("prop tip above bench", AXIS_Y + dz - PROP_R, "pod bottom", dz - 0.72)
