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
 {'gersId':'da6c8d29-320c-4a0e-9850-a533b787a396','version':2,
  'outline':[[-122.6822608,45.5148288],[-122.6821965,45.5149475],[-122.68221,45.5149511],[-122.6824476,45.5150143],[-122.6825083,45.5149022],[-122.6825196,45.5148814],[-122.6822685,45.5148146],[-122.6822608,45.5148288]]},
]
footprints.use(FOOTPRINTS, name='Ladd Carriage House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='09001211'; AZ=35
# Ladd Carriage House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+embedded photos Queen Anne Stick carriage 2.5st fishscale steep multiple trussed gables carriage openings arched windows
b=B(REF,wall=(0.42, 0.32, 0.24),roof=(0.28, 0.26, 0.24),trim=(0.85, 0.78, 0.62),accent=(0.55, 0.35, 0.2))
EAVE=6.0; TOTAL=9.6; FRONT=0  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,4,0.4,3.2,w=1.6,arch=True,door_at=2)  # edge 0 L=14.0m floor0
panels(b,0,4,4.4,5.8,w=1.0,arch=False,door_at=None)  # edge 0 L=14.0m floor1
panels(b,2,5,0.4,3.2,w=1.6,arch=True,door_at=None)  # edge 2 L=19.8m floor0
panels(b,2,5,4.4,5.8,w=1.0,arch=False,door_at=None)  # edge 2 L=19.8m floor1
panels(b,3,3,0.4,3.2,w=1.6,arch=True,door_at=None)  # edge 3 L=13.3m floor0
panels(b,3,3,4.4,5.8,w=1.0,arch=False,door_at=None)  # edge 3 L=13.3m floor1
panels(b,5,6,0.4,3.2,w=1.6,arch=True,door_at=None)  # edge 5 L=20.9m floor0
panels(b,5,6,4.4,5.8,w=1.0,arch=False,door_at=None)  # edge 5 L=20.9m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(2):
 t=0.28+0.44*(k/1 if 2>1 else 0.5); x=a[0]+(c[0]-a[0])*t+n[0]*0.15; y=a[1]+(c[1]-a[1])*t+n[1]*0.15; dormer(b,x,y,EAVE-0.55,w=1.15,d=1.3,h=1.15,yaw=yaw+math.pi/2)
finish(b,EAVE,TOTAL,['Nomination+embedded photos Queen Anne Stick carriage 2.5st fishscale steep multiple trussed gables carriage openings arched windows', 'Queue footprint 331m2 height 7.690855979919434 floors 2 score 119.1 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
