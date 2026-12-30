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
 {'gersId':'c04e73a3-78a5-4633-94ed-3c22454143ee','version':1,
  'outline':[[-122.6551102,45.458881],[-122.6551096,45.4589378],[-122.6551847,45.4589373],[-122.6551838,45.4589501],[-122.6554884,45.4589502],[-122.6554881,45.458868],[-122.655356,45.4588685],[-122.6553555,45.4588577],[-122.655279,45.4588572],[-122.6552795,45.458869],[-122.6551807,45.4588689],[-122.6551811,45.4588806],[-122.6551102,45.458881]]},
]
footprints.use(FOOTPRINTS, name='Portland Railway, Light and Power Sellwood Division Carbarn Office and Clubhouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='02000670'; AZ=35
# Portland Railway, Light and Power Sellwood Division Carbarn Office and Clubhouse, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2st red brick rectilinear 30x76ft concrete/stucco basement, 4 sections recessed panels cast lintels belt course metal cornice, 11 openings/level N; photo rail elevation
b=B(REF,wall=(0.62, 0.34, 0.28),roof=(0.42, 0.4, 0.38),trim=(0.9, 0.85, 0.74),accent=(0.5, 0.36, 0.28))
EAVE=7.6; TOTAL=8.4; FRONT=3  # front edge compass 0deg L=23.8m vs nomination/photo front 0deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
# flat cap slab tested iteration2, removed: axis-aligned slab overhung rotated footprint; flat fan+parapet is correct geometry
panels(b,0,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=6.3m floor0
panels(b,0,2,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 0 L=6.3m floor1
panels(b,1,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=5.9m floor0
panels(b,1,2,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 1 L=5.9m floor1
panels(b,3,6,0.90,2.55,w=1.05,arch=False,door_at=3)  # edge 3 L=23.8m floor0
panels(b,3,6,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 3 L=23.8m floor1
panels(b,4,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=9.1m floor0
panels(b,4,2,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 4 L=9.1m floor1
panels(b,5,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=10.3m floor0
panels(b,5,3,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 5 L=10.3m floor1
panels(b,7,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=6.0m floor0
panels(b,7,2,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 7 L=6.0m floor1
panels(b,9,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 9 L=7.7m floor0
panels(b,9,2,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 9 L=7.7m floor1
panels(b,11,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 11 L=5.5m floor0
panels(b,11,1,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 11 L=5.5m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
band(b,EAVE+0.3,EAVE+1.05,'wall',0.10)
band(b,EAVE+1.05,EAVE+1.25,'trim',0.16)
# Independent review (separate agent, tranche7): parapet deck cap + belt courses/recessed-panel bands + small SW chimney
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
band2(b,3.8,4.15,'trim',0.18)
band2(b,EAVE-0.45,EAVE,'trim',0.22)
chimney_at(b,b.cx-6,b.cy-2,TOTAL+1.0,s=0.7)
finish(b,EAVE,TOTAL,['2st red brick rectilinear 30x76ft concrete/stucco basement, 4 sections recessed panels cast lintels belt course metal cornice, 11 openings/level N; photo rail elevation','Queue footprint 260m2 height 7.9 floors 2 score 116.4 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
