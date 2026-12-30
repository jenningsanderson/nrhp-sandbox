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
 {'gersId':'99cdba9f-d026-4d2d-99fc-c3509b550812','version':2,
  'outline':[[-122.6986395,45.5202514],[-122.6984825,45.5202513],[-122.6984824,45.5203634],[-122.6985279,45.5203634],[-122.6985279,45.5203742],[-122.6985957,45.5203742],[-122.6985957,45.5203592],[-122.6986437,45.5203593],[-122.6986437,45.5203729],[-122.6987186,45.520373],[-122.6987187,45.5202763],[-122.698667,45.5202763],[-122.698667,45.5202626],[-122.6986395,45.5202626],[-122.6986395,45.5202514]]},
]
footprints.use(FOOTPRINTS, name='Wortman, H. C., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='88001245'; AZ=120
# Wortman, H. C., House, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2.5st Queen Anne cut stone 1st/fishscale shingle 2nd flared, steep 12/12 cross gable dominant east front, inset porch eyebrow dormer, cant bay ashlar, half-timber north bay, chimneys; photos NE/SE context
b=B(REF,wall=(0.66, 0.6, 0.52),roof=(0.34, 0.32, 0.3),trim=(0.9, 0.87, 0.8),accent=(0.25, 0.3, 0.28))
b.colors['stone']=(0.58, 0.55, 0.5)
EAVE=7.1; TOTAL=11.0; FRONT=1
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
gable_prism(b,bcx,bcy,17,12.5,EAVE,TOTAL,axis='x',over=0.35,yaw=0)
panels(b,0,4,1,2.9,w=1.05,arch=False,door_at=None)  # edge 0 L=12.2m floor0
panels(b,0,4,4.3,6.4,w=1.05,arch=False,door_at=None)  # edge 0 L=12.2m floor1
panels(b,1,4,1,2.9,w=1.05,arch=False,door_at=2)  # edge 1 L=12.4m floor0
panels(b,1,4,4.3,6.4,w=1.05,arch=False,door_at=None)  # edge 1 L=12.4m floor1
panels(b,2,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 2 L=3.5m floor0
panels(b,2,1,4.3,6.4,w=1.05,arch=False,door_at=None)  # edge 2 L=3.5m floor1
panels(b,4,2,1,2.9,w=1.05,arch=False,door_at=None)  # edge 4 L=5.3m floor0
panels(b,4,2,4.3,6.4,w=1.05,arch=False,door_at=None)  # edge 4 L=5.3m floor1
panels(b,6,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 6 L=3.7m floor0
panels(b,6,1,4.3,6.4,w=1.05,arch=False,door_at=None)  # edge 6 L=3.7m floor1
panels(b,8,2,1,2.9,w=1.05,arch=False,door_at=None)  # edge 8 L=5.8m floor0
panels(b,8,2,4.3,6.4,w=1.05,arch=False,door_at=None)  # edge 8 L=5.8m floor1
panels(b,9,3,1,2.9,w=1.05,arch=False,door_at=None)  # edge 9 L=10.7m floor0
panels(b,9,3,4.3,6.4,w=1.05,arch=False,door_at=None)  # edge 9 L=10.7m floor1
panels(b,10,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 10 L=4.0m floor0
panels(b,10,1,4.3,6.4,w=1.05,arch=False,door_at=None)  # edge 10 L=4.0m floor1
band(b,0,3.4,'stone',0.08); band(b,3.4,3.75,'trim',0.16)
gable_prism(b,bcx+4,bcy+3,7,6,6.2,10.2,axis='y',over=0.3)
b.porch(FRONT,width_frac=0.5,h=3.4,depth=1.9)
dormer(b,bcx+6,bcy-2,7.6,w=1.2,d=1.1,h=1.1,yaw=1.57)
b.chimney(-3,2,11.6); b.chimney(3,-3,11.6)
finish(b,EAVE,TOTAL,['Nomination: 2.5st Queen Anne cut stone 1st/fishscale shingle 2nd flared, steep 12/12 cross gable dominant east front, inset porch eyebrow dormer, cant bay ashlar, half-timber north bay, chimneys; photos NE/SE context', 'Queue footprint 227m2 height 7.358060836791992 floors 2 score 100.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
