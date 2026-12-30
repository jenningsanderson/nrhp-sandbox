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
 {'gersId':'9e596991-7acf-44eb-83a6-975d71ee7a2a','version':2,
  'outline':[[-117.8657509,45.2116986],[-117.8657281,45.2117005],[-117.8657321,45.2117534],[-117.8657388,45.2117638],[-117.8657509,45.2117741],[-117.8657629,45.2117789],[-117.865775,45.2117808],[-117.8658032,45.2117808],[-117.8658199,45.2117973],[-117.8658608,45.2117968],[-117.8658729,45.2117827],[-117.8659252,45.2117808],[-117.8659246,45.2117628],[-117.8659608,45.2117619],[-117.8659547,45.2116768],[-117.8659246,45.2116773],[-117.8659246,45.2116693],[-117.865889,45.2116698],[-117.8658702,45.2116589],[-117.8658367,45.2116594],[-117.8658199,45.2116716],[-117.8657757,45.2116735],[-117.8657495,45.2116834],[-117.8657509,45.2116986]]},
]
footprints.use(FOOTPRINTS, name='Eaton, Abel E., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='77001115'; AZ=95
# Eaton, Abel E., House, Union — bespoke manual sculpt, tranche17
# Evidence read/viewed: Second Empire c1893, 1.5st brick, bell-cast mansard half-story Palladian E/S round-head N/W, 2.5st mansard tower NE belvedere iron crest circular dormers, enclosed porch east classical columns, segmental windows, bays N/S, triangular door east. Photos east porch/tower, south mansard dormers
b=B(REF,wall=(0.52, 0.34, 0.28),roof=(0.3, 0.3, 0.32),trim=(0.9, 0.88, 0.82),accent=(0.25, 0.3, 0.28))
EAVE=3.9; TOTAL=7.4; FRONT=1  # front edge outward normal [1.0, 0.05], L=5.9m
b.walls(EAVE,mat='wall')
hip_prism(b,-1.18,0.12,12.52,14.66,EAVE,6.35,over=0.35,yaw=-1.520,ridge_frac=0.72)  # mansard steep lower slope
hip_prism(b,-1.18,0.12,9.01,9.09,6.35,TOTAL,over=0.2,yaw=-1.520,ridge_frac=0.5)  # mansard upper slope
panels(b,1,2,0.85,2.75,w=1.00,arch=True,door_at=1)  # edge 1 L=5.9m floor0
panels(b,8,1,0.85,2.75,w=1.00,arch=True,door_at=None)  # edge 8 L=3.2m floor0
panels(b,10,1,0.85,2.75,w=1.00,arch=True,door_at=None)  # edge 10 L=4.1m floor0
panels(b,12,1,0.85,2.75,w=1.00,arch=True,door_at=None)  # edge 12 L=2.8m floor0
panels(b,13,3,0.85,2.75,w=1.00,arch=True,door_at=None)  # edge 13 L=9.4m floor0
panels(b,16,1,0.85,2.75,w=1.00,arch=True,door_at=None)  # edge 16 L=2.8m floor0
panels(b,18,1,0.85,2.75,w=1.00,arch=True,door_at=None)  # edge 18 L=2.6m floor0
panels(b,20,1,0.85,2.75,w=1.00,arch=True,door_at=None)  # edge 20 L=3.5m floor0
tx=max(p[0] for p in b.pts)-1.8; ty=max(p[1] for p in b.pts)-1.8; b.box('wall',tx,ty,0,8.6,3.6,3.6); cone(b,tx,ty,2.7,8.6,10.6)  # NE mansard tower+belvedere approx
b.porch(FRONT,width_frac=0.55,h=3.2,depth=2.0)  # enclosed east porch
dormer(b,b.cx+3.6,b.cy-1.5,4.6,w=1.5,d=1.2,h=1.6,yaw=-1.57); dormer(b,b.cx,b.cy-4.2,4.6,w=1.5,d=1.2,h=1.6,yaw=3.14)  # mansard dormers
b.chimney(-3,2,8.6)
# Independent review fix (tranche17): 2.5-story mansard tower/belvedere was a box buried in the mansard slopes; raised belvedere with iron-crest cap and added enclosed-porch columns.
tx=max(p[0] for p in b.pts)-1.8; ty=max(p[1] for p in b.pts)-1.8; belvedere(b,tx,ty,w=3.4,d=3.4,h0=7.8,h=10.0); porch_cols(b,FRONT,width_frac=0.55,h=3.2,depth=2.0,ncols=3)
finish(b,EAVE,TOTAL,['Second Empire c1893, 1.5st brick, bell-cast mansard half-story Palladian E/S round-head N/W, 2.5st mansard tower NE belvedere iron crest circular dormers, enclosed porch east classical columns, segmental windows, bays N/S, triangular door east. Photos east porch/tower, south mansard dormers', 'Queue footprint 215m2 height 5.834725856781006 floors None score 77.1 front edge 1 extents 12.5x14.7m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
