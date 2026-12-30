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
 {'gersId':'651c6ad9-78d2-441a-982d-0adb0aa1d259','version':2,
  'outline':[[-123.0968077,44.0421732],[-123.0968239,44.0421733],[-123.0968245,44.0421115],[-123.0968353,44.0421116],[-123.0968359,44.0420548],[-123.0967109,44.0420542],[-123.0967105,44.042101],[-123.096648,44.0421007],[-123.0966472,44.0421803],[-123.0968076,44.0421811],[-123.0968077,44.0421732]]},
]
footprints.use(FOOTPRINTS, name='Peters, A. V., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='90001597'; AZ=320
# Peters, A. V., House, Eugene — bespoke manual sculpt, tranche17
# Evidence read/viewed: Rural Gothic 1869-72 moved 1912, 1.5st vertical board-batten, asymmetrical corner fronts, cross gables curved rake brackets N/W, shed kitchen north, SW bay 3 sash, front veranda quarter-hip trellis supports, tall 2/2 bracketed hoods, shed dormer front +2 south, carriage house separate NE. Photos porch trellis, steep gables
b=B(REF,wall=(0.72, 0.64, 0.54),roof=(0.38, 0.35, 0.32),trim=(0.9, 0.86, 0.78),accent=(0.25, 0.3, 0.28))
EAVE=4.6; TOTAL=8.4; FRONT=4  # front edge outward normal [-0.01, -1.0], L=10.0m
b.walls(EAVE,mat='wall')
gable_prism(b,2.20,-1.22,13.80,12.86,EAVE,TOTAL,axis='x',over=0.4,yaw=3.135)  # ridge yaw 180deg, footprint extents 13.8x12.9m
panels(b,1,2,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 1 L=6.8m floor0
panels(b,3,2,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 3 L=6.3m floor0
panels(b,4,3,0.85,2.75,w=1.00,arch=False,door_at=1)  # edge 4 L=10.0m floor0
panels(b,5,2,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 5 L=5.2m floor0
panels(b,6,2,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 6 L=5.0m floor0
panels(b,7,3,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 7 L=8.8m floor0
panels(b,8,4,0.85,2.75,w=1.00,arch=False,door_at=None)  # edge 8 L=12.8m floor0
b.porch(FRONT,width_frac=0.62,h=3.2,depth=2.0)  # quarter-hip veranda approx
dormer(b,b.cx,b.cy-3.2,5.4,w=1.8,d=1.4,h=1.5,yaw=3.14)  # shed dormer front
b.chimney(2,2,9.2)
# Independent review fix (tranche17): quarter-hip veranda on trellis supports and SW bay were a slab; added columned veranda, bay and cross-gablet.
porch_cols(b,FRONT,width_frac=0.62,h=3.2,depth=2.0,ncols=4); bay(b,FRONT,t=0.15,w=2.6,depth=0.9,h0=0.3,h1=4.4); gablet(b,FRONT,t=0.62,w=2.2,h0=4.2,h=8.2)
finish(b,EAVE,TOTAL,['Rural Gothic 1869-72 moved 1912, 1.5st vertical board-batten, asymmetrical corner fronts, cross gables curved rake brackets N/W, shed kitchen north, SW bay 3 sash, front veranda quarter-hip trellis supports, tall 2/2 bracketed hoods, shed dormer front +2 south, carriage house separate NE. Photos porch trellis, steep gables', 'Queue footprint 177m2 height 4.27933931350708 floors None score 76.8 front edge 4 extents 13.8x12.9m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
