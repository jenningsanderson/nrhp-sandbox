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
 {'gersId':'c2e36edd-d6c0-47dd-8cb7-f65fdc295af7','version':1,
  'outline':[[-123.0409749,44.9452961],[-123.0410709,44.9453214],[-123.0410949,44.9453202],[-123.0411088,44.9453154],[-123.0411162,44.9453042],[-123.0411256,44.9452872],[-123.041099,44.9452796],[-123.0411141,44.9452485],[-123.0411236,44.9452513],[-123.0411266,44.9452452],[-123.0411492,44.9452005],[-123.0411312,44.9451938],[-123.0411495,44.9451562],[-123.0410173,44.9451233],[-123.0409989,44.9451569],[-123.0409888,44.945177],[-123.0409506,44.945252],[-123.0409878,44.9452623],[-123.0409749,44.9452961]]},
]
footprints.use(FOOTPRINTS, name='Gilbert, Andrew T., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='80003350'; AZ=160
# Gilbert, Andrew T., House, Salem — bespoke manual sculpt, tranche17
# Evidence read/viewed: Queen Anne 2st frame drop siding, north/west principal, high hip core 3 gable pavilions, square NE stair tower bracketed pyramidal roof imbricated shingles, hip kitchen south, composition roof cresting finials originally, north veranda wraps NW spindle frieze turned posts, tall 1/1 pairs belt moldings, stucco brick chimneys flared. Photos N/W veranda tower gables
b=B(REF,wall=(0.8, 0.72, 0.62),roof=(0.38, 0.35, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.3, 0.28))
EAVE=6.8; TOTAL=10.6; FRONT=0  # front edge outward normal [0.35, 0.94], L=8.1m
b.walls(EAVE,mat='wall')
hip_prism(b,0.72,-2.27,12.58,16.97,EAVE,TOTAL,over=0.4,yaw=-0.336,ridge_frac=0.45)
panels(b,0,3,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 0 L=8.1m floor0
panels(b,0,3,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 0 L=8.1m floor1
panels(b,6,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 6 L=3.6m floor0
panels(b,6,1,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 6 L=3.6m floor1
panels(b,9,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 9 L=5.3m floor0
panels(b,9,2,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 9 L=5.3m floor1
panels(b,11,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 11 L=4.4m floor0
panels(b,11,1,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 11 L=4.4m floor1
panels(b,12,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 12 L=11.0m floor0
panels(b,12,3,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 12 L=11.0m floor1
panels(b,13,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 13 L=4.0m floor0
panels(b,13,1,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 13 L=4.0m floor1
panels(b,15,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 15 L=8.8m floor0
panels(b,15,3,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 15 L=8.8m floor1
panels(b,16,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 16 L=3.1m floor0
panels(b,16,1,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 16 L=3.1m floor1
panels(b,17,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 17 L=3.9m floor0
panels(b,17,1,4.25,5.75,w=1.00,arch=False,door_at=None)  # edge 17 L=3.9m floor1
tx=max(p[0] for p in b.pts)-1.7; ty=max(p[1] for p in b.pts)-1.7; b.box('wall',tx,ty,0,9.4,3.4,3.4); cone(b,tx,ty,2.7,9.4,12.2,n=4,phase=0.785)  # NE stair tower pyramidal roof
b.porch(FRONT,width_frac=0.75,h=3.4,depth=2.0)  # north veranda
dormer(b,b.cx-3.6,b.cy+3.2,7.4,w=2.4,d=1.7,h=2.0,yaw=0)  # gable pavilion approx
b.chimney(0,-2,11.4)
# Independent review fix (tranche17): north veranda wrapping NW and gable pavilions were a slab/box; added columned veranda and two gablets, tower retained.
porch_cols(b,FRONT,width_frac=0.85,h=3.4,depth=2.0,ncols=4); gablet(b,FRONT,t=0.3,w=2.8,h0=5.6,h=10.2); gablet(b,FRONT,t=0.75,w=2.4,h0=5.6,h=9.6)
finish(b,EAVE,TOTAL,['Queen Anne 2st frame drop siding, north/west principal, high hip core 3 gable pavilions, square NE stair tower bracketed pyramidal roof imbricated shingles, hip kitchen south, composition roof cresting finials originally, north veranda wraps NW spindle frieze turned posts, tall 1/1 pairs belt moldings, stucco brick chimneys flared. Photos N/W veranda tower gables', 'Queue footprint 229m2 height None floors None score 76.8 front edge 0 extents 12.6x17.0m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
