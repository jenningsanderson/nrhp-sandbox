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
 {'gersId':'e06d6da7-d388-4542-bb45-37d73253f06a','version':2,
  'outline':[[-122.6931603,45.5110612],[-122.6931897,45.5110675],[-122.693179,45.5110923],[-122.6932614,45.5111099],[-122.6932796,45.5110781],[-122.6932678,45.5110742],[-122.6933183,45.5109734],[-122.6932202,45.5109493],[-122.6932255,45.5109369],[-122.6931411,45.5109167],[-122.693132,45.5109332],[-122.6930927,45.510923],[-122.6930504,45.510984],[-122.6930247,45.5109749],[-122.6929753,45.5110552],[-122.693097,45.5110829],[-122.6931101,45.511069],[-122.6931571,45.5110777],[-122.6931603,45.5110612]]},
]
footprints.use(FOOTPRINTS, name='Wells, William Bittle, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000519'; AZ=11
# Wells, William Bittle, House, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 3st Arts&Crafts 58x72ft S-plan, clinker brick 1st, cedar shingle 2nd, medium gable wide eaves 5 gable dormers, brick porch/terraces south, bow+segmental-arch windows SW, central double chimneys; photos south+west
b=B(REF,wall=(0.58, 0.48, 0.38),roof=(0.36, 0.33, 0.3),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.3, 0.28))
b.colors['brick']=(0.5, 0.3, 0.24)
EAVE=7.2; TOTAL=10.4; FRONT=8
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,1,1,1.0,2.9,w=1.2,arch=False,door_at=None)  # edge 1 L=2.9m floor0
panels(b,1,1,4.2,6.4,w=1.1,arch=False,door_at=None)  # edge 1 L=2.9m floor1
panels(b,2,2,1.0,2.9,w=1.2,arch=False,door_at=None)  # edge 2 L=6.7m floor0
panels(b,2,2,4.2,6.4,w=1.1,arch=False,door_at=None)  # edge 2 L=6.7m floor1
panels(b,3,1,1.0,2.9,w=1.2,arch=False,door_at=None)  # edge 3 L=3.8m floor0
panels(b,3,1,4.2,6.4,w=1.1,arch=False,door_at=None)  # edge 3 L=3.8m floor1
panels(b,5,3,1.0,2.9,w=1.2,arch=False,door_at=None)  # edge 5 L=11.8m floor0
panels(b,5,3,4.2,6.4,w=1.1,arch=False,door_at=None)  # edge 5 L=11.8m floor1
panels(b,6,2,1.0,2.9,w=1.2,arch=False,door_at=None)  # edge 6 L=8.1m floor0
panels(b,6,2,4.2,6.4,w=1.1,arch=False,door_at=None)  # edge 6 L=8.1m floor1
panels(b,8,3,1.0,2.9,w=1.2,arch=False,door_at=1)  # edge 8 L=7.0m floor0
panels(b,8,3,4.2,6.4,w=1.1,arch=False,door_at=None)  # edge 8 L=7.0m floor1
panels(b,10,1,1.0,2.9,w=1.2,arch=False,door_at=None)  # edge 10 L=3.3m floor0
panels(b,10,1,4.2,6.4,w=1.1,arch=False,door_at=None)  # edge 10 L=3.3m floor1
panels(b,11,2,1.0,2.9,w=1.2,arch=False,door_at=None)  # edge 11 L=7.5m floor0
panels(b,11,2,4.2,6.4,w=1.1,arch=False,door_at=None)  # edge 11 L=7.5m floor1
panels(b,13,3,1.0,2.9,w=1.2,arch=False,door_at=None)  # edge 13 L=9.7m floor0
panels(b,13,3,4.2,6.4,w=1.1,arch=False,door_at=None)  # edge 13 L=9.7m floor1
panels(b,14,3,1.0,2.9,w=1.2,arch=False,door_at=None)  # edge 14 L=10.0m floor0
panels(b,14,3,4.2,6.4,w=1.1,arch=False,door_at=None)  # edge 14 L=10.0m floor1
panels(b,16,1,1.0,2.9,w=1.2,arch=False,door_at=None)  # edge 16 L=3.8m floor0
panels(b,16,1,4.2,6.4,w=1.1,arch=False,door_at=None)  # edge 16 L=3.8m floor1
band(b,0,3.35,'brick',0.07)
band(b,3.35,3.65,'trim',0.14)
b.porch(8,width_frac=0.7,h=3.5,depth=2.2)
for dx,dy,yaw in [(-7,-4,0),(-2.5,-5,0),(3,-5,0),(8,-3,0),(0,4,3.14)]: dormer(b,b.cx+dx,b.cy+dy,7.7,w=1.3,d=1.2,h=1.4,yaw=yaw)
b.chimney(-6,0,11.0); b.chimney(6,0,11.0)
# Independent review fix: Section 7: medium-pitch gable with wide eaves and 5 gable dormers, not a hip slab; main roof rebuilt as footprint gable.
finish(b,EAVE,TOTAL,['Nomination: 3st Arts&Crafts 58x72ft S-plan, clinker brick 1st, cedar shingle 2nd, medium gable wide eaves 5 gable dormers, brick porch/terraces south, bow+segmental-arch windows SW, central double chimneys; photos south+west', 'Queue footprint 342m2 height 7.028896808624268 floors 4 score 100.0 front edge 8'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
