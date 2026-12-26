"""WhaleShark goBILDA test stand wing saddle. Run from the repo root: python3 stand/make_saddle_gobilda.py
Needs numpy, shapely, trimesh, manifold3d. Writes stl/stand/TestStand_Saddle_goBILDA.stl (print two, same part both sides).

Sits on top of a 168 mm goBILDA U-channel wing support (open side down, top 168 mm above the bench).
Frame: x along the airplane, 0 = wing LE, + aft; z = height above the bench; y = across the channel.
- Top surface follows the E395 lower surface, FOAM below it, so the chord line ends up at H with a foam liner.
- A lip ahead of the leading edge takes the thrust (replaces the M4 standoffs).
- A tab over the channel's front end passes that thrust into the channel.
- Short skirts on both sides of the channel stop it sliding sideways.
- Notches in the skirts under the spar line let the strap lie flat around the channel."""
import numpy as np, trimesh
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

C = 150.0
pts = np.loadtxt('airfoils/E395.dat', skiprows=1) * C
i0 = np.argmin(pts[:, 0])
lower = pts[i0:]
lower = lower[np.argsort(lower[:, 0])]
yl = lambda x: np.interp(x, lower[:, 0], lower[:, 1])

H = 180.0          # bench to chord line
TOP = 168.0        # top of the goBILDA wing support
CH = 48.0          # channel width
CLR = 0.4          # clearance per side over the channel
SK = 4.0           # skirt depth below the channel top
FOAM = 2.0         # foam liner on the saddle top and lip face
X0, X1 = -18.0, 150.0          # channel ends
LIP_FACE = -1.0 - FOAM         # lip face, leaving room for the foam
LIP_T = 8.0
LIP_TOP = H + 7.0
TAB = 3.0                      # tab thickness ahead of the channel end
STRAP = (30.0, 60.0)           # strap notch, x range (spar line about 45 mm)

xs = np.linspace(0, 140, 141)
top = [(x, H + yl(x) - FOAM) for x in xs]
z_lo = TOP - SK
prof = Polygon([(X0 - TAB, z_lo), (X0 - TAB, LIP_TOP), (LIP_FACE, LIP_TOP),
                (LIP_FACE, H + yl(0) - FOAM)] + top + [(X1, top[-1][1]), (X1, z_lo)]).buffer(0)
Wt = CH + 2 * CLR + 2 * 3.0     # 3 mm skirt walls
m = trimesh.creation.extrude_polygon(prof, Wt)        # extrude along +z of the polygon frame
# polygon frame (x, z) -> world: x, height; extrusion axis -> y (across the channel)
R = trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0])
m.apply_transform(R)                                   # extrusion now along -y
m.apply_translation([0, Wt / 2, 0])                    # centre across the channel

cut = []
# channel cavity: everything below the channel top, inside the channel width, behind its front end
cav = trimesh.creation.box(extents=[X1 - X0 + 20, CH + 2 * CLR, 40])
cav.apply_translation([(X0 + X1 + 20) / 2, 0, TOP - 20])
cut.append(cav)
# strap notches through the skirts
for s in (-1, 1):
    b = trimesh.creation.box(extents=[STRAP[1] - STRAP[0], 3.2, SK + 0.2])
    b.apply_translation([(STRAP[0] + STRAP[1]) / 2, s * (CH / 2 + CLR + 1.5), TOP - SK / 2])
    cut.append(b)
for c in cut:
    m = m.difference(c, engine='manifold')

thk = [H + yl(x) - FOAM - TOP for x in xs]
print('watertight', m.is_watertight, 'volume cm3', round(m.volume / 1000, 1),
      'bounds', np.round(m.bounds, 1))
print('thickness above channel top: %.1f to %.1f mm' % (min(thk), max(thk)))
m.export('stl/stand/TestStand_Saddle_goBILDA.stl')
