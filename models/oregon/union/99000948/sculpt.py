# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'365d3fd2-6753-4192-82cd-a865123ce190','version':2,
  'outline':[[-118.0956151,45.3291861],[-118.0957302,45.3292584],[-118.096023,45.3290349],[-118.0959038,45.3289578],[-118.095889,45.3289686],[-118.0956151,45.3291861]]},
]
footprints.use(FOOTPRINTS, name='Liberty Theater')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="99000948"; AZ=160
# Text+photos: 1910 three-part-block theatre, front (NW, Adams) 42ft=12.8m,
# buff/ochre brick front, red brick side/rear; 2nd level 3 round-arched
# multi-light casements flanked by rectangular casements w/ star transoms,
# brick pilasters; modillion cornice; balcony level diamond-pattern buff/ochre
# brick, one center window; sheet-metal cornice + parapet; ground storefronts
# (1920 facade, later retail); fly gallery rear quarter total 68'8"=20.9m.
b=B(REF, wall=(0.48,0.24,0.18), roof=(0.28,0.25,0.23), trim=(0.76,0.62,0.42), accent=(0.62,0.42,0.24))
b.colors["buff"]=(0.72,0.56,0.36); b.colors["dark"]=(0.20,0.16,0.14)
b.walls(11.6)                      # INDEP: main mass raised (was 10.0, fly tower dominated vs photo/text 42ft front, fly +24'6)
for _k in range(8):  # INDEP segmented roof tiles (fan read as red triangle)
    _t=0.06+_k*0.085; _cx,_cy=lerp([9.7,13.7],[-13.1,-11.3],_t) if False else (9.7+(-13.1-9.7)*_t,13.7+(-11.3-13.7)*_t)
    b.box("roof",_cx,_cy,11.55,11.85,11.4,3.4,yaw=math.radians(-47))
# fly tower: rear quarter polygon interpolated along side edges
A,Bc,C,D=b.pts[0],b.pts[1],b.pts[2],b.pts[3]
lerp=lambda p,q,t:[p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t]
fly=[lerp(A,D,0.75),lerp(Bc,C,0.75),C,D]  # INDEP: rear QUARTER per text (was 0.66)
b.walls(20.9,11.4,"wall",fly)
cx=sum(p[0] for p in fly)/4; cy=sum(p[1] for p in fly)/4
for i in range(4): b.tri("roof",[cx,20.95,-cy],b.P(fly[(i+1)%4],20.95),b.P(fly[i],20.95))
b.walls(21.25,20.9,"wall",fly)     # fly parapet
# buff front facade overlay on edge0 to 12.8
a,c=b.edges()[0]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2+n[0]*0.10,(a[1]+c[1])/2+n[1]*0.10
b.box("buff",mx,my,0,12.8,L,0.22,yaw=yaw)
# pilasters flanking center group + corners
for t in (0.04,0.30,0.70,0.96):
    x=a[0]+(c[0]-a[0])*t+n[0]*0.28; y=a[1]+(c[1]-a[1])*t+n[1]*0.28
    b.box("accent",x,y,3.9,9.3,0.55,0.25,yaw=yaw)
# ground storefronts (2 retail), sign band
panels(b,0,2,0.25,3.5,w=4.2)
b.box("trim",mx+n[0]*0.18,my+n[1]*0.18,3.55,4.05,L*0.96,0.18,yaw=yaw)
# second level: rect - 3 arched - rect
panels(b,0,5,5.1,7.9,w=1.25,arch=False)
for t in (0.375,0.5,0.625):
    x=a[0]+(c[0]-a[0])*t+n[0]*0.34; y=a[1]+(c[1]-a[1])*t+n[1]*0.34
    b.box("trim",x,y,7.9,8.65,0.85,0.16,yaw=yaw); b.box("glass",x+n[0]*0.05,y+n[1]*0.05,7.9,8.5,0.62,0.16,yaw=yaw)
# modillion cornice at 9.3, diamond-pattern balcony band 9.5-12.0, top cornice
b.box("trim",mx+n[0]*0.30,my+n[1]*0.30,9.15,9.55,L+0.3,0.55,yaw=yaw)
for k in range(11):
    t=(k+0.5)/11; x=a[0]+(c[0]-a[0])*t+n[0]*0.42; y=a[1]+(c[1]-a[1])*t+n[1]*0.42
    b.box("accent",x,y,8.85,9.18,0.28,0.3,yaw=yaw)
b.box("buff",mx+n[0]*0.16,my+n[1]*0.16,9.55,12.05,L*0.98,0.2,yaw=yaw)  # INDEP: photo diamond lattice is dark on buff
# diamond pattern: small buff diamonds (facade-plane quads) in 3 rows
d=[(c[0]-a[0])/L,(c[1]-a[1])/L]
for row,h in enumerate((10.05,10.85,11.65)):
    for k in range(9):
        t=(k+0.5+(0.5 if row%2 else 0))/9.5
        x=a[0]+(c[0]-a[0])*t+n[0]*0.30; y=a[1]+(c[1]-a[1])*t+n[1]*0.30
        P=lambda du,dh:[x+d[0]*du,h+dh,-(y+d[1]*du)]
        b.quad("dark",P(0,0.34),P(0.42,0),P(0,-0.34),P(-0.42,0))
panels(b,0,1,10.15,11.75,w=1.1)    # center balcony-level window
b.box("dark",mx+n[0]*0.32,my+n[1]*0.32,12.05,12.45,L+0.35,0.6,yaw=yaw)  # sheet-metal cornice
b.box("buff",mx+n[0]*0.10,my+n[1]*0.10,12.45,12.8,L,0.25,yaw=yaw)      # parapet
# side walls: NE (edge1) blank red brick + balcony fire escape; rear doors
panels(b,2,2,0.1,2.6,w=1.1,doors=(0,1))
ex,ey=lerp(Bc,C,0.18); b.box("dark",ex-0.8,ey+0.8,4.6,4.75,2.6,1.0,yaw=yaw)
finish(b,12.8,20.9,
 ["Text S7: 1910 three-part block, front elevation 42ft, primary elevation NW on Adams; buff/ochre brick front, red brick side/rear; second level three round-arched multi-light casements flanked by rectangular casements with star-pattern transoms, brick pilasters; modillion cornice; balcony level buff/ochre diamond-pattern brick with one center window; sheet-metal cornice, parapet; fly gallery raises rear quarter to 68ft8in; ground ticket booth/doors replaced by retail storefronts",
  "Photos viewed: front 5-window second level, diamond band, storefronts; blank red-brick side wall; tall blank rear fly tower"],
 ["Diamond brickwork approximated with applied buff diamonds; star transom muntins, ghost sign, interior not modelled; main roof form behind parapet inferred flat",
  "Render1: azimuth hid NW front behind fly tower/side wall - render2 from north (front+diamond band+side); centroid-fan roof replaced with rotated slab"],
 az=AZ,height_note="Text heights adopted: front 42ft=12.8m eave/parapet, fly tower total 68'8=20.9m (Overture height null)")
