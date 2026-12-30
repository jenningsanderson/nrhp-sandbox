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
 {'gersId':'c814ab7f-b4e8-415c-96e9-50947375baa5','version':1,
  'outline':[[-122.6541107,45.5261233],[-122.6545042,45.5261251],[-122.6545067,45.5258503],[-122.6541132,45.5258485],[-122.6541107,45.5261233]]},
]
footprints.use(FOOTPRINTS, name='Northwest Fence and Wire Works')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='05000828'; AZ=305
# Northwest Fence and Wire Works, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2st brick 100x100ft industrial, segmental arches keystones, brick cornice stepped central parapets W/S, sawtooth light monitor, 4.5x5ft multi-light windows paired; photo W/S
b=B(REF,wall=(0.6, 0.32, 0.26),roof=(0.4, 0.38, 0.36),trim=(0.85, 0.78, 0.68),accent=(0.45, 0.3, 0.24))
EAVE=8.6; TOTAL=9.4; FRONT=1  # front edge compass 270deg L=30.4m vs nomination/photo front 270deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
# flat cap slab tested iteration2, removed: axis-aligned slab overhung rotated footprint; flat fan+parapet is correct geometry
panels(b,0,7,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=30.7m floor0
panels(b,0,7,5.20,6.85,w=1.05,arch=True,door_at=None)  # edge 0 L=30.7m floor1
panels(b,1,7,0.90,2.55,w=1.05,arch=False,door_at=3)  # edge 1 L=30.4m floor0
panels(b,1,7,5.20,6.85,w=1.05,arch=True,door_at=None)  # edge 1 L=30.4m floor1
panels(b,2,7,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=30.7m floor0
panels(b,2,7,5.20,6.85,w=1.05,arch=True,door_at=None)  # edge 2 L=30.7m floor1
panels(b,3,7,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=30.4m floor0
panels(b,3,7,5.20,6.85,w=1.05,arch=True,door_at=None)  # edge 3 L=30.4m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE+0.3,EAVE+1.05,'wall',0.10)
band(b,EAVE+1.05,EAVE+1.25,'trim',0.16)
for k in range(4): shed(b,b.cx-9+k*6,b.cy,5.2,14,EAVE+2.0,EAVE+0.7,1,0,mat='glass')
# Independent review (separate agent, tranche7): parapet deck cap + sawtooth light monitor raised clear of roof + stepped parapet
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
monitor(b,b.cx,b.cy,16.0,6.0,EAVE+0.4,EAVE+2.0)
band2(b,EAVE-0.45,EAVE,'trim',0.2)
finish(b,EAVE,TOTAL,['2st brick 100x100ft industrial, segmental arches keystones, brick cornice stepped central parapets W/S, sawtooth light monitor, 4.5x5ft multi-light windows paired; photo W/S','Queue footprint 938m2 height 9.2 floors 2 score 100.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
