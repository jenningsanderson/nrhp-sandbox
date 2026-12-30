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
 {'gersId':'9fa3bbe0-305d-4fbc-9a8b-6b40b0928d20','version':2,
  'outline':[[-122.7062399,45.5221886],[-122.7062664,45.5221887],[-122.7062664,45.5222349],[-122.7063411,45.522235],[-122.7063411,45.5221926],[-122.706414,45.5221926],[-122.7064142,45.522009],[-122.7063865,45.522009],[-122.7063865,45.5219849],[-122.7062481,45.5219847],[-122.7062481,45.5220122],[-122.7062381,45.5220122],[-122.706238,45.5220364],[-122.7062097,45.5220363],[-122.7062095,45.5221062],[-122.7062401,45.5221062],[-122.7062399,45.5221886]]},
]
footprints.use(FOOTPRINTS, name='Maegly, A. H., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000518'; AZ=35
# Maegly, A. H., House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Prairie stucco low hip tile porte cochere corner piers ribbon windows frieze oriels
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.5, 0.34, 0.24),trim=(0.6, 0.45, 0.32),accent=(0.35, 0.4, 0.35))
EAVE=6.2; TOTAL=8.2; FRONT=5  # front edge chosen by compass 180deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,1,1,1,2.8,w=1.2,arch=False,door_at=None)  # edge 1 L=5.1m floor0
panels(b,1,1,4.8,5.9,w=1.4,arch=False,door_at=None)  # edge 1 L=5.1m floor1
panels(b,2,2,1,2.8,w=1.2,arch=False,door_at=None)  # edge 2 L=5.8m floor0
panels(b,2,2,4.8,5.9,w=1.4,arch=False,door_at=None)  # edge 2 L=5.8m floor1
panels(b,3,1,1,2.8,w=1.2,arch=False,door_at=None)  # edge 3 L=4.7m floor0
panels(b,3,1,4.8,5.9,w=1.4,arch=False,door_at=None)  # edge 3 L=4.7m floor1
panels(b,4,1,1,2.8,w=1.2,arch=False,door_at=None)  # edge 4 L=5.7m floor0
panels(b,4,1,4.8,5.9,w=1.4,arch=False,door_at=None)  # edge 4 L=5.7m floor1
panels(b,5,5,1,2.8,w=1.2,arch=False,door_at=2)  # edge 5 L=20.3m floor0
panels(b,5,5,4.8,5.9,w=1.4,arch=False,door_at=None)  # edge 5 L=20.3m floor1
panels(b,8,3,1,2.8,w=1.2,arch=False,door_at=None)  # edge 8 L=10.8m floor0
panels(b,8,3,4.8,5.9,w=1.4,arch=False,door_at=None)  # edge 8 L=10.8m floor1
panels(b,13,2,1,2.8,w=1.2,arch=False,door_at=None)  # edge 13 L=7.7m floor0
panels(b,13,2,4.8,5.9,w=1.4,arch=False,door_at=None)  # edge 13 L=7.7m floor1
panels(b,15,2,1,2.8,w=1.2,arch=False,door_at=None)  # edge 15 L=9.1m floor0
panels(b,15,2,4.8,5.9,w=1.4,arch=False,door_at=None)  # edge 15 L=9.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.28,0.72):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55; b.box('wall',x,y,0.7,min(EAVE-0.4,6.2),1.9,0.95,yaw=yaw); b.box('glass',x+n[0]*0.5,y+n[1]*0.5,1.4,min(EAVE-1.0,5.4),1.25,0.12,yaw=yaw)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.42,h=3.3,depth=3.6)
for _h in [EAVE*0.34,EAVE*0.62,EAVE*0.88]: band(b,_h,_h+0.32,'trim',0.12)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(7):
 t=0.06+0.88*k/6; x=a[0]+(c[0]-a[0])*t+n[0]*0.22; y=a[1]+(c[1]-a[1])*t+n[1]*0.22; b.box('trim',x,y,0,EAVE,0.55,0.45,yaw=yaw)
finish(b,EAVE,TOTAL,['Nomination+photos Prairie stucco low hip tile porte cochere corner piers ribbon windows frieze oriels', 'Queue footprint 352m2 height 7.0 floors 2 score 100.0 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
