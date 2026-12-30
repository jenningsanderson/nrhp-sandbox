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
 {'gersId':'d29a75a5-7969-42fc-b354-c3e75a3bf686','version':1,
  'outline':[[-122.7108288,42.1957271],[-122.7107414,42.1957097],[-122.7107619,42.1956531],[-122.7105781,42.1956165],[-122.7105587,42.1956701],[-122.7104912,42.1956567],[-122.7104651,42.1957295],[-122.7107468,42.1957883],[-122.7107511,42.1957765],[-122.7108068,42.1957876],[-122.7108288,42.1957271]]},
]
footprints.use(FOOTPRINTS, name='Trinity Episcopal Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish

REF="84003015"; AZ=325  # indep review: view W+S elevations (photo 1/3), not N
# Text: 1894-95 Gothic Revival frame, channel siding, steep gable wood-shingle,
# belfry flared eaves, west narthex pointed stained-glass (triangular/diamond),
# south porch gabled + diamond light, 1/1 diamond-leaded windows, main 24x93ft,
# south former-chapel projection. Photos: white siding, dark steep roof, open
# belfry w/ bell + tall pyramidal spire near west end, west triple window.
b=B(REF, wall=(0.92,0.90,0.85), roof=(0.23,0.20,0.18), trim=(0.96,0.95,0.92), accent=(0.35,0.30,0.25))
b.walls(4.3, mat="wall")
band(b,0.0,0.45,"stone",0.06)
# nave axis from long north edge 6
a,c=b.edges()[6]; u=[(c[0]-a[0]),(c[1]-a[1])]; L=math.hypot(*u); u=[u[0]/L,u[1]/L]
# eastward axis
if u[0]<0: u=[-u[0],-u[1]]
yaw=math.atan2(u[1],u[0]); south=[u[1],-u[0]]
# INDEP REVIEW FIX: render2 nave prism was offset E of footprint (open white
# E/N roof, belfry off ridge). Roof the whole footprint on the nave axis,
# centred on footprint centroid; belfry/narthex/porch share that centreline.
nc=[b.cx,b.cy]
b.gable_roof(4.3,8.4,mat="roof",axis=u,hip=False)
# south projection (chapel/office) lower parallel gable, rooted in footprint bulge
pc=[nc[0]+u[0]*4.5+south[0]*5.4, nc[1]+u[1]*4.5+south[1]*5.4]
gable_prism(b,pc[0],pc[1],12.0,6.0,3.7,6.0,axis="x",over=0.35,yaw=yaw)
# west narthex projecting gable
wc=[nc[0]-u[0]*11.2, nc[1]-u[1]*11.2]
b.box("wall",wc[0],wc[1],0,3.6,2.6,4.6,yaw=yaw)
gable_prism(b,wc[0],wc[1],2.8,4.8,3.6,5.6,axis="x",over=0.3,yaw=yaw)
# windows: north long wall tall leaded, south wall, west triple+diamond
panels(b,6,6,1.1,3.6,w=0.95,arch=True)
panels(b,2,4,1.1,3.4,w=0.9,arch=True)
panels(b,9,3,1.0,3.2,w=0.8)
# diamond light west gable (rotated thin box)
dx,dy=wc[0]-u[0]*1.45, wc[1]-u[1]*1.45
b.box("glass",dx,dy,3.9,4.7,0.75,0.12,yaw=yaw+math.pi/4)
# south porch abbreviated gable
sp=[nc[0]-u[0]*6+south[0]*4.6, nc[1]-u[1]*6+south[1]*4.6]
b.box("wall",sp[0],sp[1],0,2.7,3.2,2.2,yaw=yaw)
gable_prism(b,sp[0],sp[1],3.4,2.4,2.7,4.0,axis="y",over=0.25,yaw=yaw)
b.box("door",sp[0]+south[0]*1.15,sp[1]+south[1]*1.15,0,2.2,1.0,0.12,yaw=yaw)
# belfry near west end on ridge: open stage, bell, flared eaves, spire
bx,by=nc[0]-u[0]*9.0, nc[1]-u[1]*9.0  # on ridge centreline, near W end (photos)
b.box("wall",bx,by,7.4,9.0,2.2,2.2,yaw=yaw)
for sx,sy in [(-0.8,-0.8),(0.8,-0.8),(0.8,0.8),(-0.8,0.8)]:
    px=bx+sx*math.cos(yaw)-sy*math.sin(yaw); py=by+sx*math.sin(yaw)+sy*math.cos(yaw)
    b.box("accent",px,py,9.0,10.6,0.34,0.34,yaw=yaw)
b.box("accent",bx,by,9.2,10.3,1.05,1.05,yaw=yaw)  # bell
b.box("trim",bx,by,10.35,10.65,2.5,2.5,yaw=yaw)  # belfry top plate
cone(b,bx,by,1.75,10.6,11.05,mat="roof",n=4,phase=yaw+math.pi/4)  # flared eaves
cone(b,bx,by,1.45,11.0,14.6,mat="roof",n=4,phase=yaw+math.pi/4)   # spire
finish(b,4.3,14.6,
 ["Text S7: Gothic Revival frame/channel siding, steep wood-shingle gable, belfry flared eaves, west narthex pointed stained glass triangular/diamond, south porch gabled+diamond, 1/1 diamond-leaded windows, main 24x93ft, south chapel projection",
  "Photos viewed pp1/3/5: white siding, dark steep roof, open belfry+bell+tall pyramidal spire west, west triple window under diamond lights, lower south wing"],
 ["Footprint merges nave+south projection (parish hall not separated in polygon); roof split nave/projection inferred from text dims; belfry height estimated from photo proportions (no heightM)",
  "Render iteration noted in REVIEW"],
 az=AZ,height_note="No Overture height; eave/ridge/spire estimated from 24ft nave width + steep pitch in photos")
