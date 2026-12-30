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
 {'gersId':'b6c14548-4f8a-492c-9b61-992097ee5f5c','version':2,
  'outline':[[-121.1873493,45.6011061],[-121.1872837,45.6011796],[-121.1873318,45.6012005],[-121.1873217,45.6012118],[-121.1874246,45.6012568],[-121.1875018,45.6012906],[-121.1875662,45.6012184],[-121.1874904,45.6011853],[-121.1875017,45.6011727],[-121.1873493,45.6011061]]},
]
footprints.use(FOOTPRINTS, name='French, Edward, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='92001319'; AZ=95
# French, Edward, House, The Dalles — bespoke manual sculpt, tranche17
# Evidence read/viewed: Italianate/Stick-Eastlake 1865/1900 Crandall, 2st wood weatherboard, east triple bay full porch wraps south 5 posts, south 2st bay, north 2st bay under gable, arched accents vertical, west upper porch enclosed, deck 1991. Photos historic east porch arcade, 1991 bays/chimneys
b=B(REF,wall=(0.78, 0.7, 0.6),roof=(0.4, 0.37, 0.34),trim=(0.92, 0.89, 0.83),accent=(0.25, 0.3, 0.28))
EAVE=6.4; TOTAL=9.0; FRONT=0  # front edge outward normal [0.85, -0.53], L=9.6m
b.walls(EAVE,mat='wall')
hip_prism(b,-1.05,0.61,18.86,9.96,EAVE,TOTAL,over=0.4,yaw=-0.555,ridge_frac=0.45)
panels(b,0,3,0.85,2.35,w=1.00,arch=True,door_at=1)  # edge 0 L=9.6m floor0
panels(b,0,3,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 0 L=9.6m floor1
panels(b,1,1,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 1 L=4.4m floor0
panels(b,1,1,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 1 L=4.4m floor1
panels(b,3,3,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 3 L=9.4m floor0
panels(b,3,3,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 3 L=9.4m floor1
panels(b,4,2,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 4 L=7.1m floor0
panels(b,4,2,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 4 L=7.1m floor1
panels(b,5,3,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 5 L=9.4m floor0
panels(b,5,3,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 5 L=9.4m floor1
panels(b,6,2,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 6 L=6.9m floor0
panels(b,6,2,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 6 L=6.9m floor1
panels(b,8,4,0.85,2.35,w=1.00,arch=True,door_at=None)  # edge 8 L=14.0m floor0
panels(b,8,4,4.05,5.55,w=1.00,arch=True,door_at=None)  # edge 8 L=14.0m floor1
b.porch(FRONT,width_frac=0.95,h=3.4,depth=2.1)  # full-width east porch
band(b,3.4,3.65,'trim',0.11)  # story band
b.chimney(-3,3,9.8); b.chimney(2,-4,9.8)
# Independent review fix (tranche17): full-width five-post east porch wrapping south and two-story bays were a slab; added columned porch runs and bay.
porch_cols(b,FRONT,width_frac=0.95,h=3.4,depth=2.1,ncols=5); porch_cols(b,(FRONT+1)%len(b.edges()),width_frac=0.7,h=3.4,depth=1.9,ncols=3); bay(b,FRONT,t=0.85,w=2.6,depth=0.9,h0=0.3,h1=6.2)
finish(b,EAVE,TOTAL,['Italianate/Stick-Eastlake 1865/1900 Crandall, 2st wood weatherboard, east triple bay full porch wraps south 5 posts, south 2st bay, north 2st bay under gable, arched accents vertical, west upper porch enclosed, deck 1991. Photos historic east porch arcade, 1991 bays/chimneys', 'Queue footprint 215m2 height 5.780274868011475 floors None score 76.8 front edge 0 extents 18.9x10.0m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
