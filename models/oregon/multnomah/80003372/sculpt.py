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
 {'gersId':'9517cdd1-4fe4-4173-93ee-899985da2a62','version':1,
  'outline':[[-122.6838107,45.5178113],[-122.683805,45.5177933],[-122.6837671,45.5177832],[-122.683746,45.5177927],[-122.6836725,45.5177731],[-122.6836794,45.5177602],[-122.6836679,45.5177572],[-122.683523,45.5177186],[-122.6833819,45.5179789],[-122.6837428,45.518075],[-122.6838807,45.5178205],[-122.6838688,45.5178173],[-122.6838643,45.5178256],[-122.6838107,45.5178113]]},
]
footprints.use(FOOTPRINTS, name='Odd Fellows Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='80003372'; AZ=125
# Odd Fellows Building, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 6st Tudor Gothic yellow brick/ivory terra cotta, 9-10 bays strip pilasters, triangular-arch 3rd windows, double lancet top, terra-cotta cornice/parapet pyramid canopies, oriel+pointed gable E; photo N/E
b=B(REF,wall=(0.78, 0.66, 0.48),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.88, 0.76),accent=(0.55, 0.45, 0.32))
EAVE=24.5; TOTAL=26.2; FRONT=7  # front edge compass 111deg L=30.8m vs nomination/photo front 90deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
panels(b,1,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 1 L=3.2m floor0
panels(b,1,1,4.98,6.63,w=1.15,arch=True,door_at=None)  # edge 1 L=3.2m floor1
panels(b,1,1,9.07,10.72,w=1.15,arch=True,door_at=None)  # edge 1 L=3.2m floor2
panels(b,1,1,13.15,14.80,w=1.15,arch=True,door_at=None)  # edge 1 L=3.2m floor3
panels(b,1,1,17.23,18.88,w=1.15,arch=True,door_at=None)  # edge 1 L=3.2m floor4
panels(b,1,1,21.32,22.97,w=1.15,arch=True,door_at=None)  # edge 1 L=3.2m floor5
panels(b,3,2,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 3 L=6.1m floor0
panels(b,3,2,4.98,6.63,w=1.15,arch=True,door_at=None)  # edge 3 L=6.1m floor1
panels(b,3,2,9.07,10.72,w=1.15,arch=True,door_at=None)  # edge 3 L=6.1m floor2
panels(b,3,2,13.15,14.80,w=1.15,arch=True,door_at=None)  # edge 3 L=6.1m floor3
panels(b,3,2,17.23,18.88,w=1.15,arch=True,door_at=None)  # edge 3 L=6.1m floor4
panels(b,3,2,21.32,22.97,w=1.15,arch=True,door_at=None)  # edge 3 L=6.1m floor5
panels(b,6,3,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 6 L=12.1m floor0
panels(b,6,3,4.98,6.63,w=1.15,arch=True,door_at=None)  # edge 6 L=12.1m floor1
panels(b,6,3,9.07,10.72,w=1.15,arch=True,door_at=None)  # edge 6 L=12.1m floor2
panels(b,6,3,13.15,14.80,w=1.15,arch=True,door_at=None)  # edge 6 L=12.1m floor3
panels(b,6,3,17.23,18.88,w=1.15,arch=True,door_at=None)  # edge 6 L=12.1m floor4
panels(b,6,3,21.32,22.97,w=1.15,arch=True,door_at=None)  # edge 6 L=12.1m floor5
panels(b,7,8,0.90,2.55,w=1.15,arch=False,door_at=4)  # edge 7 L=30.8m floor0
panels(b,7,8,4.98,6.63,w=1.15,arch=True,door_at=None)  # edge 7 L=30.8m floor1
panels(b,7,8,9.07,10.72,w=1.15,arch=True,door_at=None)  # edge 7 L=30.8m floor2
panels(b,7,8,13.15,14.80,w=1.15,arch=True,door_at=None)  # edge 7 L=30.8m floor3
panels(b,7,8,17.23,18.88,w=1.15,arch=True,door_at=None)  # edge 7 L=30.8m floor4
panels(b,7,8,21.32,22.97,w=1.15,arch=True,door_at=None)  # edge 7 L=30.8m floor5
panels(b,8,8,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 8 L=30.1m floor0
panels(b,8,8,4.98,6.63,w=1.15,arch=True,door_at=None)  # edge 8 L=30.1m floor1
panels(b,8,8,9.07,10.72,w=1.15,arch=True,door_at=None)  # edge 8 L=30.1m floor2
panels(b,8,8,13.15,14.80,w=1.15,arch=True,door_at=None)  # edge 8 L=30.1m floor3
panels(b,8,8,17.23,18.88,w=1.15,arch=True,door_at=None)  # edge 8 L=30.1m floor4
panels(b,8,8,21.32,22.97,w=1.15,arch=True,door_at=None)  # edge 8 L=30.1m floor5
panels(b,9,8,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 9 L=30.1m floor0
panels(b,9,8,4.98,6.63,w=1.15,arch=True,door_at=None)  # edge 9 L=30.1m floor1
panels(b,9,8,9.07,10.72,w=1.15,arch=True,door_at=None)  # edge 9 L=30.1m floor2
panels(b,9,8,13.15,14.80,w=1.15,arch=True,door_at=None)  # edge 9 L=30.1m floor3
panels(b,9,8,17.23,18.88,w=1.15,arch=True,door_at=None)  # edge 9 L=30.1m floor4
panels(b,9,8,21.32,22.97,w=1.15,arch=True,door_at=None)  # edge 9 L=30.1m floor5
panels(b,12,1,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 12 L=4.5m floor0
panels(b,12,1,4.98,6.63,w=1.15,arch=True,door_at=None)  # edge 12 L=4.5m floor1
panels(b,12,1,9.07,10.72,w=1.15,arch=True,door_at=None)  # edge 12 L=4.5m floor2
panels(b,12,1,13.15,14.80,w=1.15,arch=True,door_at=None)  # edge 12 L=4.5m floor3
panels(b,12,1,17.23,18.88,w=1.15,arch=True,door_at=None)  # edge 12 L=4.5m floor4
panels(b,12,1,21.32,22.97,w=1.15,arch=True,door_at=None)  # edge 12 L=4.5m floor5
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
band(b,EAVE+0.3,EAVE+1.05,'wall',0.10)
band(b,EAVE+1.05,EAVE+1.25,'trim',0.16)
# Independent review (separate agent, tranche7): parapet deck cap + terra-cotta cornice/canopy band + pointed oriel gable
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
band2(b,EAVE-0.9,EAVE-0.2,'trim',0.3)
gablet(b,FRONT,0.85,2.6,EAVE-4.5,EAVE+0.6)
finish(b,EAVE,TOTAL,['6st Tudor Gothic yellow brick/ivory terra cotta, 9-10 bays strip pilasters, triangular-arch 3rd windows, double lancet top, terra-cotta cornice/parapet pyramid canopies, oriel+pointed gable E; photo N/E','Queue footprint 914m2 height 25.5 floors 6 score 140.0 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
