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
 {'gersId':'4858c8af-0dcf-4864-adb1-0a0834ec5877','version':2,
  'outline':[[-121.523689,45.707667],[-121.523693,45.70775],[-121.523759,45.707749],[-121.523758,45.707736],[-121.523873,45.707733],[-121.523871,45.707681],[-121.523829,45.707682],[-121.523826,45.707623],[-121.523747,45.707625],[-121.523749,45.707666],[-121.523689,45.707667]]},
]
footprints.use(FOOTPRINTS, name='Slade, J. E., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='89000065'; AZ=170
# Slade, J. E., House, Hood River — bespoke manual sculpt, tranche17
# Evidence read/viewed: English Arts/Crafts 1913-14, 1.5st rectangular 45x48ft common-bond red brick, steep intersecting gables partial returns shingles, south upper shingle room hip, 3 brick chimneys exterior east stepped north, multi-pane casements paired/bays, north State St projecting gable arched porch entry low rail, 2 north dormers, east screened brick porch. Photos north arched porch/dormers/steep brick gable
b=B(REF,wall=(0.56, 0.36, 0.29),roof=(0.36, 0.33, 0.3),trim=(0.9, 0.85, 0.76),accent=(0.25, 0.3, 0.28))
EAVE=4.8; TOTAL=9.2; FRONT=3  # front edge outward normal [-0.04, 1.0], L=8.9m
b.walls(EAVE,mat='wall')
gable_prism(b,-0.73,-0.30,11.83,11.54,EAVE,TOTAL,axis='x',over=0.4,yaw=3.175)  # ridge yaw 182deg, footprint extents 14.1x13.7m
panels(b,0,3,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 0 L=9.2m floor0
panels(b,1,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 1 L=5.1m floor0
panels(b,3,3,0.85,2.55,w=1.00,arch=False,door_at=1)  # edge 3 L=8.9m floor0
panels(b,4,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 4 L=5.8m floor0
panels(b,5,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 5 L=3.3m floor0
panels(b,6,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 6 L=6.5m floor0
panels(b,7,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 7 L=6.1m floor0
panels(b,8,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 8 L=4.5m floor0
panels(b,9,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 9 L=4.7m floor0
b.porch(FRONT,width_frac=0.38,h=3.4,depth=2.0)  # arched north porch approx
dormer(b,b.cx-3.0,b.cy+4.4,6.0,w=1.5,d=1.3,h=1.4,yaw=0); dormer(b,b.cx+1.5,b.cy+4.4,6.0,w=1.5,d=1.3,h=1.4,yaw=0)  # two north dormers reseated
b.chimney(5,2,10.0); b.chimney(2,5,10.0); b.chimney(-3,-2,9.8)  # three brick chimneys
# Independent review fix (tranche17): arched north porch entry and dormers were a slab/brick roof boxes; added arch front, porch columns and dormer gablets.
arch_front(b,FRONT,t=0.5,w=2.6,h0=0.2,h1=4.4); porch_cols(b,FRONT,width_frac=0.38,h=3.4,depth=2.0,ncols=3); gablet(b,FRONT,t=0.25,w=1.7,h0=5.4,h=8.8); gablet(b,FRONT,t=0.75,w=1.7,h0=5.4,h=8.8)
finish(b,EAVE,TOTAL,['English Arts/Crafts 1913-14, 1.5st rectangular 45x48ft common-bond red brick, steep intersecting gables partial returns shingles, south upper shingle room hip, 3 brick chimneys exterior east stepped north, multi-pane casements paired/bays, north State St projecting gable arched porch entry low rail, 2 north dormers, east screened brick porch. Photos north arched porch/dormers/steep brick gable', 'Queue footprint Nonem2 height None floors None score 76.4 front edge 3 extents 14.1x13.7m'],['Footprint 139m2 smaller than stated 45x48ft plan (201m2); modelled on footprint, plan dims may include projections/porches', 'Unseen elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
