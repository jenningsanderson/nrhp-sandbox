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
 {'gersId':'3ccbffba-5ebe-409a-89df-0304052f3231','version':2,
  'outline':[[-122.6931939,45.5247355],[-122.6931848,45.5247298],[-122.6931816,45.5246494],[-122.6929412,45.524654],[-122.6929455,45.5247643],[-122.6930266,45.5247628],[-122.693026,45.5247493],[-122.693153,45.5247468],[-122.6931604,45.5247545],[-122.6931697,45.5247575],[-122.6931811,45.524758],[-122.6931932,45.5247528],[-122.6931972,45.5247439],[-122.6931939,45.5247355]]},
]
footprints.use(FOOTPRINTS, name='Prager--Lombard House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='91000149'; AZ=150
# Prager--Lombard House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Queen Anne 1890, 2.5st asymmetrical, 2st tower NW corner conical roof, imbricated shingles, carved trim, boxed bays south/north(west in photos), horizontal siding/shingles/stucco frieze, steeply pitched multiple gables gable dormer, 1/1 sash pairs/triplets curved in tower, north main entrance brick facing 1922, south porch, chimney west gable. Photos west tower+front gable, south/east bays
b=B(REF,wall=(0.55, 0.42, 0.34),roof=(0.32, 0.3, 0.3),trim=(0.82, 0.76, 0.66),accent=(0.25, 0.3, 0.28))
EAVE=7.2; TOTAL=10.6; FRONT=6  # front edge outward normal [-0.03, 1.0], L=9.9m
b.walls(EAVE,mat='wall')
gable_prism(b,4.32,-3.16,11.23,18.11,EAVE,TOTAL,axis='x',over=0.4,yaw=-1.543)  # ridge yaw -88deg, footprint extents 11.2x18.1m
panels(b,1,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 1 L=8.9m floor0
panels(b,1,3,4.45,5.95,w=1.00,arch=False,door_at=None)  # edge 1 L=8.9m floor1
panels(b,2,6,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=18.8m floor0
panels(b,2,6,4.45,5.95,w=1.00,arch=False,door_at=None)  # edge 2 L=18.8m floor1
panels(b,3,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 3 L=12.2m floor0
panels(b,3,4,4.45,5.95,w=1.00,arch=False,door_at=None)  # edge 3 L=12.2m floor1
panels(b,4,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 4 L=6.3m floor0
panels(b,4,2,4.45,5.95,w=1.00,arch=False,door_at=None)  # edge 4 L=6.3m floor1
panels(b,6,3,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 6 L=9.9m floor0
panels(b,6,3,4.45,5.95,w=1.00,arch=False,door_at=None)  # edge 6 L=9.9m floor1
band(b,3.6,3.95,'trim',0.14); band(b,6.9,7.25,'trim',0.14)  # imbricated shingle + stucco frieze bands
tx=min(p[0] for p in b.pts)+1.6; ty=max(p[1] for p in b.pts)-1.6; prism(b,tx,ty,1.9,0,8.6,mat='wall',n=12); cone(b,tx,ty,2.25,8.6,11.4)  # NW tower conical roof at footprint NW corner
dormer(b,b.cx+1.5,b.cy+3.6,7.6,w=1.8,d=1.5,h=1.7,yaw=0)  # gable dormer
b.chimney(-5,0,11.2)  # west gable chimney
# Independent review fix (tranche17): NW tower conical roof was swallowed by the main gable prism; raised tower and cone clear of the roof and added the boxed front bay.
tx=min(p[0] for p in b.pts)+1.6; ty=max(p[1] for p in b.pts)-1.6; prism(b,tx,ty,1.95,0,9.7,mat='wall',n=12); cone(b,tx,ty,2.35,9.7,12.6); bay(b,FRONT,t=0.72,w=2.8,depth=0.9,h0=0.3,h1=6.9)
finish(b,EAVE,TOTAL,['Queen Anne 1890, 2.5st asymmetrical, 2st tower NW corner conical roof, imbricated shingles, carved trim, boxed bays south/north(west in photos), horizontal siding/shingles/stucco frieze, steeply pitched multiple gables gable dormer, 1/1 sash pairs/triplets curved in tower, north main entrance brick facing 1922, south porch, chimney west gable. Photos west tower+front gable, south/east bays', 'Queue footprint 216m2 height 8.780821800231934 floors 2 score 77.3 front edge 6 extents 11.2x18.1m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
