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
 {'gersId':'165084d0-bb49-4162-89fa-7ae534315d45','version':6,
  'outline':[[-122.5965151,45.4900506],[-122.5965164,45.4902134],[-122.5968563,45.4902131],[-122.5968583,45.4900703],[-122.5968586,45.4900508],[-122.5967421,45.4900438],[-122.5965151,45.4900506]]},
]
footprints.use(FOOTPRINTS, name='Palestine Lodge')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='05001149'; AZ=305
# Palestine Lodge, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2st red brick Beaux-Arts/Egyptian Revival 60x90ft flat parapet, W monumental 3st cast-stone arch lattice windows, free-standing Egyptian columns, cast cornice; photo side/front
b=B(REF,wall=(0.6, 0.3, 0.24),roof=(0.42, 0.4, 0.38),trim=(0.9, 0.86, 0.76),accent=(0.5, 0.38, 0.28))
EAVE=11.5; TOTAL=12.4; FRONT=1  # front edge compass 360deg L=26.5m vs nomination/photo front 270deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
# flat cap slab tested iteration2, removed: axis-aligned slab overhung rotated footprint; flat fan+parapet is correct geometry
panels(b,0,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=18.0m floor0
panels(b,0,4,6.65,8.30,w=1.05,arch=True,door_at=None)  # edge 0 L=18.0m floor1
panels(b,1,7,0.90,2.55,w=1.05,arch=False,door_at=3)  # edge 1 L=26.5m floor0
panels(b,1,7,6.65,8.30,w=1.05,arch=True,door_at=None)  # edge 1 L=26.5m floor1
panels(b,2,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=15.8m floor0
panels(b,2,4,6.65,8.30,w=1.05,arch=True,door_at=None)  # edge 2 L=15.8m floor1
panels(b,4,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=9.1m floor0
panels(b,4,2,6.65,8.30,w=1.05,arch=True,door_at=None)  # edge 4 L=9.1m floor1
panels(b,5,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=17.7m floor0
panels(b,5,4,6.65,8.30,w=1.05,arch=True,door_at=None)  # edge 5 L=17.7m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
for s in (-0.22,0.22):
 x=mid[0]+(c[0]-a[0])*s+n[0]*2.2; y=mid[1]+(c[1]-a[1])*s+n[1]*2.2; b.box('trim',x,y,0,6.2,0.7,0.7)
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
# Independent review (separate agent, tranche7): parapet deck cap + monumental 3st cast-stone arch + freestanding Egyptian columns
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
arch_front(b,FRONT,0.5,4.6,0.2,10.6)
porch_cols(b,FRONT,0.42,6.2,1.6,2,rail=False)
finish(b,EAVE,TOTAL,['2st red brick Beaux-Arts/Egyptian Revival 60x90ft flat parapet, W monumental 3st cast-stone arch lattice windows, free-standing Egyptian columns, cast cornice; photo side/front','Queue footprint 493m2 height 8.865083694458008 floors None score 116.3 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
