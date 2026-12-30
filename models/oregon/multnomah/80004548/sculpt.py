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
 {'gersId':'68fe6554-5280-4304-b7b5-5e10e7a54a70','version':2,
  'outline':[[-122.6867496,45.5211772],[-122.6871248,45.5212788],[-122.687272,45.521012],[-122.6868967,45.5209104],[-122.6867555,45.5211665],[-122.6867496,45.5211772]]},
]
footprints.use(FOOTPRINTS, name='Hyland, Olive and Ellsworth, Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80004548'; AZ=35
# Hyland, Olive and Ellsworth, Apartments, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos 1905 three 3st red brick buildings 100x100 lot oriel bays frieze bracketed eaves arch entries flat roof unified footprint walkways lost
b=B(REF,wall=(0.52, 0.27, 0.2),roof=(0.32, 0.3, 0.28),trim=(0.82, 0.76, 0.66),accent=(0.3, 0.25, 0.2))
EAVE=10.6; TOTAL=11.4; FRONT=0  # front edge chosen by compass 90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,8,1,2.7,w=1.0,arch=False,door_at=4)  # edge 0 L=31.3m floor0
panels(b,0,8,4,6,w=1.0,arch=False,door_at=None)  # edge 0 L=31.3m floor1
panels(b,0,8,7.2,9.2,w=1.0,arch=False,door_at=None)  # edge 0 L=31.3m floor2
panels(b,1,8,1,2.7,w=1.0,arch=False,door_at=None)  # edge 1 L=31.6m floor0
panels(b,1,8,4,6,w=1.0,arch=False,door_at=None)  # edge 1 L=31.6m floor1
panels(b,1,8,7.2,9.2,w=1.0,arch=False,door_at=None)  # edge 1 L=31.6m floor2
panels(b,2,8,1,2.7,w=1.0,arch=False,door_at=None)  # edge 2 L=31.4m floor0
panels(b,2,8,4,6,w=1.0,arch=False,door_at=None)  # edge 2 L=31.4m floor1
panels(b,2,8,7.2,9.2,w=1.0,arch=False,door_at=None)  # edge 2 L=31.4m floor2
panels(b,3,8,1,2.7,w=1.0,arch=False,door_at=None)  # edge 3 L=30.4m floor0
panels(b,3,8,4,6,w=1.0,arch=False,door_at=None)  # edge 3 L=30.4m floor1
panels(b,3,8,7.2,9.2,w=1.0,arch=False,door_at=None)  # edge 3 L=30.4m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.28,0.72):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55; b.box('wall',x,y,0.7,min(EAVE-0.4,6.2),1.9,0.95,yaw=yaw); b.box('glass',x+n[0]*0.5,y+n[1]*0.5,1.4,min(EAVE-1.0,5.4),1.25,0.12,yaw=yaw)
finish(b,EAVE,TOTAL,['Nomination+photos 1905 three 3st red brick buildings 100x100 lot oriel bays frieze bracketed eaves arch entries flat roof unified footprint walkways lost', 'Queue footprint 872m2 height None floors 3 score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
