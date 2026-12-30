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
 {'gersId':'3afbfc81-1104-4b68-87eb-5e8faec1ea79','version':2,
  'outline':[[-123.0982348,44.0559747],[-123.0984618,44.0560092],[-123.098462,44.0559894],[-123.0984642,44.0557179],[-123.0984657,44.05553],[-123.0982214,44.055531],[-123.0982249,44.0559442],[-123.0982391,44.0559441],[-123.0982348,44.0559747]]},
]
footprints.use(FOOTPRINTS, name='McCracken Brothers Motor Freight Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05001055'; AZ=35
# McCracken Brothers Motor Freight Building, Eugene — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Industrial Deco concrete south inscribed Deco entry pilasters pent sign glass block dock
b=B(REF,wall=(0.8, 0.76, 0.68),roof=(0.38, 0.36, 0.33),trim=(0.68, 0.62, 0.55),accent=(0.3, 0.35, 0.38))
EAVE=6.4; TOTAL=7.2; FRONT=4  # front edge chosen by compass -90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,3,2.8,4.2,w=1.0,arch=False,door_at=None)  # edge 0 L=18.6m floor0
panels(b,0,3,5,6.0,w=0.9,arch=False,door_at=None)  # edge 0 L=18.6m floor1
panels(b,2,4,2.8,4.2,w=1.0,arch=False,door_at=None)  # edge 2 L=30.0m floor0
panels(b,2,4,5,6.0,w=0.9,arch=False,door_at=None)  # edge 2 L=30.0m floor1
panels(b,3,3,2.8,4.2,w=1.0,arch=False,door_at=None)  # edge 3 L=20.8m floor0
panels(b,3,3,5,6.0,w=0.9,arch=False,door_at=None)  # edge 3 L=20.8m floor1
panels(b,4,3,2.8,4.2,w=1.0,arch=False,door_at=1)  # edge 4 L=19.5m floor0
panels(b,4,3,5,6.0,w=0.9,arch=False,door_at=None)  # edge 4 L=19.5m floor1
panels(b,5,7,2.8,4.2,w=1.0,arch=False,door_at=None)  # edge 5 L=45.7m floor0
panels(b,5,7,5,6.0,w=0.9,arch=False,door_at=None)  # edge 5 L=45.7m floor1
panels(b,7,1,2.8,4.2,w=1.0,arch=False,door_at=None)  # edge 7 L=3.4m floor0
panels(b,7,1,5,6.0,w=0.9,arch=False,door_at=None)  # edge 7 L=3.4m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
x=(a[0]+c[0])/2+n[0]*0.35; y=(a[1]+c[1])/2+n[1]*0.35; b.box('trim',x,y,0,3.6,3.2,0.7,yaw=yaw); b.box('door',x+n[0]*0.4,y+n[1]*0.4,0,3.0,1.4,0.15,yaw=yaw); b.box('accent',x+n[0]*0.45,y+n[1]*0.45,3.7,4.25,4.2,0.18,yaw=yaw)
finish(b,EAVE,TOTAL,['Nomination+photos Industrial Deco concrete south inscribed Deco entry pilasters pent sign glass block dock', 'Queue footprint 983m2 height 6.104728698730469 floors None score 100.0 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
