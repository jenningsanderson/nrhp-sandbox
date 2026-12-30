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
 {'gersId':'7f835ad3-cf34-4070-96c7-83e5a327936c','version':1,
  'outline':[[-122.7720361,45.4008288],[-122.7719185,45.4009028],[-122.7719849,45.4009512],[-122.7719618,45.4009657],[-122.7720275,45.4010116],[-122.7721571,45.4009251],[-122.7720361,45.4008288]]},
]
footprints.use(FOOTPRINTS, name='Shaver--Bilyeu House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='93000014'; AZ=130
# Shaver--Bilyeu House, Tigard — bespoke manual sculpt, tranche17
# Evidence read/viewed: Queen Anne Cottage 1906, 1.5st balloon frame moved/reoriented diagonal, hipped roof rectangular+gabled ell, gabled wall dormers east/north eave returns, 36x41ft, verandah wraps 3 sides, drop siding cornerboards, composition roof, 1/1 paired sash, NE cutaway entry. Photos NE/SE verandah+dormers white
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.38, 0.36, 0.34),trim=(0.96, 0.95, 0.92),accent=(0.25, 0.3, 0.28))
EAVE=4.4; TOTAL=8.4; FRONT=1  # front edge outward normal [0.72, 0.7], L=7.5m
b.walls(EAVE,mat='wall')
hip_prism(b,-0.95,0.59,13.19,12.95,EAVE,TOTAL,over=0.4,yaw=-0.844,ridge_frac=0.45)
panels(b,0,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 0 L=12.3m floor0
panels(b,1,2,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 1 L=7.5m floor0
panels(b,2,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=2.4m floor0
panels(b,3,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 3 L=7.2m floor0
panels(b,4,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 4 L=13.9m floor0
panels(b,5,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 5 L=14.2m floor0
b.porch(FRONT,width_frac=0.95,h=3.0,depth=2.0)  # wrap verandah front run
dormer(b,b.cx+2.5,b.cy+3.2,4.8,w=2.0,d=1.6,h=1.9,yaw=0); dormer(b,b.cx+4.2,b.cy,4.8,w=2.0,d=1.6,h=1.9,yaw=-1.57)  # gabled wall dormers N/E
b.chimney(0,2,8.4)
# Independent review fix (tranche17): verandah wrapping three sides was one slab and wall dormers floated as white boxes; added columned verandah runs and front gablet dormer.
porch_cols(b,FRONT,width_frac=0.95,h=3.0,depth=2.0,ncols=5); porch_cols(b,(FRONT+1)%len(b.edges()),width_frac=0.8,h=3.0,depth=1.9,ncols=4); gablet(b,FRONT,t=0.5,w=2.2,h0=3.9,h=7.6)
finish(b,EAVE,TOTAL,['Queen Anne Cottage 1906, 1.5st balloon frame moved/reoriented diagonal, hipped roof rectangular+gabled ell, gabled wall dormers east/north eave returns, 36x41ft, verandah wraps 3 sides, drop siding cornerboards, composition roof, 1/1 paired sash, NE cutaway entry. Photos NE/SE verandah+dormers white', 'Queue footprint 191m2 height 8.9 floors None score 77.2 front edge 1 extents 13.2x13.0m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
