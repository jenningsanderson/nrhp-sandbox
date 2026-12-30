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
 {'gersId':'e43080a5-e991-4295-bf99-4037cc98c334','version':1,
  'outline':[[-122.5818814,45.2246202],[-122.5818329,45.2247388],[-122.5820285,45.2247788],[-122.5820502,45.2247258],[-122.5821555,45.2247474],[-122.582204,45.2246291],[-122.5819407,45.2245752],[-122.5819189,45.224628],[-122.5818814,45.2246202]]},
]
footprints.use(FOOTPRINTS, name="Howard's Gristmill")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000478'; AZ=35
# Howard's Gristmill, Mulino — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos 1851 gristmill 1.5st hewn frame 1890 east overhang dock west addition south lean-to posts/piers
b=B(REF,wall=(0.55, 0.48, 0.4),roof=(0.3, 0.28, 0.26),trim=(0.7, 0.64, 0.55),accent=(0.35, 0.3, 0.25))
EAVE=8.0; TOTAL=11.5; FRONT=0  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,h0=2.2,mat='wall')
for _x,_y in [(-8,-5),(0,-6),(8,-5),(-8,5),(0,6),(8,5)]: b.box('trim',b.cx+_x,b.cy+_y,0,2.4,0.45,0.45)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,3,3.2,4.8,w=0.9,arch=False,door_at=1)  # edge 0 L=13.7m floor0
panels(b,0,3,6,7.4,w=0.9,arch=False,door_at=None)  # edge 0 L=13.7m floor1
panels(b,1,4,3.2,4.8,w=0.9,arch=False,door_at=None)  # edge 1 L=16.0m floor0
panels(b,1,4,6,7.4,w=0.9,arch=False,door_at=None)  # edge 1 L=16.0m floor1
panels(b,2,1,3.2,4.8,w=0.9,arch=False,door_at=None)  # edge 2 L=6.1m floor0
panels(b,2,1,6,7.4,w=0.9,arch=False,door_at=None)  # edge 2 L=6.1m floor1
panels(b,3,2,3.2,4.8,w=0.9,arch=False,door_at=None)  # edge 3 L=8.6m floor0
panels(b,3,2,6,7.4,w=0.9,arch=False,door_at=None)  # edge 3 L=8.6m floor1
panels(b,4,3,3.2,4.8,w=0.9,arch=False,door_at=None)  # edge 4 L=13.6m floor0
panels(b,4,3,6,7.4,w=0.9,arch=False,door_at=None)  # edge 4 L=13.6m floor1
panels(b,5,5,3.2,4.8,w=0.9,arch=False,door_at=None)  # edge 5 L=21.5m floor0
panels(b,5,5,6,7.4,w=0.9,arch=False,door_at=None)  # edge 5 L=21.5m floor1
panels(b,6,1,3.2,4.8,w=0.9,arch=False,door_at=None)  # edge 6 L=6.1m floor0
panels(b,6,1,6,7.4,w=0.9,arch=False,door_at=None)  # edge 6 L=6.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.8,h=3.6,depth=3.2)
finish(b,EAVE,TOTAL,['Nomination+photos 1851 gristmill 1.5st hewn frame 1890 east overhang dock west addition south lean-to posts/piers', 'Queue footprint 416m2 height 13.1 floors None score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
