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
 {'gersId':'a140d844-0906-42ab-abdf-3b7bd8fdbbd8','version':1,
  'outline':[[-122.6378087,45.550485],[-122.6378587,45.5504098],[-122.637794,45.5503885],[-122.6378098,45.5503648],[-122.6377497,45.550345],[-122.6377252,45.5503818],[-122.6376014,45.5503411],[-122.6375446,45.5504264],[-122.6376614,45.5504648],[-122.6376389,45.5504986],[-122.6377373,45.550531],[-122.6377752,45.550474],[-122.6378087,45.550485]]},
]
footprints.use(FOOTPRINTS, name='Woerner, Louis and Elizabeth, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05000516'; AZ=5
# Woerner, Louis and Elizabeth, House, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2.5st Arts&Crafts white stucco, central hipped roof telescoping steep gables south front, 2st polygonal bay leaded windows, gabled entrance porch wood columns, Palladian windows, massive brick chimney peak; photos front/south
b=B(REF,wall=(0.9, 0.88, 0.84),roof=(0.36, 0.34, 0.32),trim=(0.95, 0.93, 0.9),accent=(0.25, 0.3, 0.28))
b.colors['brick']=(0.55, 0.34, 0.28)
EAVE=7.5; TOTAL=11.4; FRONT=5
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,3,1,3.1,w=1.15,arch=False,door_at=None)  # edge 0 L=9.2m floor0
panels(b,0,3,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 0 L=9.2m floor1
panels(b,1,2,1,3.1,w=1.15,arch=False,door_at=None)  # edge 1 L=5.6m floor0
panels(b,1,2,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 1 L=5.6m floor1
panels(b,2,1,1,3.1,w=1.15,arch=False,door_at=None)  # edge 2 L=2.9m floor0
panels(b,2,1,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 2 L=2.9m floor1
panels(b,3,1,1,3.1,w=1.15,arch=False,door_at=None)  # edge 3 L=5.2m floor0
panels(b,3,1,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 3 L=5.2m floor1
panels(b,4,1,1,3.1,w=1.15,arch=False,door_at=None)  # edge 4 L=4.5m floor0
panels(b,4,1,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 4 L=4.5m floor1
panels(b,5,4,1,3.1,w=1.15,arch=False,door_at=2)  # edge 5 L=10.6m floor0
panels(b,5,4,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 5 L=10.6m floor1
panels(b,6,3,1,3.1,w=1.15,arch=False,door_at=None)  # edge 6 L=10.4m floor0
panels(b,6,3,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 6 L=10.4m floor1
panels(b,7,3,1,3.1,w=1.15,arch=False,door_at=None)  # edge 7 L=10.0m floor0
panels(b,7,3,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 7 L=10.0m floor1
panels(b,8,1,1,3.1,w=1.15,arch=False,door_at=None)  # edge 8 L=4.1m floor0
panels(b,8,1,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 8 L=4.1m floor1
panels(b,9,2,1,3.1,w=1.15,arch=False,door_at=None)  # edge 9 L=8.5m floor0
panels(b,9,2,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 9 L=8.5m floor1
panels(b,10,2,1,3.1,w=1.15,arch=False,door_at=None)  # edge 10 L=7.0m floor0
panels(b,10,2,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 10 L=7.0m floor1
panels(b,11,1,1,3.1,w=1.15,arch=False,door_at=None)  # edge 11 L=2.9m floor0
panels(b,11,1,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 11 L=2.9m floor1
for dx,hh in [(-6,8.6),(0,10.0),(6,11.2)]: gable_prism(b,bcx+dx,bcy-6.2,5.2,4.6,5.6,hh,axis='y',over=0.3,yaw=0.42)
b.porch(FRONT,width_frac=0.34,h=3.8,depth=2.0)
prism(b,bcx+1,bcy-7.2,2.2,0,7.0,mat='wall',n=6)
b.box('brick',bcx-2,bcy+2,7.5,12.2,1.5,1.5)
# Independent review fix: central hipped roof was a mis-yawed slab behind the telescoping south gables; rebuilt footprint-following hip.
finish(b,EAVE,TOTAL,['Nomination: 2.5st Arts&Crafts white stucco, central hipped roof telescoping steep gables south front, 2st polygonal bay leaded windows, gabled entrance porch wood columns, Palladian windows, massive brick chimney peak; photos front/south', 'Queue footprint 284m2 height 10.8 floors 2 score 100.0 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
