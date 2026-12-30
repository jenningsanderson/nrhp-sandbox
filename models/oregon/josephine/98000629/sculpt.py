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
 {'gersId':'ba21c7cc-df61-4ae1-9368-302047babcc0','version':2,
  'outline':[[-123.3202776,42.4464409],[-123.3203173,42.4464477],[-123.3203498,42.4463444],[-123.3202898,42.4463341],[-123.3202937,42.4463217],[-123.3202504,42.4463142],[-123.320201,42.4464713],[-123.3202646,42.4464822],[-123.3202776,42.4464409]]},
]
footprints.use(FOOTPRINTS, name='Dimmick-Judson House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='98000629'; AZ=95
# Dimmick-Judson House, Grants Pass — bespoke manual sculpt, tranche17
# Evidence read/viewed: Vernacular Gothic farmhouse c1865 block-and-wing T, 2st side-gabled main 18x25ft brick single-wythe veneer running bond red-orange, 17ft ell plywood, south+east porch entrances, polygonal bay east end, galvanized sheet metal roofs boxed cornice, central brick chimney. Photos east front brick gable/porch, south brick wall segmental arches, west rear
b=B(REF,wall=(0.6, 0.38, 0.3),roof=(0.62, 0.64, 0.65),trim=(0.9, 0.85, 0.76),accent=(0.25, 0.3, 0.28))
EAVE=5.6; TOTAL=8.6; FRONT=5  # front edge outward normal [0.97, -0.23], L=17.8m
b.walls(EAVE,mat='wall')
gable_prism(b,0.24,0.22,14.98,7.32,EAVE,TOTAL,axis='x',over=0.4,yaw=1.341)  # ridge yaw 77deg, footprint extents 17.8x8.7m
panels(b,0,1,0.85,2.55,w=1.00,arch=True,door_at=None)  # edge 0 L=3.3m floor0
panels(b,0,1,4.35,6.05,w=1.00,arch=True,door_at=None)  # edge 0 L=3.3m floor1
panels(b,1,3,0.85,2.55,w=1.00,arch=True,door_at=None)  # edge 1 L=11.7m floor0
panels(b,1,3,4.35,6.05,w=1.00,arch=True,door_at=None)  # edge 1 L=11.7m floor1
panels(b,2,1,0.85,2.55,w=1.00,arch=True,door_at=None)  # edge 2 L=5.1m floor0
panels(b,2,1,4.35,6.05,w=1.00,arch=True,door_at=None)  # edge 2 L=5.1m floor1
panels(b,4,1,0.85,2.55,w=1.00,arch=True,door_at=None)  # edge 4 L=3.7m floor0
panels(b,4,1,4.35,6.05,w=1.00,arch=True,door_at=None)  # edge 4 L=3.7m floor1
panels(b,5,5,0.85,2.55,w=1.00,arch=True,door_at=2)  # edge 5 L=17.8m floor0
panels(b,5,5,4.35,6.05,w=1.00,arch=True,door_at=None)  # edge 5 L=17.8m floor1
panels(b,6,2,0.85,2.55,w=1.00,arch=True,door_at=None)  # edge 6 L=5.4m floor0
panels(b,6,2,4.35,6.05,w=1.00,arch=True,door_at=None)  # edge 6 L=5.4m floor1
panels(b,7,1,0.85,2.55,w=1.00,arch=True,door_at=None)  # edge 7 L=4.7m floor0
panels(b,7,1,4.35,6.05,w=1.00,arch=True,door_at=None)  # edge 7 L=4.7m floor1
b.porch(FRONT,width_frac=0.55,h=3.2,depth=2.0)  # east/south porch approx
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); prism(b,a[0]+(c[0]-a[0])*0.72+n[0]*0.7,a[1]+(c[1]-a[1])*0.72+n[1]*0.7,1.6,0,4.8,mat='wall',n=6)  # polygonal east bay
b.chimney(0,0,9.4)  # central brick chimney
# Independent review fix (tranche17): east/south porch and polygonal bay were a slab/prism; added columned porch and bay cap.
porch_cols(b,FRONT,width_frac=0.55,h=3.2,depth=2.0,ncols=4); a,c=b.edges()[FRONT]; n,L=b.outward(a,c); cone(b,a[0]+(c[0]-a[0])*0.72+n[0]*0.7,a[1]+(c[1]-a[1])*0.72+n[1]*0.7,1.9,4.8,5.9,n=6)
finish(b,EAVE,TOTAL,['Vernacular Gothic farmhouse c1865 block-and-wing T, 2st side-gabled main 18x25ft brick single-wythe veneer running bond red-orange, 17ft ell plywood, south+east porch entrances, polygonal bay east end, galvanized sheet metal roofs boxed cornice, central brick chimney. Photos east front brick gable/porch, south brick wall segmental arches, west rear', 'Queue footprint Nonem2 height None floors None score 76.4 front edge 5 extents 17.8x8.7m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
