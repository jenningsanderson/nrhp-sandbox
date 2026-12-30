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
 {'gersId':'e072bf81-8067-4afb-9f11-ebed485c037c','version':3,
  'outline':[[-122.7115505,42.1941569],[-122.7115631,42.1941039],[-122.7114408,42.194088],[-122.7114086,42.1942239],[-122.7115517,42.1942425],[-122.7115714,42.1941596],[-122.7115505,42.1941569]]},
]
footprints.use(FOOTPRINTS, name='Beach, Baldwin, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='79002064'; AZ=170
# Beach, Baldwin, House, Ashland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Carpenter cottage 1884, 1.5st clapboard L plan 39x45ft daylight basement, channel siding, front gable frieze, west gable paired segmental sash tabernacle dentils eagle/keystone arch, north polygonal bay 3 segmental 4/4, porch. Photos front bay/porch, west gable ornament
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.4, 0.37, 0.34),trim=(0.95, 0.93, 0.89),accent=(0.25, 0.3, 0.28))
EAVE=4.8; TOTAL=7.8; FRONT=3  # front edge outward normal [0.17, 0.99], L=12.0m
b.walls(1.0,mat='stone')  # raised basement/foundation band per nomination/photo
b.walls(EAVE,mat='wall')
gable_prism(b,1.92,0.40,13.75,10.78,EAVE,TOTAL,axis='x',over=0.4,yaw=1.396)  # ridge yaw 80deg, footprint extents 15.3x12.0m
panels(b,0,2,1.85,3.75,w=1.00,arch=True,door_at=None)  # edge 0 L=6.0m floor0
panels(b,1,3,1.85,3.75,w=1.00,arch=True,door_at=None)  # edge 1 L=10.2m floor0
panels(b,2,5,1.85,3.75,w=1.00,arch=True,door_at=None)  # edge 2 L=15.3m floor0
panels(b,3,4,1.85,3.75,w=1.00,arch=True,door_at=2)  # edge 3 L=12.0m floor0
panels(b,4,3,1.85,3.75,w=1.00,arch=True,door_at=None)  # edge 4 L=9.3m floor0
b.porch(FRONT,width_frac=0.55,h=3.4,depth=2.0)  # front porch
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); prism(b,a[0]+(c[0]-a[0])*0.22+n[0]*0.7,a[1]+(c[1]-a[1])*0.22+n[1]*0.7,1.7,0,5.0,mat='wall',n=6)  # polygonal north bay
# Independent review fix (tranche17): front porch was a floating slab and polygonal bay unroofed; added columned porch, bay cap and west gablet.
porch_cols(b,FRONT,width_frac=0.55,h=3.4,depth=2.0,ncols=3); a,c=b.edges()[FRONT]; n,L=b.outward(a,c); cone(b,a[0]+(c[0]-a[0])*0.22+n[0]*0.7,a[1]+(c[1]-a[1])*0.22+n[1]*0.7,2.0,5.0,6.1,n=6); gablet(b,FRONT,t=0.72,w=2.2,h0=4.4,h=7.6)
finish(b,EAVE,TOTAL,['Carpenter cottage 1884, 1.5st clapboard L plan 39x45ft daylight basement, channel siding, front gable frieze, west gable paired segmental sash tabernacle dentils eagle/keystone arch, north polygonal bay 3 segmental 4/4, porch. Photos front bay/porch, west gable ornament', 'Queue footprint 173m2 height 6.066409587860107 floors None score 76.7 front edge 3 extents 15.3x12.0m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
