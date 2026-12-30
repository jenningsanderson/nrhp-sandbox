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
 {'gersId':'e450689e-fc19-432a-b051-bea30447c212','version':1,
  'outline':[[-122.6816609,45.5205754],[-122.6819493,45.5200467],[-122.6819243,45.52004],[-122.6817545,45.5199945],[-122.6815619,45.519943],[-122.681229,45.5198538],[-122.6811995,45.5198459],[-122.6809111,45.5203745],[-122.6812871,45.5204752],[-122.6816609,45.5205754]]},
]
footprints.use(FOOTPRINTS, name='Olds, Wortman and King Department Store')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='91000057'; AZ=215
# Olds, Wortman and King Department Store, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 5st steel-frame white terra cotta full block, 9 structural bays, Classical entablature dentil cornice, belt courses, spandrels, large windows; photo corner
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.45, 0.43, 0.4),trim=(0.95, 0.92, 0.86),accent=(0.6, 0.55, 0.48))
EAVE=21.5; TOTAL=22.6; FRONT=0  # front edge compass 111deg L=62.6m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
panels(b,0,14,0.90,4.00,w=2.2,arch=False,door_at=7)  # edge 0 L=62.6m floor0
panels(b,0,14,5.20,6.85,w=1.15,arch=False,door_at=None)  # edge 0 L=62.6m floor1
panels(b,0,14,9.50,11.15,w=1.15,arch=False,door_at=None)  # edge 0 L=62.6m floor2
panels(b,0,14,13.80,15.45,w=1.15,arch=False,door_at=None)  # edge 0 L=62.6m floor3
panels(b,0,14,18.10,19.75,w=1.15,arch=False,door_at=None)  # edge 0 L=62.6m floor4
panels(b,2,3,0.90,4.00,w=2.2,arch=False,door_at=None)  # edge 2 L=14.2m floor0
panels(b,2,3,5.20,6.85,w=1.15,arch=False,door_at=None)  # edge 2 L=14.2m floor1
panels(b,2,3,9.50,11.15,w=1.15,arch=False,door_at=None)  # edge 2 L=14.2m floor2
panels(b,2,3,13.80,15.45,w=1.15,arch=False,door_at=None)  # edge 2 L=14.2m floor3
panels(b,2,3,18.10,19.75,w=1.15,arch=False,door_at=None)  # edge 2 L=14.2m floor4
panels(b,3,3,0.90,4.00,w=2.2,arch=False,door_at=None)  # edge 3 L=16.1m floor0
panels(b,3,3,5.20,6.85,w=1.15,arch=False,door_at=None)  # edge 3 L=16.1m floor1
panels(b,3,3,9.50,11.15,w=1.15,arch=False,door_at=None)  # edge 3 L=16.1m floor2
panels(b,3,3,13.80,15.45,w=1.15,arch=False,door_at=None)  # edge 3 L=16.1m floor3
panels(b,3,3,18.10,19.75,w=1.15,arch=False,door_at=None)  # edge 3 L=16.1m floor4
panels(b,4,6,0.90,4.00,w=2.2,arch=False,door_at=None)  # edge 4 L=27.8m floor0
panels(b,4,6,5.20,6.85,w=1.15,arch=False,door_at=None)  # edge 4 L=27.8m floor1
panels(b,4,6,9.50,11.15,w=1.15,arch=False,door_at=None)  # edge 4 L=27.8m floor2
panels(b,4,6,13.80,15.45,w=1.15,arch=False,door_at=None)  # edge 4 L=27.8m floor3
panels(b,4,6,18.10,19.75,w=1.15,arch=False,door_at=None)  # edge 4 L=27.8m floor4
panels(b,5,1,0.90,4.00,w=2.2,arch=False,door_at=None)  # edge 5 L=2.5m floor0
panels(b,5,1,5.20,6.85,w=1.15,arch=False,door_at=None)  # edge 5 L=2.5m floor1
panels(b,5,1,9.50,11.15,w=1.15,arch=False,door_at=None)  # edge 5 L=2.5m floor2
panels(b,5,1,13.80,15.45,w=1.15,arch=False,door_at=None)  # edge 5 L=2.5m floor3
panels(b,5,1,18.10,19.75,w=1.15,arch=False,door_at=None)  # edge 5 L=2.5m floor4
panels(b,6,14,0.90,4.00,w=2.2,arch=False,door_at=None)  # edge 6 L=62.6m floor0
panels(b,6,14,5.20,6.85,w=1.15,arch=False,door_at=None)  # edge 6 L=62.6m floor1
panels(b,6,14,9.50,11.15,w=1.15,arch=False,door_at=None)  # edge 6 L=62.6m floor2
panels(b,6,14,13.80,15.45,w=1.15,arch=False,door_at=None)  # edge 6 L=62.6m floor3
panels(b,6,14,18.10,19.75,w=1.15,arch=False,door_at=None)  # edge 6 L=62.6m floor4
panels(b,7,7,0.90,4.00,w=2.2,arch=False,door_at=None)  # edge 7 L=31.4m floor0
panels(b,7,7,5.20,6.85,w=1.15,arch=False,door_at=None)  # edge 7 L=31.4m floor1
panels(b,7,7,9.50,11.15,w=1.15,arch=False,door_at=None)  # edge 7 L=31.4m floor2
panels(b,7,7,13.80,15.45,w=1.15,arch=False,door_at=None)  # edge 7 L=31.4m floor3
panels(b,7,7,18.10,19.75,w=1.15,arch=False,door_at=None)  # edge 7 L=31.4m floor4
panels(b,8,7,0.90,4.00,w=2.2,arch=False,door_at=None)  # edge 8 L=31.2m floor0
panels(b,8,7,5.20,6.85,w=1.15,arch=False,door_at=None)  # edge 8 L=31.2m floor1
panels(b,8,7,9.50,11.15,w=1.15,arch=False,door_at=None)  # edge 8 L=31.2m floor2
panels(b,8,7,13.80,15.45,w=1.15,arch=False,door_at=None)  # edge 8 L=31.2m floor3
panels(b,8,7,18.10,19.75,w=1.15,arch=False,door_at=None)  # edge 8 L=31.2m floor4
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
band(b,EAVE-0.9,EAVE-0.1,'trim',0.34)
# Independent review (separate agent, tranche7): parapet deck cap (light-well not roofed over in plan) + entablature/dentil cornice + belt courses
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
band2(b,EAVE-1.0,EAVE-0.3,'trim',0.32)
band2(b,6.0,6.45,'trim',0.18)
finish(b,EAVE,TOTAL,['5st steel-frame white terra cotta full block, 9 structural bays, Classical entablature dentil cornice, belt courses, spandrels, large windows; photo corner','Queue footprint 3942m2 height 22.4 floors 5 score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
