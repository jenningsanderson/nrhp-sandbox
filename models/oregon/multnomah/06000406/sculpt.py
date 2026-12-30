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
 {'gersId':'261a7531-dfab-4214-88bd-ff19f7d685be','version':1,
  'outline':[[-122.6876094,45.5211038],[-122.6876198,45.5210845],[-122.687742,45.5211169],[-122.6877313,45.5211367],[-122.6877972,45.5211542],[-122.6878405,45.5211656],[-122.6878608,45.5211279],[-122.687834,45.5211208],[-122.6878723,45.5210499],[-122.6878991,45.521057],[-122.6879382,45.5209845],[-122.6879231,45.5209805],[-122.687968,45.5208973],[-122.6876079,45.520802],[-122.6875363,45.5209347],[-122.687462,45.5210725],[-122.6874708,45.5210748],[-122.6874909,45.5210801],[-122.6874946,45.5210734],[-122.6876094,45.5211038]]},
]
footprints.use(FOOTPRINTS, name='Mallory Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="06000406"; AZ=105
# Text+photos: 1912 8-story Neo-Classical Revival reinforced-concrete hotel,
# 7 floors of south-facing H atop 1-story full-parcel base (footprint is the
# H, rotated ~21deg); tan brick common bond dark mortar, paired 1/1 windows,
# east facade 3 bays (coupled pairs, tripartite 8th, center A:B:B + fire
# escape balconies), bracketed beltcourse/cast-stone trim 1st-2nd, stucco
# banding 8th, pronounced bracketed overhanging cornice, ground tripartite
# windows + cast-stone panels, center east entrance w/ metal marquee, south
# secondary entrance oversized brick surround; north utilitarian plaster.
b=B(REF, wall=(0.72,0.60,0.44), roof=(0.35,0.33,0.30), trim=(0.86,0.80,0.68), accent=(0.22,0.20,0.18))
b.colors["stone"]=(0.66,0.54,0.40)
b.walls(29.0)
band(b,0,4.6,"stone",0.10)                 # rusticated ground/base
band(b,4.6,5.15,"trim",0.22)               # bracketed beltcourse
band(b,25.1,26.0,"trim",0.12)              # 8th-floor stucco banding
band(b,28.55,29.55,"trim",0.42)            # overhanging cornice
# INDEP REVIEW roof cap: ear-clip exact H footprint, each triangle
# subdivided x16 (single fan/ear tris + painter sort read as open tray with
# far windows through roof in render2)
pts=list(b.pts)
def _area(p): return sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))/2
if _area(pts)<0: pts=pts[::-1]
def _cross(o,a,c): return (a[0]-o[0])*(c[1]-o[1])-(a[1]-o[1])*(c[0]-o[0])
def _in(p,a,c,d): return _cross(a,c,p)>=0 and _cross(c,d,p)>=0 and _cross(d,a,p)>=0
def _sub(a,c,d,n):
    if n==0: b.tri("roof",b.P(a,29.35),b.P(c,29.35),b.P(d,29.35)); return
    m=lambda p,q:[(p[0]+q[0])/2,(p[1]+q[1])/2]
    ab,bc,ca=m(a,c),m(c,d),m(d,a)
    for tri in [(a,ab,ca),(ab,c,bc),(ca,bc,d),(ab,bc,ca)]: _sub(*tri,n-1)
guard=0
while len(pts)>3 and guard<500:
    guard+=1; done=False
    for i in range(len(pts)):
        a,c,d=pts[i-1],pts[i],pts[(i+1)%len(pts)]
        if _cross(a,c,d)<=0: continue
        if any(_in(p,a,c,d) for j,p in enumerate(pts) if p not in (a,c,d)): continue
        _sub(a,c,d,2); pts.pop(i); done=True; break
    if not done: break
