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
 {'gersId':'f2e504a3-211f-45a6-94b2-7628a2190179','version':1,
  'outline':[[-122.6809339,45.5219039],[-122.6812183,45.5213825],[-122.681012,45.5213273],[-122.6807023,45.5212444],[-122.6804741,45.5211833],[-122.6801898,45.5217046],[-122.6809339,45.5219039]]},
]
footprints.use(FOOTPRINTS, name='Pittock Block')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='87001507'; AZ=215
# Pittock Block, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 8st U-plan buff brick terra cotta, 2st base 5st shaft 1st capital, Washington court 90x50ft 3rd-8th, symmetrical entrance storefronts, triglyph cornice; photo S. HELD footprint solid incl courtyard void
b=B(REF,wall=(0.82, 0.72, 0.54),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.86, 0.72),accent=(0.55, 0.45, 0.34))
EAVE=30.0; TOTAL=31.2; FRONT=2  # front edge compass 111deg L=61.7m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
panels(b,0,13,0.90,3.60,w=2.2,arch=False,door_at=None)  # edge 0 L=61.8m floor0
panels(b,0,13,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 0 L=61.8m floor1
panels(b,0,13,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 0 L=61.8m floor2
panels(b,0,13,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 0 L=61.8m floor3
panels(b,0,13,15.90,17.55,w=1.15,arch=False,door_at=None)  # edge 0 L=61.8m floor4
panels(b,0,13,19.65,21.30,w=1.15,arch=False,door_at=None)  # edge 0 L=61.8m floor5
panels(b,0,13,23.40,25.05,w=1.15,arch=False,door_at=None)  # edge 0 L=61.8m floor6
panels(b,0,13,27.15,28.80,w=1.15,arch=False,door_at=None)  # edge 0 L=61.8m floor7
panels(b,1,4,0.90,3.60,w=2.2,arch=False,door_at=None)  # edge 1 L=17.2m floor0
panels(b,1,4,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 1 L=17.2m floor1
panels(b,1,4,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 1 L=17.2m floor2
panels(b,1,4,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 1 L=17.2m floor3
panels(b,1,4,15.90,17.55,w=1.15,arch=False,door_at=None)  # edge 1 L=17.2m floor4
panels(b,1,4,19.65,21.30,w=1.15,arch=False,door_at=None)  # edge 1 L=17.2m floor5
panels(b,1,4,23.40,25.05,w=1.15,arch=False,door_at=None)  # edge 1 L=17.2m floor6
panels(b,1,4,27.15,28.80,w=1.15,arch=False,door_at=None)  # edge 1 L=17.2m floor7
panels(b,2,6,0.90,3.60,w=2.2,arch=False,door_at=3)  # edge 2 L=25.8m floor0
panels(b,2,6,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 2 L=25.8m floor1
panels(b,2,6,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 2 L=25.8m floor2
panels(b,2,6,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 2 L=25.8m floor3
panels(b,2,6,15.90,17.55,w=1.15,arch=False,door_at=None)  # edge 2 L=25.8m floor4
panels(b,2,6,19.65,21.30,w=1.15,arch=False,door_at=None)  # edge 2 L=25.8m floor5
panels(b,2,6,23.40,25.05,w=1.15,arch=False,door_at=None)  # edge 2 L=25.8m floor6
panels(b,2,6,27.15,28.80,w=1.15,arch=False,door_at=None)  # edge 2 L=25.8m floor7
panels(b,3,4,0.90,3.60,w=2.2,arch=False,door_at=None)  # edge 3 L=19.0m floor0
panels(b,3,4,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 3 L=19.0m floor1
panels(b,3,4,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 3 L=19.0m floor2
panels(b,3,4,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 3 L=19.0m floor3
panels(b,3,4,15.90,17.55,w=1.15,arch=False,door_at=None)  # edge 3 L=19.0m floor4
panels(b,3,4,19.65,21.30,w=1.15,arch=False,door_at=None)  # edge 3 L=19.0m floor5
panels(b,3,4,23.40,25.05,w=1.15,arch=False,door_at=None)  # edge 3 L=19.0m floor6
panels(b,3,4,27.15,28.80,w=1.15,arch=False,door_at=None)  # edge 3 L=19.0m floor7
panels(b,4,13,0.90,3.60,w=2.2,arch=False,door_at=None)  # edge 4 L=61.7m floor0
panels(b,4,13,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 4 L=61.7m floor1
panels(b,4,13,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 4 L=61.7m floor2
panels(b,4,13,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 4 L=61.7m floor3
panels(b,4,13,15.90,17.55,w=1.15,arch=False,door_at=None)  # edge 4 L=61.7m floor4
panels(b,4,13,19.65,21.30,w=1.15,arch=False,door_at=None)  # edge 4 L=61.7m floor5
panels(b,4,13,23.40,25.05,w=1.15,arch=False,door_at=None)  # edge 4 L=61.7m floor6
panels(b,4,13,27.15,28.80,w=1.15,arch=False,door_at=None)  # edge 4 L=61.7m floor7
panels(b,5,13,0.90,3.60,w=2.2,arch=False,door_at=None)  # edge 5 L=62.1m floor0
panels(b,5,13,4.65,6.30,w=1.15,arch=False,door_at=None)  # edge 5 L=62.1m floor1
panels(b,5,13,8.40,10.05,w=1.15,arch=False,door_at=None)  # edge 5 L=62.1m floor2
panels(b,5,13,12.15,13.80,w=1.15,arch=False,door_at=None)  # edge 5 L=62.1m floor3
panels(b,5,13,15.90,17.55,w=1.15,arch=False,door_at=None)  # edge 5 L=62.1m floor4
panels(b,5,13,19.65,21.30,w=1.15,arch=False,door_at=None)  # edge 5 L=62.1m floor5
panels(b,5,13,23.40,25.05,w=1.15,arch=False,door_at=None)  # edge 5 L=62.1m floor6
panels(b,5,13,27.15,28.80,w=1.15,arch=False,door_at=None)  # edge 5 L=62.1m floor7
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
band(b,EAVE-0.9,EAVE-0.1,'trim',0.34)
# Independent review (separate agent, tranche7): held confirmed: ear-clipped cap respects U-court void (no fan over courtyard) + base/shaft/capital bands
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
band2(b,7.6,8.1,'trim',0.22)
band2(b,EAVE-3.4,EAVE-2.9,'trim',0.22)
finish(b,EAVE,TOTAL,['8st U-plan buff brick terra cotta, 2st base 5st shaft 1st capital, Washington court 90x50ft 3rd-8th, symmetrical entrance storefronts, triglyph cornice; photo S. HELD footprint solid incl courtyard void','Queue footprint 3858m2 height 33.8 floors 2 score 140.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=True,held_reason='HELD footprint solid polygon includes U-plan courtyard void',mismatch='HELD footprint solid polygon includes U-plan courtyard void',az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
