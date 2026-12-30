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
 {'gersId':'1dacffa1-4217-4453-83dc-9926db3b02fb','version':1,
  'outline':[[-123.1809226,45.8571915],[-123.1809264,45.8572211],[-123.1808424,45.8572264],[-123.1808588,45.8573525],[-123.1811292,45.8573352],[-123.1811178,45.8572478],[-123.1811953,45.8572428],[-123.1811883,45.857189],[-123.1811108,45.8571939],[-123.1811128,45.8572092],[-123.1811016,45.8572099],[-123.1810978,45.8571808],[-123.1810589,45.8571833],[-123.1810627,45.8572124],[-123.1810438,45.8572136],[-123.1810399,45.8571841],[-123.1810307,45.8571136],[-123.1809364,45.8571197],[-123.1809456,45.8571901],[-123.1809226,45.8571915]]},
]
footprints.use(FOOTPRINTS, name='Oregon--American Lumber Company Mill Office')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='02001485'; AZ=170
# Oregon--American Lumber Company Mill Office, Vernonia — bespoke manual sculpt, tranche17
# Evidence read/viewed: Craftsman Bungalow mill office 1924, 1.5st wood frame L plan 81x77ft, cedar shingle walls dark brown cream trim, cross-gabled asphalt roof wide eaves bargeboards knee braces, board-batten gable ends, deep north front porch 5 square posts pay-window, brick chimneys, additions west/south. Photos north porch/gables, south shingles
b=B(REF,wall=(0.42, 0.32, 0.24),roof=(0.45, 0.38, 0.3),trim=(0.92, 0.88, 0.78),accent=(0.25, 0.3, 0.28))
EAVE=4.2; TOTAL=7.4; FRONT=3  # front edge outward normal [-0.09, 1.0], L=21.1m
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False)  # indep review: footprint-following gable
panels(b,0,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 0 L=3.3m floor0
panels(b,1,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 1 L=6.5m floor0
panels(b,2,4,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 2 L=14.0m floor0
panels(b,3,6,0.85,2.55,w=1.00,arch=False,door_at=3)  # edge 3 L=21.1m floor0
panels(b,4,3,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 4 L=9.7m floor0
panels(b,5,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 5 L=6.0m floor0
panels(b,6,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 6 L=6.0m floor0
panels(b,7,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 7 L=6.0m floor0
panels(b,10,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 10 L=3.2m floor0
panels(b,11,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 11 L=3.0m floor0
panels(b,12,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 12 L=3.2m floor0
panels(b,14,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 14 L=3.3m floor0
panels(b,15,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 15 L=7.8m floor0
panels(b,16,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 16 L=7.3m floor0
panels(b,17,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 17 L=7.8m floor0
b.porch(FRONT,width_frac=0.72,h=3.2,depth=2.4)  # deep Craftsman front porch
dormer(b,b.cx-4.0,b.cy+3.6,5.0,w=2.4,d=1.7,h=1.9,yaw=0)  # cross gable approx
b.chimney(3,0,8.2); b.chimney(-6,-3,8.2)  # brick chimneys
# Independent review fix (tranche17): cross-gabled L-plan roof was a bounding-box slab and deep north porch a post-less slab; rebuilt footprint-following gable and five-post porch.
porch_cols(b,FRONT,width_frac=0.72,h=3.2,depth=2.4,ncols=5); gablet(b,FRONT,t=0.3,w=3.2,h0=3.6,h=7.2)
finish(b,EAVE,TOTAL,['Craftsman Bungalow mill office 1924, 1.5st wood frame L plan 81x77ft, cedar shingle walls dark brown cream trim, cross-gabled asphalt roof wide eaves bargeboards knee braces, board-batten gable ends, deep north front porch 5 square posts pay-window, brick chimneys, additions west/south. Photos north porch/gables, south shingles', 'Queue footprint 430m2 height 3.0 floors None score 77.0 front edge 3 extents 21.7x20.1m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
