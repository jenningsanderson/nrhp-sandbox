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
 {'gersId':'5b26d15d-5c9f-4cea-9599-3ec389e83b8f','version':1,
  'outline':[[-122.704981,45.529721],[-122.704979,45.5297669],[-122.704983,45.5297722],[-122.7050428,45.5297792],[-122.7051308,45.5297721],[-122.7051303,45.5297586],[-122.7051475,45.5297583],[-122.7051482,45.5297758],[-122.7052709,45.5297721],[-122.7052676,45.5296885],[-122.7051699,45.5296918],[-122.705173,45.5296229],[-122.7050867,45.5296246],[-122.7050855,45.5295936],[-122.7049973,45.5295953],[-122.7049985,45.5296263],[-122.7049784,45.5296523],[-122.7049795,45.5296819],[-122.7049661,45.5296835],[-122.7049638,45.5297213],[-122.704981,45.529721]]},
]
footprints.use(FOOTPRINTS, name='Burke-Clark House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='82003742'; AZ=95
# Burke-Clark House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Colonial Revival Dutch gambrel 1908 Doyle, 2st+basement+attic ridge N-S east principal, brick 1st/shingles upper, east 3 unequal bays recessed entry, Chicago windows north, polygonal bay south, flared gambrel pierced 2nd wall 3 dormers pediment/lunette, veranda east/south brick balusters, garage/squash west 1917, sawtooth gambrel south. Photos east dormers/bays, north/south gambrel
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.42, 0.39, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=4.6; TOTAL=10.4; FRONT=0  # front edge outward normal [1.0, -0.03], L=5.1m
b.walls(1.2,mat='stone')  # raised basement/foundation band per nomination/photo
b.walls(EAVE,mat='wall')
gable_prism(b,-3.50,-2.14,19.06,16.37,EAVE,7.79,axis='x',over=0.4,yaw=-3.099)  # gambrel lower slope
gable_prism(b,-3.50,-2.14,19.06,9.49,7.79,TOTAL,axis='x',over=0.15,yaw=-3.099)  # gambrel upper slope
panels(b,0,1,2.05,3.55,w=1.00,arch=False,door_at=0)  # edge 0 L=5.1m floor0
panels(b,0,1,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 0 L=5.1m floor1
panels(b,2,1,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 2 L=4.7m floor0
panels(b,2,1,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 2 L=4.7m floor1
panels(b,3,2,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 3 L=6.9m floor0
panels(b,3,2,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 3 L=6.9m floor1
panels(b,7,3,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 7 L=9.6m floor0
panels(b,7,3,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 7 L=9.6m floor1
panels(b,8,3,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 8 L=9.2m floor0
panels(b,8,3,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 8 L=9.2m floor1
panels(b,9,2,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 9 L=7.6m floor0
panels(b,9,2,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 9 L=7.6m floor1
panels(b,10,2,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 10 L=7.6m floor0
panels(b,10,2,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 10 L=7.6m floor1
panels(b,11,2,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 11 L=6.7m floor0
panels(b,11,2,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 11 L=6.7m floor1
panels(b,12,1,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 12 L=3.4m floor0
panels(b,12,1,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 12 L=3.4m floor1
panels(b,13,2,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 13 L=6.9m floor0
panels(b,13,2,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 13 L=6.9m floor1
panels(b,14,1,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 14 L=3.4m floor0
panels(b,14,1,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 14 L=3.4m floor1
panels(b,15,1,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 15 L=3.3m floor0
panels(b,15,1,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 15 L=3.3m floor1
panels(b,16,1,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 16 L=3.3m floor0
panels(b,16,1,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 16 L=3.3m floor1
panels(b,18,1,2.05,3.55,w=1.00,arch=False,door_at=None)  # edge 18 L=4.2m floor0
panels(b,18,1,3.75,4.25,w=1.00,arch=False,door_at=None)  # edge 18 L=4.2m floor1
band(b,4.3,4.6,'trim',0.12)  # brick/shingle break flared gambrel base
b.porch(FRONT,width_frac=0.3,h=3.6,depth=1.7)  # entrance pediment porch approx
dormer(b,b.cx+4.6,b.cy+4.0,7.6,w=1.6,d=1.4,h=1.6,yaw=-1.57); dormer(b,b.cx+4.6,b.cy,7.6,w=1.6,d=1.4,h=1.6,yaw=-1.57); dormer(b,b.cx+4.6,b.cy-4.0,7.6,w=1.6,d=1.4,h=1.6,yaw=-1.57)  # 3 east dormers
b.chimney(-2,3,11.4)
# Independent review fix (tranche17): east veranda and polygonal south bay were missing from the gambrel mass; added columned veranda and bay, dormers retained.
porch_cols(b,FRONT,width_frac=0.9,h=3.6,depth=1.9,ncols=3); bay(b,FRONT,t=0.85,w=2.6,depth=0.9,h0=0.3,h1=4.4)
finish(b,EAVE,TOTAL,['Colonial Revival Dutch gambrel 1908 Doyle, 2st+basement+attic ridge N-S east principal, brick 1st/shingles upper, east 3 unequal bays recessed entry, Chicago windows north, polygonal bay south, flared gambrel pierced 2nd wall 3 dormers pediment/lunette, veranda east/south brick balusters, garage/squash west 1917, sawtooth gambrel south. Photos east dormers/bays, north/south gambrel', 'Queue footprint 346m2 height 8.5 floors 3 score 76.9 front edge 0 extents 19.1x16.4m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
