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
 {'gersId':'8cf4aaa6-0128-4a5a-b2da-144bfaff721f','version':2,
  'outline':[[-123.2648565,44.562288],[-123.2648449,44.5622853],[-123.264864,44.5622448],[-123.2648324,44.5622372],[-123.2648382,44.5622249],[-123.2647777,44.5622105],[-123.2647728,44.5622209],[-123.2647005,44.5622036],[-123.2646658,44.5622771],[-123.2646774,44.5622799],[-123.2646724,44.5622906],[-123.2647297,44.5623043],[-123.2647328,44.5622976],[-123.2648204,44.5623186],[-123.2648216,44.5623162],[-123.264841,44.5623208],[-123.2648565,44.562288]]},
]
footprints.use(FOOTPRINTS, name='Wilson, James O., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='80004546'; AZ=101
# Wilson, James O., House, Corvallis — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st Queen Anne frame drop siding ground/fishscale shingles 2nd flared, jerkin-head hip shingled roof, gablets/bays/porches, east 2st gable projection + shed porch, north polygonal bay conical roof, 2 tall brick chimneys; photos south+east historic/1980
b=B(REF,wall=(0.76, 0.72, 0.64),roof=(0.36, 0.34, 0.32),trim=(0.92, 0.9, 0.85),accent=(0.25, 0.3, 0.28))
EAVE=6.7; TOTAL=9.8; FRONT=7
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
hip_prism(b,bcx,bcy,13.5,11.5,EAVE,TOTAL,over=0.35,yaw=-0.32)
panels(b,1,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 1 L=4.7m floor0
panels(b,1,1,4.2,6.2,w=1.05,arch=False,door_at=None)  # edge 1 L=4.7m floor1
panels(b,2,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 2 L=2.6m floor0
panels(b,2,1,4.2,6.2,w=1.05,arch=False,door_at=None)  # edge 2 L=2.6m floor1
panels(b,4,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 4 L=5.1m floor0
panels(b,4,1,4.2,6.2,w=1.05,arch=False,door_at=None)  # edge 4 L=5.1m floor1
panels(b,6,2,1,2.9,w=1.05,arch=False,door_at=None)  # edge 6 L=6.0m floor0
panels(b,6,2,4.2,6.2,w=1.05,arch=False,door_at=None)  # edge 6 L=6.0m floor1
panels(b,7,3,1,2.9,w=1.05,arch=False,door_at=1)  # edge 7 L=8.6m floor0
panels(b,7,3,4.2,6.2,w=1.05,arch=False,door_at=None)  # edge 7 L=8.6m floor1
panels(b,10,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 10 L=4.8m floor0
panels(b,10,1,4.2,6.2,w=1.05,arch=False,door_at=None)  # edge 10 L=4.8m floor1
panels(b,12,2,1,2.9,w=1.05,arch=False,door_at=None)  # edge 12 L=7.3m floor0
panels(b,12,2,4.2,6.2,w=1.05,arch=False,door_at=None)  # edge 12 L=7.3m floor1
panels(b,14,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 14 L=3.8m floor0
panels(b,14,1,4.2,6.2,w=1.05,arch=False,door_at=None)  # edge 14 L=3.8m floor1
band(b,3.45,3.8,'trim',0.16)
gable_prism(b,bcx+5.4,bcy-1,4.6,5.2,5.4,9.2,axis='x',over=0.3,yaw=-0.32)
b.porch(FRONT,width_frac=0.55,h=3.4,depth=1.9)
prism(b,bcx,bcy+5.6,1.7,0,6.4,mat='wall',n=8); cone(b,bcx,bcy+5.6,2.0,6.4,8.4,mat='roof',n=8)
b.chimney(0,-2,10.3); b.chimney(-4,0,10.3)
finish(b,EAVE,TOTAL,['Nomination: 2st Queen Anne frame drop siding ground/fishscale shingles 2nd flared, jerkin-head hip shingled roof, gablets/bays/porches, east 2st gable projection + shed porch, north polygonal bay conical roof, 2 tall brick chimneys; photos south+east historic/1980', 'Queue footprint 138m2 height 5.120827674865723 floors 2 score 113.0 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
