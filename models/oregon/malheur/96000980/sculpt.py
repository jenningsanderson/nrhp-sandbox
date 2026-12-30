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
 {'gersId':'cf4b3fca-150f-4278-839a-3674f11de340','version':2,
  'outline':[[-116.9938098,43.8763331],[-116.9940131,43.8763334],[-116.9940134,43.8762518],[-116.9938101,43.8762514],[-116.9938098,43.8763331]]},
]
footprints.use(FOOTPRINTS, name='Green Lantern Saloon')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='96000980'; AZ=95
# Green Lantern Saloon, Nyssa — bespoke manual sculpt, tranche17
# Evidence read/viewed: Green Lantern Saloon/blacksmith c1906 remodelled c1916, 1st 53x30ft concrete lower 9ft brick upper 10ft, height 19ft east facade 15.5ft west sloping built-up roof, east 3-bay wood storefront recessed central entry pipe columns I-beam sign panel corbeled brick cornice, stepped brick parapet north, additions west/south shiplap. Photos east storefront/sign panel, north stepped parapet
b=B(REF,wall=(0.52, 0.32, 0.26),roof=(0.36, 0.34, 0.32),trim=(0.86, 0.8, 0.68),accent=(0.3, 0.42, 0.52))
EAVE=5.8; TOTAL=5.8; FRONT=3  # front edge outward normal [1.0, -0.0], L=9.0m
b.walls(EAVE,mat='wall')
b.flat_roof(EAVE)
panels(b,0,4,0.35,3.45,w=1.70,arch=False,door_at=None)  # edge 0 L=16.3m floor0
panels(b,1,2,0.35,3.45,w=1.70,arch=False,door_at=None)  # edge 1 L=9.0m floor0
panels(b,2,4,0.35,3.45,w=1.70,arch=False,door_at=None)  # edge 2 L=16.3m floor0
panels(b,3,3,0.35,3.45,w=1.70,arch=False,door_at=1)  # edge 3 L=9.0m floor0
band(b,0.0,2.7,'stone',0.07)  # cast concrete lower nine feet
band(b,4.55,5.35,'trim',0.10)  # recessed sign panel band
band(b,5.35,5.8,'trim',0.14)  # corbeled brick cornice approx
b.porch(FRONT,width_frac=0.82,h=3.7,depth=0.8)  # storefront awning/I-beam approx
# Independent review fix (tranche17): stepped brick parapet and three-bay storefront were a flat slab; added stepped parapet blocks, storefront arches and roof cap.
cap(b,EAVE-0.1); arch_front(b,FRONT,t=0.22,w=2.0,h0=0.2,h1=3.9); arch_front(b,FRONT,t=0.5,w=2.0,h0=0.2,h1=3.9); arch_front(b,FRONT,t=0.78,w=2.0,h0=0.2,h1=3.9); a,c=b.edges()[FRONT]; n,L=b.outward(a,c)
for _t,_h in ((0.15,0.55),(0.5,1.0),(0.85,0.55)): b.box('wall',a[0]+(c[0]-a[0])*_t+n[0]*0.12,a[1]+(c[1]-a[1])*_t+n[1]*0.12,EAVE+0.25,EAVE+0.25+_h,L*0.3,0.35,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
finish(b,EAVE,TOTAL,['Green Lantern Saloon/blacksmith c1906 remodelled c1916, 1st 53x30ft concrete lower 9ft brick upper 10ft, height 19ft east facade 15.5ft west sloping built-up roof, east 3-bay wood storefront recessed central entry pipe columns I-beam sign panel corbeled brick cornice, stepped brick parapet north, additions west/south shiplap. Photos east storefront/sign panel, north stepped parapet', 'Queue footprint Nonem2 height None floors None score 76.3 front edge 3 extents 16.3x9.0m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
