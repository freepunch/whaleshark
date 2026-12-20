"""
Generate the bungee tow-hook pad for pod2 (bonded to the Front belly, under the battery tray).

pod2 coordinates (mm): x aft (wing LE at 120.4), y up (belly at about y = 0), z spanwise.
The hook pin exits the pad 170 mm ahead of a CG 45 mm behind the wing LE: x = -4.6.
The pad's top face is sampled from the actual belly surface in stl/pod/pod2_Front.stl, so it fits.
Output: stl/launch/pod2_TowHookPad.stl, printed upside down (bonded face up is NOT flat; print on its
flat bottom face).
"""
import os
import numpy as np
import trimesh
import manifold3d as mf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FRONT = os.path.join(ROOT, "stl", "pod", "pod2_Front.stl")
OUT = os.path.join(ROOT, "stl", "launch")
os.makedirs(OUT, exist_ok=True)

X_LE = 120.4
CG = X_LE + 45.0
XH = CG - 170.0                     # hook pin exit, -4.6
X0, X1 = -37.0, 28.0                # pad footprint
ZW = 15.0
Y_FLAT = -5.0                       # pad bottom
KAPPA = np.radians(45.0)            # pin from straight down toward aft
P = np.array([XH, -9.5, 0.0])       # pin exit point (ring sits here)
U = np.array([-np.sin(KAPPA), np.cos(KAPPA), 0.0])  # unit vector from exit into the pad (up and forward)
M3_X = (-22.0, 14.0)
STEP = 0.5

front = trimesh.load(FRONT)


def belly_y(xs, zs):
    """Lowest skin point (outer belly) under each (x, z), from upward rays."""
    X, Z = np.meshgrid(xs, zs, indexing="ij")
    o = np.column_stack([X.ravel(), np.full(X.size, -40.0), Z.ravel()])
    d = np.tile([0.0, 1.0, 0.0], (X.size, 1))
    loc, idx, _ = front.ray.intersects_location(o, d, multiple_hits=True)
    y = np.full(X.size, np.nan)
    for i in range(X.size):
        hits = loc[idx == i, 1]
        if len(hits):
            y[i] = hits.min()
    return y.reshape(X.shape)


def heightfield_solid(xs, zs, ylo, yhi):
    """Closed triangle mesh between two height surfaces over a rectangular grid."""
    nx, nz = len(xs), len(zs)
    X, Z = np.meshgrid(xs, zs, indexing="ij")
    vlo = np.column_stack([X.ravel(), ylo.ravel(), Z.ravel()])
    vhi = np.column_stack([X.ravel(), yhi.ravel(), Z.ravel()])
    V = np.vstack([vlo, vhi])
    off = nx * nz
    F = []
    idx = lambda i, k: i * nz + k
    for i in range(nx - 1):
        for k in range(nz - 1):
            a, b, c, d = idx(i, k), idx(i + 1, k), idx(i + 1, k + 1), idx(i, k + 1)
            F += [[a, b, c], [a, c, d]]                       # bottom (normals down)
            F += [[a + off, c + off, b + off], [a + off, d + off, c + off]]  # top
    border = [idx(i, 0) for i in range(nx)] + [idx(nx - 1, k) for k in range(1, nz)] + \
             [idx(i, nz - 1) for i in range(nx - 2, -1, -1)] + [idx(0, k) for k in range(nz - 2, 0, -1)]
    for j in range(len(border)):
        a, b = border[j], border[(j + 1) % len(border)]
        F += [[a, a + off, b + off], [a, b + off, b]]
    m = trimesh.Trimesh(V, np.array(F), process=True)
    if m.volume < 0:
        m.invert()
    return m


def to_mf(m):
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32),
                               tri_verts=np.asarray(m.faces, np.uint32)))


def from_mf(M):
    mesh = M.to_mesh()
    return trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts), process=True)


