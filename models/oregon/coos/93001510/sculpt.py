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
 {'gersId':'6f07c7ae-c44c-40c9-86c6-46be860a5db0','version':1,
  'outline':[[-124.2274621,43.381735],[-124.2275842,43.3817343],[-124.2275821,43.3815332],[-124.22746,43.3815339],[-124.2274621,43.381735]]},
]
footprints.use(FOOTPRINTS, name='Seelig--Byler House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93001510'; AZ=45
# Seelig--Byler House, Coos Bay - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Craftsman bungalow 2st painted shingle, gable roof gable dormer W+shed dormer E, east full-width glass porch 4 columns, deep overhangs; photos portraits/historic house+shingle detail
# Footprint rooted: queue area 221m2 height None floors None score 75.3 front edge 3 (normal 0deg) GERS 6f07c7ae-c44c-40c9-86c6-46be860a5db0
# HELD: Footprint 221m2 plain 22.2x9.9m rectangle merges house with west 1950s garage/shop/porte-cochere described in nomination, needs rematch
b=B(REF,wall=(0.7, 0.62, 0.5),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.4; TOTAL=9.2; FRONT=3
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.97,-2.23,21.34,9.48,EAVE,TOTAL,axis='x',over=0.38,yaw=-1.563)  # gable ridge -90deg
panels(b,0,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=9.9m floor0
panels(b,0,3,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=9.9m floor1
panels(b,1,6,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=22.2m floor0
panels(b,1,6,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=22.2m floor1
panels(b,2,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=9.9m floor0
panels(b,2,3,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=9.9m floor1
panels(b,3,6,0.85,2.55,w=1.05,arch=False,door_at=3,doors=None)  # edge 3 L=22.2m floor0
panels(b,3,6,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=22.2m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.33,-1.1); dormer(b,_x,_y,6.75,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.67,-1.1); dormer(b,_x,_y,6.75,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
# Independent review (tranche18, separate agent, did not sculpt): held: full-width glass porch missing; columned glass porch added, merged-garage hold retained
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.62,h=3.2,depth=2.45,ncols=7); panels(b,FRONT,7,0.7,2.7,w=1.5,arch=False,door_at=3)

finish(b,EAVE,TOTAL,['Craftsman bungalow 2st painted shingle, gable roof gable dormer W+shed dormer E, east full-width glass porch 4 columns, deep overhangs; photos portraits/historic house+shingle detail','Queue footprint 221m2 height None floors None score 75.3 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=True,held_reason='Footprint 221m2 plain 22.2x9.9m rectangle merges house with west 1950s garage/shop/porte-cochere described in nomination, needs rematch',mismatch='footprint-merged-garage-shop',az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height None')
