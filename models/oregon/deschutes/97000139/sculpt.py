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
 {'gersId':'9128fbaa-6199-449f-86f6-a3f55d9eecc4','version':2,
  'outline':[[-121.1809171,44.2711821],[-121.18107,44.2711807],[-121.1810686,44.2710975],[-121.1809157,44.2710988],[-121.1809171,44.2711821]]},
]
footprints.use(FOOTPRINTS, name='Odem, Milton, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='97000139'; AZ=305
# Odem, Milton, House, Redmond — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 1st Streamlined Moderne 26x33ft spatter-dash stucco flat roof straight/stepped parapet, horizontal graduated bands, corner-turning window, asymmetrical facade; photo main facade
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.45, 0.43, 0.4),trim=(0.96, 0.94, 0.9),accent=(0.3, 0.45, 0.48))
EAVE=3.6; TOTAL=4.3; FRONT=1  # front edge compass 269deg L=9.2m vs nomination/photo front 270deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
# flat cap slab tested iteration2, removed: axis-aligned slab overhung rotated footprint; flat fan+parapet is correct geometry
panels(b,0,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=12.2m floor0
panels(b,1,3,0.90,2.55,w=1.05,arch=False,door_at=1)  # edge 1 L=9.2m floor0
panels(b,2,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=12.2m floor0
panels(b,3,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=9.2m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
b.box('glass',a[0]+n[0]*0.12,a[1]+n[1]*0.12,1.0,3.0,1.8,1.8,yaw=yaw)
# Independent review (separate agent, tranche7): parapet deck cap + graduated horizontal bands + corner window (S7 Streamlined Moderne)
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
band2(b,2.55,2.8,'accent',0.16)
band2(b,3.05,3.25,'accent',0.16)
finish(b,EAVE,TOTAL,['1st Streamlined Moderne 26x33ft spatter-dash stucco flat roof straight/stepped parapet, horizontal graduated bands, corner-turning window, asymmetrical facade; photo main facade','Queue footprint 113m2 height 3.5276432037353516 floors None score 118.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
