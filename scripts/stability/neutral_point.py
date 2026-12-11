"""
Neutral point estimate for WhaleShark as built.

A small vortex-lattice model (horseshoe vortices, numpy only) of the
straight wing and the inverted V-tail, plus hand corrections for the pod
and for tail effectiveness. Written because the XFLR5 model in the docs
was built on the earlier 1050 mm / 400 mm / 29 degree layout.

Run:  python3 neutral_point.py

All lengths in metres, x aft from the wing leading edge, z up.
The neutral point in linear theory depends only on geometry, so wing
incidence, tail incidence and weight do not enter.
"""
import numpy as np

# ---- Geometry as built (docs/DESIGN.md, docs/BUILD.md, site top view) ----
SPAN = 1.191          # wing span, rectangular, through the pod
CHORD = 0.150         # wing chord (= MAC)
TAIL_LE_X = 0.5845    # tail leading edge behind wing LE
TAIL_CHORD = 0.120
TAIL_PANEL = 0.187    # flat length of each V panel, boom end to apex
TAIL_ANGLE = 36.5     # degrees above horizontal, apex up (inverted V)
BOOM_Y = 0.150        # booms 150 mm either side of centre
TAIL_Z = 0.0          # assumption: boom ends level with the wing chord plane

# Pod, read from the to-scale top and side views: nose 221 mm ahead of the LE,
# tail 210 mm behind it, about 60 mm wide and tall, wider at the saddle.
POD_LEN = 0.431
POD_DIAMETERS = (0.0, 0.07, 0.09)   # 0 = pod ignored
POD_FULLNESS = 0.6                  # pod volume / enclosing cylinder (assumed)
MUNK_K = 0.9                        # apparent-mass factor for a body of this fineness

# Tail effectiveness: dynamic pressure ratio, real NACA 0012 lift slope at
# Re ~200k, hinge gaps on a printed surface. 1.0 = ideal inviscid.
TAIL_EFF = (1.0, 0.85, 0.70)

DELTA = 0.002   # vortex core radius, regularises wing wake passing near the tail


def seg_v(P, A, B):
    r1 = P - A; r2 = P - B; r0 = B - A
    c = np.cross(r1, r2)
    den = np.einsum('...i,...i', c, c) + DELTA**2 * (r0 @ r0)
    n1 = np.linalg.norm(r1, axis=-1)[..., None]
    n2 = np.linalg.norm(r2, axis=-1)[..., None]
    k = np.einsum('...i,...i', r0, r1/n1 - r2/n2) / (4*np.pi*den)
    return c * k[..., None]


def horseshoe(P, A, B, far=1e3):
    f = np.array([far, 0, 0])
    return seg_v(P, A + f, A) + seg_v(P, A, B) + seg_v(P, B, B + f)


def surface(le, chord, nc):
    out = []
    for a, b in zip(le[:-1], le[1:]):
        n = np.cross([1, 0, 0], b - a); n /= np.linalg.norm(n)
        if n[2] < 0:
            n = -n
        for i in range(nc):
            x0, dx = chord*i/nc, chord/nc
            out.append((a + [x0 + dx/4, 0, 0], b + [x0 + dx/4, 0, 0],
                        (a + b)/2 + [x0 + 3*dx/4, 0, 0], n))
    return out


def model(span, tail_le, panel, angle, nsw=60, nst=20, nc=8):
    eta = np.sin(np.linspace(-np.pi/2, np.pi/2, 2*nsw + 1))
    wing = [np.array([0, span/2*e, 0.0]) for e in eta]
    g = np.radians(angle); dy, dz = panel*np.cos(g), panel*np.sin(g)
    t = 0.5*(1 - np.cos(np.linspace(0, np.pi, nst + 1)))
    right = [np.array([tail_le, BOOM_Y - dy*u, TAIL_Z + dz*u]) for u in t]
    left = [np.array([tail_le, -BOOM_Y + dy*u, TAIL_Z + dz*u]) for u in t]
    w = surface(wing, CHORD, nc)
    return w + surface(left, TAIL_CHORD, nc) + surface(right, TAIL_CHORD, nc), len(w)


def lift_per_panel(pans, alpha_deg):
    a = np.radians(alpha_deg)
    V = np.array([np.cos(a), 0, np.sin(a)])
    A, B, C, N = (np.array([p[i] for p in pans]) for i in range(4))
    M = np.column_stack([np.einsum('ij,ij->i', horseshoe(C, A[j], B[j]), N)
                         for j in range(len(pans))])
    G = np.linalg.solve(M, -N @ V)
    F = G[:, None]*np.cross(V, B - A)
    return F[:, 2]*np.cos(a) - F[:, 0]*np.sin(a), ((A + B)/2)[:, 0]


def analyse(span, tail_le, panel, angle, label):
    S = span*CHORD
    pans, nw = model(span, tail_le, panel, angle)
    L0, x = lift_per_panel(pans, 0.0)
    L2, _ = lift_per_panel(pans, 2.0)
    dCL = (L2 - L0)/np.radians(2)/(0.5*S)
    w, t = slice(0, nw), slice(nw, None)
    CLaw, CLat = dCL[w].sum(), dCL[t].sum()
    xw = (dCL[w]*x[w]).sum()/CLaw
    xt = (dCL[t]*x[t]).sum()/CLat
    print(f"\n{label}")
    print(f"  CL_alpha wing {CLaw:.2f}/rad, tail {CLat:.3f}/rad (on wing area)")
    print(f"  wing aerodynamic centre {xw*1000:.1f} mm, tail lift acts at {xt*1000:.0f} mm")
    for kt in TAIL_EFF:
        for D in POD_DIAMETERS:
            vol = np.pi/4*D*D*POD_LEN*POD_FULLNESS
            cma_pod = 2*MUNK_K*vol/(S*CHORD)        # destabilising, per rad
            CLa = CLaw + kt*CLat
            xnp = (CLaw*xw + kt*CLat*xt)/CLa - cma_pod*CHORD/CLa
            print(f"  tail eff {kt:.2f}, pod {D*1000:3.0f} mm: "
                  f"NP {xnp*1000:5.1f} mm behind LE ({xnp/CHORD*100:4.1f}% chord)")


if __name__ == '__main__':
    analyse(SPAN, TAIL_LE_X, TAIL_PANEL, TAIL_ANGLE, "As built: 1191 mm span, 578 mm arm, 36.5 deg")
    # Earlier layout for comparison. Panel length back-solved from the
    # documented horizontal tail volume of 0.61 with projected area.
    old_panel = 0.61*1.050*CHORD*CHORD/0.400/np.cos(np.radians(29))/TAIL_CHORD/2
    analyse(1.050, 0.0375 + 0.400 - 0.030, old_panel, 29.0,
            "XFLR5-era layout: 1050 mm span, 400 mm arm, 29 deg")
