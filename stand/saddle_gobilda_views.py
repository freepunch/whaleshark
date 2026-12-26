"""Side and front drawings of the goBILDA saddle on its support. Run from the repo root."""
import numpy as np, trimesh, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
m = trimesh.load('stl/stand/TestStand_Saddle_goBILDA.stl')
C = 150.0
pts = np.loadtxt('airfoils/E395.dat', skiprows=1) * C
fig, (a, b) = plt.subplots(1, 2, figsize=(14, 4.2), gridspec_kw={'width_ratios': [3.2, 1]})
s = m.section(plane_origin=(0, 0, 0), plane_normal=(0, 1, 0))
for d in s.discrete:
    a.fill(d[:, 0], d[:, 2], fc='#c0392b', ec='k', lw=0.8, zorder=3)
a.add_patch(Rectangle((-18, 120), 168, 48, fc='#2f6db5', ec='k', lw=0.8, zorder=2))
a.plot(pts[:, 0], pts[:, 1] + 180, color='0.2', lw=1.2, zorder=4)
a.text(66, 140, 'goBILDA wing support (168 mm, top at 168)', ha='center', color='white', fontsize=9, zorder=5)
a.text(-16, 190, 'thrust lip', fontsize=9); a.text(62, 160.5, 'skirts 62 to 98 only (clear of the uprights)', fontsize=8, color='0.2')
a.text(90, 191, 'wing (E395), chord line 180 mm', fontsize=9, color='0.2')
a.text(110, 176, 'saddle + 2 mm foam', fontsize=8, color='white', zorder=5)
a.set_aspect('equal'); a.set_xlim(-30, 160); a.set_ylim(118, 200)
a.set_xlabel('mm behind the wing leading edge'); a.set_ylabel('mm above the bench')
a.set_title('Side view through the saddle centre', loc='left')
s = m.section(plane_origin=(80, 0, 0), plane_normal=(1, 0, 0))
for d in s.discrete:
    b.fill(d[:, 1], d[:, 2], fc='#c0392b', ec='k', lw=0.8, zorder=3)
s = m.section(plane_origin=(100, 0, 0), plane_normal=(1, 0, 0))
for d in s.discrete:
    b.plot(d[:, 1], d[:, 2], 'k--', lw=0.8, zorder=4)
b.add_patch(Rectangle((-24, 120), 48, 48, fc='#2f6db5', ec='k', lw=0.8, zorder=2))
b.text(0, 140, 'U-channel', ha='center', color='white', fontsize=9)
b.text(0, 186, 'dashed: x = 100\n(no skirts there)', ha='center', fontsize=8)
b.set_aspect('equal'); b.set_xlim(-34, 34); b.set_ylim(118, 196)
b.set_title('Section at x = 80 (skirts)', loc='left')
for ax in (a, b):
    ax.grid(alpha=0.25)
plt.tight_layout(); plt.savefig('docs/img/test_stand_saddle_gobilda.png', dpi=120)
