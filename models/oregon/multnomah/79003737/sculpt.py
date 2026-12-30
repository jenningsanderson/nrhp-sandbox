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
 {'gersId':'ccaa5cb0-b74e-49c5-b612-15c3da0ac984','version':4,
  'outline':[[-122.6796408,45.501326],[-122.6796454,45.5009399],[-122.6792739,45.5009377],[-122.6792675,45.5014735],[-122.6794133,45.5014743],[-122.6794151,45.5013246],[-122.6796408,45.501326]]},
]
footprints.use(FOOTPRINTS, name='Neighborhood House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='79003737'; AZ=305
# Neighborhood House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: Georgian Revival brick 2st+raised basement, symmetrical W facade central terra-cotta pedimented portico, cream terra-cotta cornice, Palladian S window, 7-bay E; photo W/S corner (additions in footprint)
b=B(REF,wall=(0.6, 0.3, 0.24),roof=(0.35, 0.33, 0.32),trim=(0.92, 0.87, 0.74),accent=(0.5, 0.35, 0.25))
EAVE=10.5; TOTAL=11.2; FRONT=0  # front edge compass 90deg L=59.2m vs nomination/photo front 270deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
# flat cap slab tested iteration2, removed: axis-aligned slab overhung rotated footprint; flat fan+parapet is correct geometry
panels(b,0,13,0.90,2.55,w=1.05,arch=False,door_at=6)  # edge 0 L=42.7m floor0
panels(b,0,13,4.40,6.05,w=1.05,arch=True,door_at=None)  # edge 0 L=42.7m floor1
panels(b,0,13,7.90,9.55,w=1.05,arch=True,door_at=None)  # edge 0 L=42.7m floor2
panels(b,1,9,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=29.0m floor0
panels(b,1,9,4.40,6.05,w=1.05,arch=True,door_at=None)  # edge 1 L=29.0m floor1
panels(b,1,9,7.90,9.55,w=1.05,arch=True,door_at=None)  # edge 1 L=29.0m floor2
panels(b,2,17,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=59.2m floor0
panels(b,2,17,4.40,6.05,w=1.05,arch=True,door_at=None)  # edge 2 L=59.2m floor1
panels(b,2,17,7.90,9.55,w=1.05,arch=True,door_at=None)  # edge 2 L=59.2m floor2
panels(b,3,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=11.4m floor0
panels(b,3,3,4.40,6.05,w=1.05,arch=True,door_at=None)  # edge 3 L=11.4m floor1
panels(b,3,3,7.90,9.55,w=1.05,arch=True,door_at=None)  # edge 3 L=11.4m floor2
panels(b,4,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=16.5m floor0
panels(b,4,5,4.40,6.05,w=1.05,arch=True,door_at=None)  # edge 4 L=16.5m floor1
panels(b,4,5,7.90,9.55,w=1.05,arch=True,door_at=None)  # edge 4 L=16.5m floor2
panels(b,5,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=17.6m floor0
panels(b,5,5,4.40,6.05,w=1.05,arch=True,door_at=None)  # edge 5 L=17.6m floor1
panels(b,5,5,7.90,9.55,w=1.05,arch=True,door_at=None)  # edge 5 L=17.6m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.34,h=6.8,depth=2.6)
for s in (-0.13,0.13):
 x=mid[0]+(c[0]-a[0])*s+n[0]*1.9; y=mid[1]+(c[1]-a[1])*s+n[1]*1.9; b.box('trim',x,y,0,6.8,0.42,0.42)
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
# Independent review (separate agent, tranche7): DEMOTE held: footprint 1434m2/29x59m merges 1st L additions (S7) extruded full 2st+basement; portico/Palladian added but form wrong as sited
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
porch_cols(b,FRONT,0.3,4.2,2.2,2)
arch_front(b,FRONT,0.5,3.2,3.0,8.6)
finish(b,EAVE,TOTAL,['Georgian Revival brick 2st+raised basement, symmetrical W facade central terra-cotta pedimented portico, cream terra-cotta cornice, Palladian S window, 7-bay E; photo W/S corner (additions in footprint)','Queue footprint 1434m2 height 7.487330436706543 floors 3 score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=True,held_reason='HELD footprint 1434m2/29x59m merges 1st L-shaped additions (S7) extruded full 2st+raised-basement height; form wrong as sited',mismatch='HELD footprint 1434m2/29x59m merges 1st L-shaped additions (S7) extruded full 2st+raised-basement height; form wrong as sited',az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
