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
 {'gersId':'3fb6968c-bdc8-40e5-9a52-7cfa3ed9164d','version':1,
  'outline':[[-123.0503911,44.9282846],[-123.0503988,44.9281492],[-123.0502971,44.9281464],[-123.0502895,44.9282817],[-123.0503911,44.9282846]]},
]
footprints.use(FOOTPRINTS, name='Wade, William Lincoln, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='78002303'; AZ=95
# Wade, William Lincoln, House, Salem — bespoke manual sculpt, tranche17
# Evidence read/viewed: Carpenter Gothic cottage moved 1971, wood stud daylight basement concrete, front end gable centered paired 3-pane doors rounded arches diamond window Gothic trim, bracketed front porch+bay, south wing blind gable, north bay, 1/1 front windows, two-color paint. Photo east/north gable Gothic window porch bay
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.42, 0.39, 0.36),trim=(0.55, 0.48, 0.4),accent=(0.25, 0.3, 0.28))
EAVE=4.8; TOTAL=8.2; FRONT=2  # front edge outward normal [1.0, -0.04], L=15.0m
b.walls(EAVE,mat='wall')
gable_prism(b,0.74,-1.53,8.02,14.98,EAVE,TOTAL,axis='x',over=0.4,yaw=3.102)  # ridge yaw 178deg, footprint extents 8.0x15.0m
panels(b,0,5,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 0 L=15.0m floor0
panels(b,0,5,3.25,4.45,w=1.00,arch=True,door_at=None)  # edge 0 L=15.0m floor1
panels(b,1,3,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 1 L=8.0m floor0
panels(b,1,3,3.25,4.45,w=1.00,arch=True,door_at=None)  # edge 1 L=8.0m floor1
panels(b,2,3,0.85,2.35,w=1.00,arch=True,door_at=1)  # edge 2 L=15.0m floor0
panels(b,2,3,3.25,4.45,w=1.00,arch=True,door_at=None)  # edge 2 L=15.0m floor1
panels(b,3,3,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 3 L=8.0m floor0
panels(b,3,3,3.25,4.45,w=1.00,arch=True,door_at=None)  # edge 3 L=8.0m floor1
b.porch(FRONT,width_frac=0.8,h=3.0,depth=1.7)  # bracketed front porch
b.chimney(1.5,0,9.0)
# Independent review fix (tranche17): bracketed front porch and bay were a slab; added columned porch, bay and Gothic gablet with diamond window.
porch_cols(b,FRONT,width_frac=0.8,h=3.0,depth=1.7,ncols=5); bay(b,FRONT,t=0.78,w=2.4,depth=0.9,h0=0.3,h1=4.6); gablet(b,FRONT,t=0.5,w=2.0,h0=4.4,h=8.0)
finish(b,EAVE,TOTAL,['Carpenter Gothic cottage moved 1971, wood stud daylight basement concrete, front end gable centered paired 3-pane doors rounded arches diamond window Gothic trim, bracketed front porch+bay, south wing blind gable, north bay, 1/1 front windows, two-color paint. Photo east/north gable Gothic window porch bay', 'Queue footprint 121m2 height None floors None score 77.0 front edge 2 extents 8.0x15.0m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