if len(pts)==3: _sub(pts[0],pts[1],pts[2],2)
# windows every substantial edge: ground tripartite + floors 2-8 paired
for idx,(a,c) in enumerate(b.edges()):
    L=math.hypot(c[0]-a[0],c[1]-a[1])
    if L<4.5: continue
    n=max(1,int(L//2.7))
    panels(b,idx,n,1.0,3.7,w=2.0)
    for f in range(7):
        h0=6.0+f*3.28
        panels(b,idx,n,h0,min(h0+1.9,28.3),w=1.45 if f<6 else 1.8)
# east entrance (edge14 center): marquee, full-glass doors, fire escape above
a,c=b.edges()[14]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
b.box("accent",mx+n[0]*1.15,my+n[1]*1.15,3.9,4.25,5.2,2.5,yaw=yaw)   # marquee
b.box("glass",mx+n[0]*0.22,my+n[1]*0.22,0.05,3.8,2.6,0.25,yaw=yaw)   # doors+transom
for f in range(6):                                                    # fire-escape balconies
    h=7.6+f*3.28
    b.box("accent",mx+n[0]*0.55,my+n[1]*0.55,h,h+0.12,3.4,1.1,yaw=yaw)
    b.box("accent",mx+n[0]*1.05,my+n[1]*1.05,h,h+0.95,3.4,0.08,yaw=yaw)
for h in (21.5,28.0):                                                # decorative balconies 6th/8th
    for t in (0.22,0.78):
        x=a[0]+(c[0]-a[0])*t+n[0]*0.5; y=a[1]+(c[1]-a[1])*t+n[1]*0.5
        b.box("trim",x,y,h,h+0.18,3.0,1.0,yaw=yaw)
# south secondary entrance (edge12, second bay from east) + blade sign
a,c=b.edges()[12]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
x=a[0]+(c[0]-a[0])*0.82; y=a[1]+(c[1]-a[1])*0.82
b.box("trim",x+n[0]*0.18,y+n[1]*0.18,0,4.1,2.4,0.3,yaw=yaw)
b.box("door",x+n[0]*0.3,y+n[1]*0.3,0.05,3.4,1.6,0.25,yaw=yaw)
b.box("accent",x+n[0]*1.0,y+n[1]*1.0,4.3,6.4,0.18,1.6,yaw=yaw)
# rooftop bulkhead (photo: low penthouse/sign base)
for _k in (-2,0,2): b.box("wall",b.cx-3+_k*0.93,b.cy-6+_k*0.36,29.3,30.4,2.05,4.5,yaw=math.radians(21))  # INDEP segmented bulkhead
finish(b,29.0,30.1,
 ["Text S7: 1912 eight-story Neo-Classical Revival reinforced-concrete hotel, 7 floors of south-facing H atop one-story full-parcel base; tan brick common bond, dark mortar; paired 1/1 double-hung windows; east facade 3 bays, coupled pairs, tripartite 8th floor, center A:B:B with fire-escape balconies; bracketed beltcourse + cast-stone trim between 1st/2nd, stucco banding 8th, pronounced bracketed overhanging cornice; ground tripartite windows with cast-stone panels; center east entrance with metal marquee; south secondary entrance oversized brick surround + blade sign; north utilitarian plaster",
  "Photos viewed: 8-story tan-brick H block, rusticated base, cornice, marquee entrance, regular paired windows, MALLORY rooftop sign on west elevation"],
 ["A:B:B center-bay rhythm and balcony details simplified to paired windows + balconies; rooftop sign lettering not modelled (bulkhead only); lightwell windows from footprint edges",
  "Render1: centroid-fan roof threw dark triangles across H lightwell, base too grey, windows sparse vs paired photo rhythm; render2 H-leg roof slabs, tan rusticated base, denser paired windows, SE azimuth for east entrance"],
 az=AZ,height_note="Overture heightM 30.1/8 floors adopted as cornice top (bulkhead to 31.0 excluded from total); eave 29.0")
