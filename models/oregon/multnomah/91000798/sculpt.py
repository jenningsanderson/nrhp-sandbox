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
 {'gersId':'7e668831-b2d8-447d-8d76-f363c1e1da57','version':1,
  'outline':[[-122.6091022,45.5168779],[-122.6091979,45.5168812],[-122.6091951,45.5169028],[-122.6092368,45.5169025],[-122.6092587,45.516896],[-122.6092733,45.5168828],[-122.6092741,45.5168785],[-122.6092788,45.5168785],[-122.6092789,45.5168654],[-122.6093353,45.5168496],[-122.6093356,45.5168085],[-122.6092799,45.5168082],[-122.6092796,45.5167573],[-122.6091806,45.5167573],[-122.6091468,45.5167602],[-122.609008,45.5167597],[-122.6090072,45.5168776],[-122.6091022,45.5168779]]},
]
footprints.use(FOOTPRINTS, name='Smith, Blaine, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='91000798'; AZ=320
# Smith, Blaine, House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Jacobethan/Arts-Crafts 1909, 2st+basement+attic 40x63ft rectangular wings, red brick Flemish 1st/stucco half-timber 2nd, steep gable intersecting front/rear gables shed dormers, south front 4 bays off-center gable oriel 5 casements over gabled porch, porte cochere west, sun porch east, brick chimney front. Photos south/west + east gable
b=B(REF,wall=(0.6, 0.42, 0.34),roof=(0.4, 0.36, 0.32),trim=(0.88, 0.82, 0.7),accent=(0.25, 0.3, 0.28))
EAVE=6.3; TOTAL=10.9; FRONT=14  # front edge outward normal [-0.01, -1.0], L=10.8m
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False)  # indep review: footprint-following gable
panels(b,0,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 0 L=7.5m floor0
panels(b,0,2,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 0 L=7.5m floor1
panels(b,2,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=3.3m floor0
panels(b,2,1,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 2 L=3.3m floor1
panels(b,8,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 8 L=4.7m floor0
panels(b,8,1,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 8 L=4.7m floor1
panels(b,9,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 9 L=4.5m floor0
panels(b,9,1,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 9 L=4.5m floor1
panels(b,10,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 10 L=4.3m floor0
panels(b,10,1,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 10 L=4.3m floor1
panels(b,11,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 11 L=5.6m floor0
panels(b,11,1,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 11 L=5.6m floor1
panels(b,12,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 12 L=7.7m floor0
panels(b,12,2,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 12 L=7.7m floor1
panels(b,13,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 13 L=2.7m floor0
panels(b,13,1,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 13 L=2.7m floor1
panels(b,14,3,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 14 L=10.8m floor0
panels(b,14,3,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 14 L=10.8m floor1
panels(b,15,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 15 L=13.0m floor0
panels(b,15,3,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 15 L=13.0m floor1
panels(b,16,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 16 L=7.4m floor0
panels(b,16,2,4.00,5.50,w=1.00,arch=False,door_at=None)  # edge 16 L=7.4m floor1
band(b,3.2,3.5,'trim',0.12)  # brick/stucco half-timber break
b.porch(FRONT,width_frac=0.26,h=3.4,depth=1.9)  # gabled front porch
dormer(b,b.cx-2.0,b.cy-4.4,6.8,w=2.6,d=1.7,h=2.0,yaw=3.14)  # front intersecting gable/oriel approx
b.chimney(2,-3,11.6)  # front brick chimney
# Independent review fix (tranche17): bounding-box gable slab hid the intersecting front gable, oriel and gabled porch; rebuilt footprint-following gable, added front gablet/oriel/porch columns.
gablet(b,FRONT,t=0.42,w=3.6,h0=4.6,h=10.4); bay(b,FRONT,t=0.42,w=3.0,depth=0.8,h0=3.6,h1=6.1); porch_cols(b,FRONT,width_frac=0.34,h=3.4,depth=1.9,ncols=3,t_off=-0.08)
finish(b,EAVE,TOTAL,['Jacobethan/Arts-Crafts 1909, 2st+basement+attic 40x63ft rectangular wings, red brick Flemish 1st/stucco half-timber 2nd, steep gable intersecting front/rear gables shed dormers, south front 4 bays off-center gable oriel 5 casements over gabled porch, porte cochere west, sun porch east, brick chimney front. Photos south/west + east gable', 'Queue footprint 320m2 height 11.3 floors 2 score 77.1 front edge 14 extents 25.6x16.1m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
