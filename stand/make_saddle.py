"""WhaleShark test stand wing saddle. Run from the repo root: python3 stand/make_saddle.py
Needs numpy, shapely, trimesh, manifold3d. Writes stl/stand/TestStand_WingSaddle.stl.
H = bench to wing chord line, RAIL = height of the board the saddle sits on (a 2x4 on edge is 89 mm)."""
import numpy as np, trimesh
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
C=150.0
pts=np.loadtxt('airfoils/E395.dat',skiprows=1)*C
i0=np.argmin(pts[:,0])
lower=pts[i0:]            # LE -> TE along lower surface
lower=lower[np.argsort(lower[:,0])]
yl=lambda x: np.interp(x, lower[:,0], lower[:,1])
H=170.0; RAIL=89.0; FOAM=3.0
yb=-(H-RAIL)               # saddle bottom, chord line = 0
xs=np.linspace(0,140,141)
top=[(x, yl(x)-FOAM) for x in xs]
body=[(-14,yb),(-14,6),(-4,6),(-4,yl(0)-FOAM)]+top+[(140,yb)]
prof=Polygon(body).buffer(0)
prof=unary_union([prof, box(-34,yb,-14,yb+6), box(140,yb,160,yb+6)])
slot=box(32,-24,60,-17)    # strap slot under the spar
prof=prof.difference(slot)
prof=prof.difference(box(-6,yb+10,26,-16)).difference(box(66,yb+10,130,-14))
W=40.0
m=trimesh.creation.extrude_polygon(prof, W)          # extrude along +z (span)
holes=[]
for x in (-24,150):
    c=trimesh.creation.cylinder(radius=2.25,height=30,sections=48)
    c.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0]))
    c.apply_translation([x,yb+3,W/2]); holes.append(c)
m=m.difference(trimesh.util.concatenate(holes),engine='manifold')
print('watertight',m.is_watertight,'volume cm3',round(m.volume/1000,1),'bounds',np.round(m.bounds,1))
print('lower surface y range 0..140:',round(min(yl(xs)),2),round(max(yl(xs)),2),' saddle height',round(max(yl(xs))-FOAM-yb,1),'to',round(6-yb,1))
m.export('stl/stand/TestStand_WingSaddle.stl')
np.save('stand/saddle_profile.npy', np.array(prof.exterior.coords))
