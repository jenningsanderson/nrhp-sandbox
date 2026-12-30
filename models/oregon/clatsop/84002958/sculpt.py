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
 {'gersId':'25bcc3dc-c89b-4c31-8281-74bf095e10e6','version':4,
  'outline':[[-123.8242922,46.1858723],[-123.8242688,46.1858733],[-123.8242743,46.1859398],[-123.824268,46.18594],[-123.8242725,46.1859953],[-123.8243102,46.1859939],[-123.8243135,46.1860348],[-123.8244094,46.186031],[-123.8244059,46.1859873],[-123.8244127,46.1859871],[-123.8244095,46.185949],[-123.8244261,46.1859483],[-123.8244219,46.1858976],[-123.824396,46.1858986],[-123.824393,46.1858616],[-123.8242916,46.1858656],[-123.8242922,46.1858723]]},
]
footprints.use(FOOTPRINTS, name='Gray, Capt. J. H. D., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='84002958'; AZ=175
# Gray, Capt. J. H. D., House, Astoria — bespoke manual sculpt, tranche17
# Evidence read/viewed: Steamboat Gothic 1880, 2st narrow end north street, cedar channel siding, 4/4 sash corniced frames, symmetrical front flat porch brackets sawn panels chamfered columns extended east veranda, Eastlake gable ornament N/E/W, west bay, center chimney, round window south. Photos north porch/gable, east/southwest
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.4, 0.37, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=6.3; TOTAL=9.2; FRONT=6  # front edge outward normal [-0.06, 1.0], L=7.4m
b.walls(EAVE,mat='wall')
gable_prism(b,-0.22,1.14,16.89,10.90,EAVE,TOTAL,axis='x',over=0.4,yaw=1.627)  # ridge yaw 93deg, footprint extents 16.9x10.9m
panels(b,1,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 1 L=7.4m floor0
panels(b,1,2,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 1 L=7.4m floor1
panels(b,3,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 3 L=6.1m floor0
panels(b,3,2,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 3 L=6.1m floor1
panels(b,4,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 4 L=2.9m floor0
panels(b,4,1,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 4 L=2.9m floor1
panels(b,5,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 5 L=4.5m floor0
panels(b,5,1,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 5 L=4.5m floor1
panels(b,6,3,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 6 L=7.4m floor0
panels(b,6,3,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 6 L=7.4m floor1
panels(b,7,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 7 L=4.8m floor0
panels(b,7,1,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 7 L=4.8m floor1
panels(b,9,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 9 L=4.2m floor0
panels(b,9,1,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 9 L=4.2m floor1
panels(b,11,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 11 L=5.6m floor0
panels(b,11,2,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 11 L=5.6m floor1
panels(b,13,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 13 L=4.1m floor0
panels(b,13,1,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 13 L=4.1m floor1
panels(b,14,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 14 L=7.8m floor0
panels(b,14,2,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 14 L=7.8m floor1
b.porch(FRONT,width_frac=0.85,h=3.3,depth=1.9)  # flat front porch/veranda
b.chimney(0,0,9.9)  # center chimney
# Independent review fix (tranche17): flat front porch/veranda was a slab; rebuilt on chamfered columns with upper balcony run and Eastlake gablet.
porch_cols(b,FRONT,width_frac=0.85,h=3.3,depth=1.9,ncols=4); porch_cols(b,FRONT,width_frac=0.85,h=6.1,depth=1.7,ncols=4); gablet(b,FRONT,t=0.5,w=2.2,h0=5.8,h=9.0)
finish(b,EAVE,TOTAL,['Steamboat Gothic 1880, 2st narrow end north street, cedar channel siding, 4/4 sash corniced frames, symmetrical front flat porch brackets sawn panels chamfered columns extended east veranda, Eastlake gable ornament N/E/W, west bay, center chimney, round window south. Photos north porch/gable, east/southwest', 'Queue footprint 188m2 height 7.169219970703125 floors None score 77.0 front edge 6 extents 16.9x10.9m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