def along(axis_solid_len, r, n, start, u):
    """Cylinder/prism of radius r with n sides from point start along unit u."""
    c = mf.Manifold.cylinder(axis_solid_len, r, r, n)
    # rotate +Z onto u
    zt = np.array([0, 0, 1.0])
    v = np.cross(zt, u)
    s, cth = np.linalg.norm(v), float(np.dot(zt, u))
    if s < 1e-9:
        R = np.eye(3)
    else:
        vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
        R = np.eye(3) + vx + vx @ vx * ((1 - cth) / s**2)
    T = np.hstack([R, np.asarray(start, float).reshape(3, 1)])
    return c.transform(T.tolist())


# --- sample the belly
xs = np.arange(X0, X1 + 1e-6, STEP)
zs = np.arange(-ZW, ZW + 1e-6, STEP)
yb = belly_y(xs, zs)
assert not np.isnan(yb).any(), "belly sampling missed"

# --- pad bottom: flat skid with cosine ramps at both ends and 45 deg side chamfers
X, Z = np.meshgrid(xs, zs, indexing="ij")
ramp_f, ramp_a = 12.0, 10.0
w = np.ones_like(X)
w = np.where(X < X0 + ramp_f, 0.5 - 0.5 * np.cos(np.pi * (X - X0) / ramp_f), w)
w = np.where(X > X1 - ramp_a, 0.5 - 0.5 * np.cos(np.pi * (X1 - X) / ramp_a), w)
ybot = Y_FLAT + np.maximum(0.0, np.abs(Z) - 11.0)
ybot = yb - w * (yb - ybot)                    # blend from skin (thin edge) to skid
ybot = np.minimum(ybot, yb - 1.0)              # at least 1.0 mm everywhere
pad = heightfield_solid(xs, zs, ybot, yb)
assert pad.is_watertight

# --- belly solid (to trim anything that pokes above the skin)
xs2 = np.arange(X0 - 8, X1 + 8 + 1e-6, STEP)
zs2 = np.arange(-ZW - 6, ZW + 6 + 1e-6, STEP)
yb2 = belly_y(xs2, zs2)
belly = heightfield_solid(xs2, zs2, yb2, np.full_like(yb2, 40.0))
assert belly.is_watertight

M = to_mf(pad)
# hook boss: cylinder r 6 along the pin axis from the exit face up into the pad
M = M + along(20.0, 5.5, 48, P, U)
M = M - to_mf(belly)
# set-screw hole (M4 clearance) and hex nut channel (M4 nut, 7 mm AF -> 7.3 AF pocket)
M = M - along(40.0, 2.2, 32, P - 2 * U, U)
r_hex = 7.3 / np.sqrt(3)
M = M - along(30.0, r_hex, 6, P + 6.5 * U, U)
# M3 countersunk holes (vertical)
for xm in M3_X:
    ycol = float(np.interp(xm, xs, ybot[:, len(zs) // 2]))
    M = M - along(30.0, 1.7, 24, np.array([xm, ycol - 1, 0.0]), np.array([0, 1.0, 0]))
    cone = mf.Manifold.cylinder(1.6, 3.3, 1.7, 32)     # 90 deg countersink, 6.6 mm at the face
    M = M - cone.transform([[1, 0, 0, xm], [0, 0, 1, ycol - 0.01], [0, -1, 0, 0]]).transform(
        [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]])

out = from_mf(M)
path = os.path.join(OUT, "pod2_TowHookPad.stl")
out.export(path)

# --- checks
inter = front.contains(out.vertices) if front.is_watertight else None
print("watertight", out.is_watertight, "volume cm3", round(out.volume / 1000, 2),
      "mass PETG g", round(out.volume / 1000 * 1.27, 1), "bounds", np.round(out.bounds, 1).tolist())
th = yb - ybot
print("pad thickness min/max mm", round(float(th.min()), 2), round(float(th.max()), 2))
# clearance between pad top and skin: sample pad top vertices, nearest skin distance
top = out.vertices[out.vertices[:, 1] > -1.5]
d = trimesh.proximity.closest_point(front, top)[1]
print("pad top to skin distance (mm) max", round(float(d.max()), 3), "median", round(float(np.median(d)), 3))
print("hook exit", P.round(2).tolist(), "axis", U.round(3).tolist(), "M3 at x", M3_X)
