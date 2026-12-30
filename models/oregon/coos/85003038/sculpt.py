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
 {'gersId':'881320ae-18c7-4a3d-8dfe-eb5da4c1969c','version':1,
  'outline':[[-124.2151111,43.3719933],[-124.2152104,43.3719931],[-124.21521,43.3719154],[-124.2151031,43.3719157],[-124.215103,43.3718983],[-124.2149823,43.3718987],[-124.2149829,43.3720128],[-124.2151112,43.3720124],[-124.2151111,43.3719933]]},
]
footprints.use(FOOTPRINTS, name='Nasburg--Lockhart House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='85003038'; AZ=125
# Nasburg--Lockhart House, Coos Bay — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2.5st Italianate T-plan balloon frame, wide bracketed eaves paneled frieze, tall 2/2 windows hooded consoles, central E porch, polygonal S bay, gable windows; photo E front
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.36, 0.34, 0.32),trim=(0.96, 0.94, 0.9),accent=(0.45, 0.38, 0.3))
EAVE=8.2; TOTAL=10.6; FRONT=5  # front edge compass 90deg L=12.6m vs nomination/photo front 90deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=8.0m floor0
panels(b,0,3,5.00,6.65,w=1.05,arch=False,door_at=None)  # edge 0 L=8.0m floor1
panels(b,1,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=8.6m floor0
panels(b,1,3,5.00,6.65,w=1.05,arch=False,door_at=None)  # edge 1 L=8.6m floor1
panels(b,2,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=8.7m floor0
panels(b,2,3,5.00,6.65,w=1.05,arch=False,door_at=None)  # edge 2 L=8.7m floor1
panels(b,4,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=9.8m floor0
panels(b,4,3,5.00,6.65,w=1.05,arch=False,door_at=None)  # edge 4 L=9.8m floor1
panels(b,5,4,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 5 L=12.6m floor0
panels(b,5,4,5.00,6.65,w=1.05,arch=False,door_at=None)  # edge 5 L=12.6m floor1
panels(b,6,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=10.4m floor0
panels(b,6,3,5.00,6.65,w=1.05,arch=False,door_at=None)  # edge 6 L=10.4m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
# Independent review (separate agent, tranche7): bracketed eave/frieze band, central porch, polygonal bay, tall hooded windows
band2(b,EAVE-0.55,EAVE,'trim',0.32)
porch_cols(b,FRONT,0.45,3.4,2.0,2)
bay(b,FRONT,0.82,2.6,0.9,0.3,6.4)
finish(b,EAVE,TOTAL,['2.5st Italianate T-plan balloon frame, wide bracketed eaves paneled frieze, tall 2/2 windows hooded consoles, central E porch, polygonal S bay, gable windows; photo E front','Queue footprint 200m2 height None floors None score 100.0 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
