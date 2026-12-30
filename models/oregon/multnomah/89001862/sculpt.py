# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'74d4ffde-b6e3-4c8e-a434-e989712f4782','version':1,
  'outline':[[-122.6985019,45.5206081],[-122.6985024,45.5207364],[-122.6985365,45.5207363],[-122.6985367,45.5207824],[-122.6985645,45.5207823],[-122.6985645,45.5207872],[-122.6986738,45.520787],[-122.6986734,45.5206955],[-122.698705,45.5206954],[-122.6987046,45.5205975],[-122.6985443,45.5205978],[-122.6985443,45.520608],[-122.6985019,45.5206081]]},
]
footprints.use(FOOTPRINTS, name='MacMaster, William and Annie, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='89001862'; AZ=95
# MacMaster, William and Annie, House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Colonial Revival 1895 Whidden&Lewis, 2.5st weatherboard brick foundation, 29x67ft long N-S, hipped roof attic cornice Classical entablature, pilaster corners round-arch dormers, 2st polygonal bay north facade, Palladian stair window, colossal tetrastyle Greek Doric portico east + inner portico deck. Photos aerial/east portico, west dormers/bay
b=B(REF,wall=(0.72, 0.66, 0.58),roof=(0.4, 0.38, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=7.4; TOTAL=10.0; FRONT=0  # front edge outward normal [1.0, 0.0], L=14.2m
b.walls(EAVE,mat='wall')
hip_prism(b,-1.76,-0.18,19.27,14.55,EAVE,TOTAL,over=0.4,yaw=1.574,ridge_frac=0.45)
panels(b,0,4,0.85,2.35,w=1.00,arch=False,door_at=2)  # edge 0 L=14.2m floor0
panels(b,0,4,4.55,6.05,w=1.00,arch=False,door_at=None)  # edge 0 L=14.2m floor1
panels(b,1,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 1 L=2.7m floor0
panels(b,1,1,4.55,6.05,w=1.00,arch=False,door_at=None)  # edge 1 L=2.7m floor1
panels(b,2,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=5.1m floor0
panels(b,2,1,4.55,6.05,w=1.00,arch=False,door_at=None)  # edge 2 L=5.1m floor1
panels(b,5,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 5 L=8.5m floor0
panels(b,5,2,4.55,6.05,w=1.00,arch=False,door_at=None)  # edge 5 L=8.5m floor1
panels(b,6,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 6 L=10.1m floor0
panels(b,6,3,4.55,6.05,w=1.00,arch=False,door_at=None)  # edge 6 L=10.1m floor1
panels(b,7,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 7 L=2.5m floor0
panels(b,7,1,4.55,6.05,w=1.00,arch=False,door_at=None)  # edge 7 L=2.5m floor1
panels(b,8,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 8 L=10.8m floor0
panels(b,8,3,4.55,6.05,w=1.00,arch=False,door_at=None)  # edge 8 L=10.8m floor1
panels(b,9,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 9 L=12.5m floor0
panels(b,9,3,4.55,6.05,w=1.00,arch=False,door_at=None)  # edge 9 L=12.5m floor1
panels(b,11,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 11 L=3.3m floor0
panels(b,11,1,4.55,6.05,w=1.00,arch=False,door_at=None)  # edge 11 L=3.3m floor1
band(b,7.0,7.45,'trim',0.16)  # Classical entablature
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2; b.box('trim',mx+n[0]*1.6,my+n[1]*1.6,7.3,7.75,min(L*0.8,13),3.4,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
for t in (0.18,0.39,0.61,0.82): b.box('trim',a[0]+(c[0]-a[0])*t+n[0]*2.9,a[1]+(c[1]-a[1])*t+n[1]*2.9,0,7.3,0.55,0.55)  # colossal tetrastyle portico
dormer(b,b.cx+3.4,b.cy+2.5,8.0,w=1.5,d=1.3,h=1.6,yaw=-1.57); dormer(b,b.cx+3.4,b.cy-2.5,8.0,w=1.5,d=1.3,h=1.6,yaw=-1.57)  # round-arch dormers
b.chimney(-2,3,10.8); b.chimney(-2,-4,10.8)
# Independent review fix (tranche17): colossal portico read, but two-story polygonal north bay and inner portico deck were missing; added bay and deck band.
bay(b,FRONT,t=0.9,w=3.0,depth=1.0,h0=0.3,h1=7.2); band(b,3.55,3.85,'trim',0.14)
finish(b,EAVE,TOTAL,['Colonial Revival 1895 Whidden&Lewis, 2.5st weatherboard brick foundation, 29x67ft long N-S, hipped roof attic cornice Classical entablature, pilaster corners round-arch dormers, 2st polygonal bay north facade, Palladian stair window, colossal tetrastyle Greek Doric portico east + inner portico deck. Photos aerial/east portico, west dormers/bay', 'Queue footprint 288m2 height 9.3 floors 2 score 77.0 front edge 0 extents 19.3x14.5m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
