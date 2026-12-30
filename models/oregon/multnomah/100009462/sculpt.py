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
 {'gersId':'d28d082f-2acc-47c8-89a9-6f46e9b22ce4','version':1,
  'outline':[[-122.7112884,45.5340633],[-122.7112879,45.5340858],[-122.711348,45.5340845],[-122.7113472,45.5340639],[-122.7113594,45.5340629],[-122.7113587,45.5340433],[-122.7113907,45.5340417],[-122.7113876,45.5339635],[-122.7113459,45.5339652],[-122.7113454,45.5339516],[-122.7111622,45.5339519],[-122.7111627,45.5339654],[-122.7111195,45.5339663],[-122.7111192,45.5339798],[-122.7111082,45.5339931],[-122.7111116,45.5340017],[-122.71112,45.5340086],[-122.7111202,45.5340232],[-122.7111603,45.534023],[-122.7111607,45.5340393],[-122.7111789,45.5340399],[-122.7111889,45.5340476],[-122.7111974,45.5340513],[-122.7112072,45.5340531],[-122.711217,45.5340529],[-122.7112252,45.5340498],[-122.7112334,45.5340457],[-122.7112396,45.5340378],[-122.7112712,45.5340371],[-122.7112731,45.5340636],[-122.7112884,45.5340633]]},
]
footprints.use(FOOTPRINTS, name='Parker, J. J. and Hazel, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='100009462'; AZ=215
# Parker, J. J. and Hazel, House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: SUBSTITUTE OR-SHPO: Colonial Revival 2st wood lap siding bell-cast hip wide eaves, symmetrical S facade broken-pediment door, bay windows S/W, shutters, 2 red brick chimneys, rear additions; photos in nomination
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.36, 0.33, 0.3),trim=(0.96, 0.94, 0.9),accent=(0.4, 0.48, 0.4))
EAVE=6.6; TOTAL=9.4; FRONT=9  # front edge compass 180deg L=14.3m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=2.5m floor0
panels(b,0,1,4.20,5.85,w=1.05,arch=False,door_at=None)  # edge 0 L=2.5m floor1
panels(b,1,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=4.7m floor0
panels(b,1,2,4.20,5.85,w=1.05,arch=False,door_at=None)  # edge 1 L=4.7m floor1
panels(b,5,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=2.5m floor0
panels(b,5,1,4.20,5.85,w=1.05,arch=False,door_at=None)  # edge 5 L=2.5m floor1
panels(b,6,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=8.6m floor0
panels(b,6,3,4.20,5.85,w=1.05,arch=False,door_at=None)  # edge 6 L=8.6m floor1
panels(b,7,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=3.3m floor0
panels(b,7,1,4.20,5.85,w=1.05,arch=False,door_at=None)  # edge 7 L=3.3m floor1
panels(b,9,5,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 9 L=14.3m floor0
panels(b,9,5,4.20,5.85,w=1.05,arch=False,door_at=None)  # edge 9 L=14.3m floor1
panels(b,11,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 11 L=3.4m floor0
panels(b,11,1,4.20,5.85,w=1.05,arch=False,door_at=None)  # edge 11 L=3.4m floor1
panels(b,17,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 17 L=3.1m floor0
panels(b,17,1,4.20,5.85,w=1.05,arch=False,door_at=None)  # edge 17 L=3.1m floor1
panels(b,27,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 27 L=2.5m floor0
panels(b,27,1,4.20,5.85,w=1.05,arch=False,door_at=None)  # edge 27 L=2.5m floor1
panels(b,28,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 28 L=2.9m floor0
panels(b,28,1,4.20,5.85,w=1.05,arch=False,door_at=None)  # edge 28 L=2.9m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
b.chimney(x=3.1,y=0,h=9.85)
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
# Independent review (separate agent, tranche7): broken-pediment entry portico + bay windows + paired chimneys (substitute S7)
porch_cols(b,FRONT,0.28,3.2,1.8,2)
gablet(b,FRONT,0.5,2.4,3.3,4.9)
bay(b,FRONT,0.18,2.6,0.9,0.3,3.6)
chimney_at(b,b.cx-4.5,b.cy,TOTAL+0.7)
chimney_at(b,b.cx+4.5,b.cy,TOTAL+0.7)
finish(b,EAVE,TOTAL,['SUBSTITUTE OR-SHPO: Colonial Revival 2st wood lap siding bell-cast hip wide eaves, symmetrical S facade broken-pediment door, bay windows S/W, shutters, 2 red brick chimneys, rear additions; photos in nomination','Queue footprint 225m2 height 6.7 floors 2 score 100.0 front edge 9'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=[{'kind':'substituteNominationTextPhotos','source':'Oregon SHPO Heritage Data (NPS PDF returned placeholder, not digitized)','url':'https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100009462.pdf','cache':'conflation/oregon/cache/100009462-Text-substitute-OR-SHPO.pdf'},{'kind':'nrhpAsset','url':record(REF)['nrhpUrl']}],held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
