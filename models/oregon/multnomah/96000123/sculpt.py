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
 {'gersId':'502dc10d-1b96-439a-bfd9-b7e365230609','version':1,
  'outline':[[-122.6863885,45.5210671],[-122.6867555,45.5211665],[-122.6868967,45.5209104],[-122.6869539,45.5208067],[-122.686874,45.5207851],[-122.6868561,45.5208176],[-122.6866724,45.5207679],[-122.6866827,45.5207493],[-122.6866535,45.5207414],[-122.6866611,45.5207275],[-122.6865868,45.5207074],[-122.6863885,45.5210671]]},
]
footprints.use(FOOTPRINTS, name='Neighbors of Woodcraft Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='96000123'; AZ=170
# Neighbors of Woodcraft Building, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Moderne 1928, 8-story (10 levels) brick veneer tan-orange terra cotta trim, 100x140ft parcel, rusticated base, corner pilasters, gargoyles above large arched street windows, arched Morrison entrance voussoirs, belt courses 4th/6th/7th, brick cornice, flat built-up roof, east large Lodge windows. Photos north/east brick arches, south plain
b=B(REF,wall=(0.62, 0.44, 0.34),roof=(0.36, 0.34, 0.32),trim=(0.82, 0.74, 0.62),accent=(0.25, 0.3, 0.28))
EAVE=30.7; TOTAL=31.4; FRONT=0  # front edge outward normal [0.36, 0.93], L=30.7m
b.walls(EAVE,mat='wall')
b.flat_roof(EAVE)
panels(b,0,6,0.85,2.65,w=1.20,arch=False,door_at=3)  # edge 0 L=30.7m floor0
panels(b,0,6,4.69,6.49,w=1.20,arch=False,door_at=None)  # edge 0 L=30.7m floor1
panels(b,0,6,8.53,10.33,w=1.20,arch=False,door_at=None)  # edge 0 L=30.7m floor2
panels(b,0,6,12.36,14.16,w=1.20,arch=False,door_at=None)  # edge 0 L=30.7m floor3
panels(b,0,6,16.20,18.00,w=1.20,arch=False,door_at=None)  # edge 0 L=30.7m floor4
panels(b,0,6,20.04,21.84,w=1.20,arch=False,door_at=None)  # edge 0 L=30.7m floor5
panels(b,0,6,23.88,25.68,w=1.20,arch=False,door_at=None)  # edge 0 L=30.7m floor6
panels(b,0,6,27.71,29.51,w=1.20,arch=False,door_at=None)  # edge 0 L=30.7m floor7
panels(b,1,6,0.85,2.65,w=1.20,arch=False,door_at=None)  # edge 1 L=30.4m floor0
panels(b,1,6,4.69,6.49,w=1.20,arch=False,door_at=None)  # edge 1 L=30.4m floor1
panels(b,1,6,8.53,10.33,w=1.20,arch=False,door_at=None)  # edge 1 L=30.4m floor2
panels(b,1,6,12.36,14.16,w=1.20,arch=False,door_at=None)  # edge 1 L=30.4m floor3
panels(b,1,6,16.20,18.00,w=1.20,arch=False,door_at=None)  # edge 1 L=30.4m floor4
panels(b,1,6,20.04,21.84,w=1.20,arch=False,door_at=None)  # edge 1 L=30.4m floor5
panels(b,1,6,23.88,25.68,w=1.20,arch=False,door_at=None)  # edge 1 L=30.4m floor6
panels(b,1,6,27.71,29.51,w=1.20,arch=False,door_at=None)  # edge 1 L=30.4m floor7
panels(b,2,2,0.85,2.65,w=1.20,arch=False,door_at=None)  # edge 2 L=12.3m floor0
panels(b,2,2,4.69,6.49,w=1.20,arch=False,door_at=None)  # edge 2 L=12.3m floor1
panels(b,2,2,8.53,10.33,w=1.20,arch=False,door_at=None)  # edge 2 L=12.3m floor2
panels(b,2,2,12.36,14.16,w=1.20,arch=False,door_at=None)  # edge 2 L=12.3m floor3
panels(b,2,2,16.20,18.00,w=1.20,arch=False,door_at=None)  # edge 2 L=12.3m floor4
panels(b,2,2,20.04,21.84,w=1.20,arch=False,door_at=None)  # edge 2 L=12.3m floor5
panels(b,2,2,23.88,25.68,w=1.20,arch=False,door_at=None)  # edge 2 L=12.3m floor6
panels(b,2,2,27.71,29.51,w=1.20,arch=False,door_at=None)  # edge 2 L=12.3m floor7
panels(b,3,1,0.85,2.65,w=1.20,arch=False,door_at=None)  # edge 3 L=6.7m floor0
panels(b,3,1,4.69,6.49,w=1.20,arch=False,door_at=None)  # edge 3 L=6.7m floor1
panels(b,3,1,8.53,10.33,w=1.20,arch=False,door_at=None)  # edge 3 L=6.7m floor2
panels(b,3,1,12.36,14.16,w=1.20,arch=False,door_at=None)  # edge 3 L=6.7m floor3
panels(b,3,1,16.20,18.00,w=1.20,arch=False,door_at=None)  # edge 3 L=6.7m floor4
panels(b,3,1,20.04,21.84,w=1.20,arch=False,door_at=None)  # edge 3 L=6.7m floor5
panels(b,3,1,23.88,25.68,w=1.20,arch=False,door_at=None)  # edge 3 L=6.7m floor6
panels(b,3,1,27.71,29.51,w=1.20,arch=False,door_at=None)  # edge 3 L=6.7m floor7
panels(b,4,1,0.85,2.65,w=1.20,arch=False,door_at=None)  # edge 4 L=3.9m floor0
panels(b,4,1,4.69,6.49,w=1.20,arch=False,door_at=None)  # edge 4 L=3.9m floor1
panels(b,4,1,8.53,10.33,w=1.20,arch=False,door_at=None)  # edge 4 L=3.9m floor2
panels(b,4,1,12.36,14.16,w=1.20,arch=False,door_at=None)  # edge 4 L=3.9m floor3
panels(b,4,1,16.20,18.00,w=1.20,arch=False,door_at=None)  # edge 4 L=3.9m floor4
panels(b,4,1,20.04,21.84,w=1.20,arch=False,door_at=None)  # edge 4 L=3.9m floor5
panels(b,4,1,23.88,25.68,w=1.20,arch=False,door_at=None)  # edge 4 L=3.9m floor6
panels(b,4,1,27.71,29.51,w=1.20,arch=False,door_at=None)  # edge 4 L=3.9m floor7
panels(b,5,3,0.85,2.65,w=1.20,arch=False,door_at=None)  # edge 5 L=15.3m floor0
panels(b,5,3,4.69,6.49,w=1.20,arch=False,door_at=None)  # edge 5 L=15.3m floor1
panels(b,5,3,8.53,10.33,w=1.20,arch=False,door_at=None)  # edge 5 L=15.3m floor2
panels(b,5,3,12.36,14.16,w=1.20,arch=False,door_at=None)  # edge 5 L=15.3m floor3
panels(b,5,3,16.20,18.00,w=1.20,arch=False,door_at=None)  # edge 5 L=15.3m floor4
panels(b,5,3,20.04,21.84,w=1.20,arch=False,door_at=None)  # edge 5 L=15.3m floor5
panels(b,5,3,23.88,25.68,w=1.20,arch=False,door_at=None)  # edge 5 L=15.3m floor6
panels(b,5,3,27.71,29.51,w=1.20,arch=False,door_at=None)  # edge 5 L=15.3m floor7
panels(b,7,1,0.85,2.65,w=1.20,arch=False,door_at=None)  # edge 7 L=2.4m floor0
panels(b,7,1,4.69,6.49,w=1.20,arch=False,door_at=None)  # edge 7 L=2.4m floor1
panels(b,7,1,8.53,10.33,w=1.20,arch=False,door_at=None)  # edge 7 L=2.4m floor2
panels(b,7,1,12.36,14.16,w=1.20,arch=False,door_at=None)  # edge 7 L=2.4m floor3
panels(b,7,1,16.20,18.00,w=1.20,arch=False,door_at=None)  # edge 7 L=2.4m floor4
panels(b,7,1,20.04,21.84,w=1.20,arch=False,door_at=None)  # edge 7 L=2.4m floor5
panels(b,7,1,23.88,25.68,w=1.20,arch=False,door_at=None)  # edge 7 L=2.4m floor6
panels(b,7,1,27.71,29.51,w=1.20,arch=False,door_at=None)  # edge 7 L=2.4m floor7
panels(b,9,1,0.85,2.65,w=1.20,arch=False,door_at=None)  # edge 9 L=6.2m floor0
panels(b,9,1,4.69,6.49,w=1.20,arch=False,door_at=None)  # edge 9 L=6.2m floor1
panels(b,9,1,8.53,10.33,w=1.20,arch=False,door_at=None)  # edge 9 L=6.2m floor2
panels(b,9,1,12.36,14.16,w=1.20,arch=False,door_at=None)  # edge 9 L=6.2m floor3
panels(b,9,1,16.20,18.00,w=1.20,arch=False,door_at=None)  # edge 9 L=6.2m floor4
panels(b,9,1,20.04,21.84,w=1.20,arch=False,door_at=None)  # edge 9 L=6.2m floor5
panels(b,9,1,23.88,25.68,w=1.20,arch=False,door_at=None)  # edge 9 L=6.2m floor6
panels(b,9,1,27.71,29.51,w=1.20,arch=False,door_at=None)  # edge 9 L=6.2m floor7
panels(b,10,9,0.85,2.65,w=1.20,arch=False,door_at=None)  # edge 10 L=42.7m floor0
panels(b,10,9,4.69,6.49,w=1.20,arch=False,door_at=None)  # edge 10 L=42.7m floor1
panels(b,10,9,8.53,10.33,w=1.20,arch=False,door_at=None)  # edge 10 L=42.7m floor2
panels(b,10,9,12.36,14.16,w=1.20,arch=False,door_at=None)  # edge 10 L=42.7m floor3
panels(b,10,9,16.20,18.00,w=1.20,arch=False,door_at=None)  # edge 10 L=42.7m floor4
panels(b,10,9,20.04,21.84,w=1.20,arch=False,door_at=None)  # edge 10 L=42.7m floor5
panels(b,10,9,23.88,25.68,w=1.20,arch=False,door_at=None)  # edge 10 L=42.7m floor6
panels(b,10,9,27.71,29.51,w=1.20,arch=False,door_at=None)  # edge 10 L=42.7m floor7
band(b,3.8,4.15,'trim',0.16); band(b,15.0,15.35,'trim',0.14); band(b,22.5,22.85,'trim',0.14); band(b,26.2,26.55,'trim',0.14)  # base + belt courses 4/6/7
band(b,EAVE-0.5,EAVE+0.25,'trim',0.20)  # brick cornice
# Independent review fix (tranche17): arched Morrison entrance and rusticated base were absent from the plain brick block; added arched entrance front and stone base.
arch_front(b,FRONT,t=0.5,w=4.2,h0=0.2,h1=7.6); band2(b,0.0,3.8,'stone',0.10)
finish(b,EAVE,TOTAL,['Moderne 1928, 8-story (10 levels) brick veneer tan-orange terra cotta trim, 100x140ft parcel, rusticated base, corner pilasters, gargoyles above large arched street windows, arched Morrison entrance voussoirs, belt courses 4th/6th/7th, brick cornice, flat built-up roof, east large Lodge windows. Photos north/east brick arches, south plain', 'Queue footprint 1253m2 height 30.7 floors 7 score 77.2 front edge 0 extents 42.8x30.7m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
