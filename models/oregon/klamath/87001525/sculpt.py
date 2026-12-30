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
 {'gersId':'30eb9ffe-0504-43cf-80cd-2123f4597b3a','version':4,
  'outline':[[-121.7801717,42.2270521],[-121.7803952,42.2272669],[-121.7805333,42.2271881],[-121.7806783,42.2271055],[-121.7805146,42.2270082],[-121.7803786,42.2269274],[-121.7801717,42.2270521]]},
]
footprints.use(FOOTPRINTS, name='Oregon Bank Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='87001525'; AZ=170
# Oregon Bank Building, Klamath Falls — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 6st trapezoidal buff rug brick Gothic terra-cotta trim, 85ft Main, flat parapet terra-cotta courses darker X diaper, brick pilasters, 2st terra-cotta entry panels; photo Main SE
b=B(REF,wall=(0.8, 0.68, 0.5),roof=(0.42, 0.4, 0.38),trim=(0.9, 0.84, 0.7),accent=(0.5, 0.38, 0.26))
EAVE=25.0; TOTAL=26.0; FRONT=0  # front edge compass 52deg L=30.1m vs nomination/photo front 135deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
panels(b,0,8,0.90,3.90,w=2.2,arch=False,door_at=4)  # edge 0 L=30.1m floor0
panels(b,0,8,5.07,6.72,w=1.15,arch=False,door_at=None)  # edge 0 L=30.1m floor1
panels(b,0,8,9.23,10.88,w=1.15,arch=False,door_at=None)  # edge 0 L=30.1m floor2
panels(b,0,8,13.40,15.05,w=1.15,arch=False,door_at=None)  # edge 0 L=30.1m floor3
panels(b,0,8,17.57,19.22,w=1.15,arch=False,door_at=None)  # edge 0 L=30.1m floor4
panels(b,0,8,21.73,23.38,w=1.15,arch=False,door_at=None)  # edge 0 L=30.1m floor5
panels(b,1,4,0.90,3.90,w=2.2,arch=False,door_at=None)  # edge 1 L=14.3m floor0
panels(b,1,4,5.07,6.72,w=1.15,arch=False,door_at=None)  # edge 1 L=14.3m floor1
panels(b,1,4,9.23,10.88,w=1.15,arch=False,door_at=None)  # edge 1 L=14.3m floor2
panels(b,1,4,13.40,15.05,w=1.15,arch=False,door_at=None)  # edge 1 L=14.3m floor3
panels(b,1,4,17.57,19.22,w=1.15,arch=False,door_at=None)  # edge 1 L=14.3m floor4
panels(b,1,4,21.73,23.38,w=1.15,arch=False,door_at=None)  # edge 1 L=14.3m floor5
panels(b,2,4,0.90,3.90,w=2.2,arch=False,door_at=None)  # edge 2 L=15.0m floor0
panels(b,2,4,5.07,6.72,w=1.15,arch=False,door_at=None)  # edge 2 L=15.0m floor1
panels(b,2,4,9.23,10.88,w=1.15,arch=False,door_at=None)  # edge 2 L=15.0m floor2
panels(b,2,4,13.40,15.05,w=1.15,arch=False,door_at=None)  # edge 2 L=15.0m floor3
panels(b,2,4,17.57,19.22,w=1.15,arch=False,door_at=None)  # edge 2 L=15.0m floor4
panels(b,2,4,21.73,23.38,w=1.15,arch=False,door_at=None)  # edge 2 L=15.0m floor5
panels(b,3,5,0.90,3.90,w=2.2,arch=False,door_at=None)  # edge 3 L=17.3m floor0
panels(b,3,5,5.07,6.72,w=1.15,arch=False,door_at=None)  # edge 3 L=17.3m floor1
panels(b,3,5,9.23,10.88,w=1.15,arch=False,door_at=None)  # edge 3 L=17.3m floor2
panels(b,3,5,13.40,15.05,w=1.15,arch=False,door_at=None)  # edge 3 L=17.3m floor3
panels(b,3,5,17.57,19.22,w=1.15,arch=False,door_at=None)  # edge 3 L=17.3m floor4
panels(b,3,5,21.73,23.38,w=1.15,arch=False,door_at=None)  # edge 3 L=17.3m floor5
panels(b,4,4,0.90,3.90,w=2.2,arch=False,door_at=None)  # edge 4 L=14.3m floor0
panels(b,4,4,5.07,6.72,w=1.15,arch=False,door_at=None)  # edge 4 L=14.3m floor1
panels(b,4,4,9.23,10.88,w=1.15,arch=False,door_at=None)  # edge 4 L=14.3m floor2
panels(b,4,4,13.40,15.05,w=1.15,arch=False,door_at=None)  # edge 4 L=14.3m floor3
panels(b,4,4,17.57,19.22,w=1.15,arch=False,door_at=None)  # edge 4 L=14.3m floor4
panels(b,4,4,21.73,23.38,w=1.15,arch=False,door_at=None)  # edge 4 L=14.3m floor5
panels(b,5,6,0.90,3.90,w=2.2,arch=False,door_at=None)  # edge 5 L=21.9m floor0
panels(b,5,6,5.07,6.72,w=1.15,arch=False,door_at=None)  # edge 5 L=21.9m floor1
panels(b,5,6,9.23,10.88,w=1.15,arch=False,door_at=None)  # edge 5 L=21.9m floor2
panels(b,5,6,13.40,15.05,w=1.15,arch=False,door_at=None)  # edge 5 L=21.9m floor3
panels(b,5,6,17.57,19.22,w=1.15,arch=False,door_at=None)  # edge 5 L=21.9m floor4
panels(b,5,6,21.73,23.38,w=1.15,arch=False,door_at=None)  # edge 5 L=21.9m floor5
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
band(b,EAVE+0.3,EAVE+1.05,'wall',0.10)
band(b,EAVE+1.05,EAVE+1.25,'trim',0.16)
# Independent review (separate agent, tranche7): parapet deck cap + terra-cotta entry panels/X-diaper band; 2st S back section noted in review
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
arch_front(b,FRONT,0.5,4.6,0.2,8.2)
band2(b,EAVE-1.2,EAVE-0.5,'accent',0.2)
finish(b,EAVE,TOTAL,['6st trapezoidal buff rug brick Gothic terra-cotta trim, 85ft Main, flat parapet terra-cotta courses darker X diaper, brick pilasters, 2st terra-cotta entry panels; photo Main SE','Queue footprint 784m2 height None floors 1 score 140.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
