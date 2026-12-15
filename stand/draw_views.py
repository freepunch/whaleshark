# Regenerates docs/img/test_stand_side.png and test_stand_top.png
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon as P
C=150; LE_X=120.4; CH_Y=34.0
af=np.loadtxt('airfoils/E395.dat',skiprows=1)*C
prof=np.load('stand/saddle_profile.npy')
import trimesh, glob
from shapely.ops import unary_union
from shapely.geometry import Polygon
_p=[]
for f in glob.glob('stl/pod/*.stl'):
    t=trimesh.load(f).vertices[trimesh.load(f).faces][:,:,:2]
    _p.append(unary_union([Polygon(x).buffer(0.01) for x in t if Polygon(x).area>1e-4]))
_u=unary_union(_p).buffer(0.5).buffer(-0.5)
_u=max(_u.geoms,key=lambda g:g.area) if _u.geom_type=='MultiPolygon' else _u
pod=np.array(_u.exterior.coords); pod[:,0]-=LE_X; pod[:,1]-=CH_Y
ax_y=27.7-CH_Y; prop_x=330-LE_X+30; R=114.3; H=170; RAIL=89
X0,X1=-270,180
ink='#2c2c2a'; grey='#8a8882'; acc='#1f6fbf'; wood='#c8a46a'; petg='#5b8fd6'
fig,ax=plt.subplots(figsize=(12,5.4),dpi=150)
ax.axhline(-H,color=ink,lw=1.2); ax.text(-300,-H-14,'Bench top',color=ink,fontsize=9)
ax.add_patch(Rectangle((X0,-H),X1-X0,RAIL,fc=wood,ec=ink,lw=0.8)); ax.text(-150,-H+38,'2x4 rail, on edge (89 mm)',fontsize=9,color=ink,ha='center')
ax.fill(pod[:,0],pod[:,1],fc='#ebe8e1',ec=grey,lw=0.8,zorder=1); ax.text(-200,40,'Pod (sits between the two saddles)',fontsize=9,color=ink)
ax.add_patch(P(prof,closed=True,fc=petg,ec=ink,lw=0.8,zorder=2)); ax.text(70,-60,'Printed\nsaddle',ha='center',fontsize=9,color='white',zorder=3)
ax.fill(af[:,0],af[:,1],fc='#cfccc4',ec=ink,lw=0.9,zorder=3)
ax.plot([40,612.5],[16,16],color=ink,lw=2.5,zorder=2); ax.text(380,24,'Boom (free to vibrate)',fontsize=9,color=ink)
ax.plot([584.5,640],[16,127],color=ink,lw=2); ax.text(600,135,'V-tail',fontsize=9,color=ink)
ax.plot([prop_x,prop_x],[ax_y-R,ax_y+R],color=acc,lw=3,zorder=4); ax.text(prop_x+8,ax_y+R-14,'Prop disk, 9 in',color=acc,fontsize=9)
ax.annotate('',xy=(prop_x+30,-H),xytext=(prop_x+30,ax_y-R),arrowprops=dict(arrowstyle='<->',color=acc,lw=1))
ax.text(prop_x+36,(ax_y-R-H)/2-4,f'{H-(R-ax_y):.0f} mm tip clearance',color=acc,fontsize=9)
ax.annotate('',xy=(-285,-H),xytext=(-285,0),arrowprops=dict(arrowstyle='<->',color=ink,lw=0.8))
ax.text(-278,-72,f'{H} mm bench to chord line',fontsize=8,color=ink)
ax.annotate('Leading-edge stop: the pusher\nthrust pushes the wing into it',xy=(-10,2),xytext=(-300,95),fontsize=9,color=ink,arrowprops=dict(arrowstyle='->',color=grey))
ax.annotate('Strap tunnel under the spar',xy=(46,-20),xytext=(-10,-140),fontsize=9,color=ink,arrowprops=dict(arrowstyle='->',color=grey),zorder=5)
ax.annotate('',xy=(-250,140),xytext=(-170,140),arrowprops=dict(arrowstyle='->',color=grey,lw=1.5)); ax.text(-165,136,'Forward',fontsize=9,color=grey)
ax.set_aspect('equal'); ax.set_xlim(-310,680); ax.set_ylim(-195,160); ax.axis('off')
ax.set_title('Side view at the saddle station (to scale, mm, wing LE = 0)',loc='left',fontsize=12,color=ink)
fig.tight_layout(); fig.savefig('docs/img/test_stand_side.png',facecolor='white')
fig,ax=plt.subplots(figsize=(10,6),dpi=150); zr=86
for z in (zr,-zr):
    ax.add_patch(Rectangle((X0,z-19),X1-X0,38,fc=wood,ec=ink,lw=0.8))
    ax.add_patch(Rectangle((-34,z-20),194,40,fc=petg,ec=ink,lw=0.8,zorder=3))
for x in (X0,X1-38): ax.add_patch(Rectangle((x,-zr+19),38,2*zr-38,fc=wood,ec=ink,lw=0.8))
ax.add_patch(Rectangle((-221.4,-46.7),431.4,93.4,fc='#ebe8e1',ec=grey,lw=0.8,alpha=0.8,zorder=2)); ax.text(-120,-4,'Pod',fontsize=9,zorder=4)
ax.add_patch(Rectangle((0,-300),150,600,fc='none',ec=grey,lw=1,ls='--'))
for z in (150,-150): ax.plot([40,612.5],[z,z],color=ink,lw=2.5)
ax.plot([prop_x,prop_x],[-R,R],color=acc,lw=3); ax.text(prop_x+8,-R-22,'Prop',color=acc,fontsize=9)
ax.text(X0,zr+26,'Rail',fontsize=9); ax.text(63,zr-4,'Saddle',fontsize=9,color='white',ha='center',zorder=4)
ax.text(-330,30,'Front crossbar',fontsize=8,ha='right'); ax.annotate('',xy=(-252,0),xytext=(-330,28),arrowprops=dict(arrowstyle='->',lw=0.6))
ax.text(215,-95,'Rear crossbar\n(46 mm below pod)',fontsize=8); ax.annotate('',xy=(165,-60),xytext=(212,-85),arrowprops=dict(arrowstyle='->',lw=0.6))
ax.text(330,165,'Booms',fontsize=9); ax.text(5,280,'Wing chord (span continues both ways)',fontsize=8,color=grey)
ax.annotate('',xy=(-300,zr),xytext=(-300,-zr),arrowprops=dict(arrowstyle='<->',lw=0.8)); ax.text(-310,-60,'172 mm\nrail centres',fontsize=8,ha='right')
ax.annotate('',xy=(X0,-200),xytext=(X1,-200),arrowprops=dict(arrowstyle='<->',lw=0.8)); ax.text((X0+X1)/2,-222,'450 mm rails',fontsize=8,ha='center')
ax.add_patch(Rectangle((prop_x-20,-140),60,280,fc='#d9534f',alpha=0.08,ec='none')); ax.text(prop_x+44,120,'Keep-out:\nnothing here',fontsize=8,color='#b03a36')
ax.set_aspect('equal'); ax.set_xlim(-430,660); ax.set_ylim(-300,300); ax.axis('off')
ax.set_title('Top view (mm). The prop overhangs the frame; nothing sits under it.',loc='left',fontsize=12,color=ink)
fig.tight_layout(); fig.savefig('docs/img/test_stand_top.png',facecolor='white')
