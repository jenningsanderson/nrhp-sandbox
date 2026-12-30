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
 {'gersId':'70b5e91c-952a-498b-9cef-e6e215a2ebc9','version':1,
  'outline':[[-122.6948441,45.5102483],[-122.6949776,45.5102827],[-122.6950184,45.5101808],[-122.6949595,45.5101655],[-122.6949523,45.5101807],[-122.6948855,45.5101628],[-122.6948939,45.5101284],[-122.6946912,45.5100667],[-122.6946263,45.5101992],[-122.694642,45.510203],[-122.6946256,45.5102306],[-122.6947395,45.5102599],[-122.6947485,45.510242],[-122.6948311,45.510265],[-122.6948441,45.5102483]]},
]
footprints.use(FOOTPRINTS, name='Menefee, L. B., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='89001866'; AZ=35
# Menefee, L. B., House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2st+partial3 Arts&Crafts cedar shingle/stucco steep 12/12 gable parallel Myrtle, wide N porch 3 octagonal columns, flat dormer, square/angled bays, stucco chimneys; photo N front
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.35, 0.3, 0.26),trim=(0.95, 0.93, 0.88),accent=(0.45, 0.38, 0.3))
EAVE=6.8; TOTAL=10.2; FRONT=0  # front edge compass 20deg L=11.1m vs nomination/photo front 0deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,3,0.90,2.55,w=1.05,arch=False,door_at=1)  # edge 0 L=11.1m floor0
panels(b,0,3,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 0 L=11.1m floor1
panels(b,1,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=11.7m floor0
panels(b,1,4,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 1 L=11.7m floor1
panels(b,2,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=4.9m floor0
panels(b,2,2,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 2 L=4.9m floor1
panels(b,4,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=5.6m floor0
panels(b,4,2,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 4 L=5.6m floor1
panels(b,5,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=3.9m floor0
panels(b,5,1,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 5 L=3.9m floor1
panels(b,6,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=17.2m floor0
panels(b,6,5,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 6 L=17.2m floor1
panels(b,7,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=15.5m floor0
panels(b,7,5,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 7 L=15.5m floor1
panels(b,9,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 9 L=3.3m floor0
panels(b,9,1,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 9 L=3.3m floor1
panels(b,10,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 10 L=9.5m floor0
panels(b,10,3,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 10 L=9.5m floor1
panels(b,12,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 12 L=6.9m floor0
panels(b,12,2,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 12 L=6.9m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
b.chimney(x=4.3,y=0,h=10.649999999999999)
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
# Independent review (separate agent, tranche7): wide N porch w/ columns + steep front gablet (photo/S7) over plain extrusion
porch_cols(b,FRONT,0.72,3.2,2.2,4)
gablet(b,FRONT,0.5,3.0,EAVE-0.4,TOTAL+0.1)
band2(b,EAVE-0.35,EAVE,'trim',0.18)
finish(b,EAVE,TOTAL,['2st+partial3 Arts&Crafts cedar shingle/stucco steep 12/12 gable parallel Myrtle, wide N porch 3 octagonal columns, flat dormer, square/angled bays, stucco chimneys; photo N front','Queue footprint 424m2 height 6.5 floors 2 score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
