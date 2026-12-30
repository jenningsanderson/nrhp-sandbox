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
 {'gersId':'2fdf0d75-3029-419f-849a-22ed88a6a0b8','version':3,
  'outline':[[-122.7106914,42.1930202],[-122.710691,42.1929229],[-122.7104925,42.1929233],[-122.7104927,42.1929829],[-122.7104552,42.192983],[-122.7104554,42.1930386],[-122.7105117,42.1930385],[-122.7105119,42.1930683],[-122.710587,42.1930682],[-122.7105868,42.1930205],[-122.7106914,42.1930202]]},
]
footprints.use(FOOTPRINTS, name='Carter, H. B., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='77001101'; AZ=95
# Carter, H. B., House, Ashland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Queen Anne/Stick 1888, 2.5st raised basement irregular plan, 3-bay L entrance facade east to Gresham, 2st gable-roofed polygonal bay leaded glass sunburst/diagonal stick spandrels fishscale gable casement pent roof brackets, drop siding corner boards 1/1 sash, recessed balconied porch lattice basement Queen Anne posts fishscale railing double doors transom, eyebrow dormer. Photos east bay detail sunburst/fishscale, west rear
b=B(REF,wall=(0.8, 0.72, 0.6),roof=(0.38, 0.34, 0.3),trim=(0.93, 0.89, 0.8),accent=(0.25, 0.3, 0.28))
EAVE=6.6; TOTAL=10.4; FRONT=2  # front edge outward normal [1.0, 0.0], L=6.6m
b.walls(1.0,mat='stone')  # raised basement/foundation band per nomination/photo
b.walls(EAVE,mat='wall')
gable_prism(b,-1.04,-1.35,15.58,12.83,EAVE,TOTAL,axis='x',over=0.4,yaw=0.003)  # ridge yaw 0deg, footprint extents 19.5x16.0m
panels(b,0,3,1.85,3.65,w=1.00,arch=False,door_at=None)  # edge 0 L=10.8m floor0
panels(b,0,3,5.35,7.15,w=1.00,arch=False,door_at=None)  # edge 0 L=10.8m floor1
panels(b,1,5,1.85,3.65,w=1.00,arch=False,door_at=None)  # edge 1 L=16.4m floor0
panels(b,1,5,5.35,7.15,w=1.00,arch=False,door_at=None)  # edge 1 L=16.4m floor1
panels(b,2,2,1.85,3.65,w=1.00,arch=False,door_at=1)  # edge 2 L=6.6m floor0
panels(b,2,2,5.35,7.15,w=1.00,arch=False,door_at=None)  # edge 2 L=6.6m floor1
panels(b,3,1,1.85,3.65,w=1.00,arch=False,door_at=None)  # edge 3 L=3.1m floor0
panels(b,3,1,5.35,7.15,w=1.00,arch=False,door_at=None)  # edge 3 L=3.1m floor1
panels(b,4,2,1.85,3.65,w=1.00,arch=False,door_at=None)  # edge 4 L=6.1m floor0
panels(b,4,2,5.35,7.15,w=1.00,arch=False,door_at=None)  # edge 4 L=6.1m floor1
panels(b,5,1,1.85,3.65,w=1.00,arch=False,door_at=None)  # edge 5 L=4.6m floor0
panels(b,5,1,5.35,7.15,w=1.00,arch=False,door_at=None)  # edge 5 L=4.6m floor1
panels(b,6,1,1.85,3.65,w=1.00,arch=False,door_at=None)  # edge 6 L=3.3m floor0
panels(b,6,1,5.35,7.15,w=1.00,arch=False,door_at=None)  # edge 6 L=3.3m floor1
panels(b,7,2,1.85,3.65,w=1.00,arch=False,door_at=None)  # edge 7 L=6.2m floor0
panels(b,7,2,5.35,7.15,w=1.00,arch=False,door_at=None)  # edge 7 L=6.2m floor1
panels(b,8,2,1.85,3.65,w=1.00,arch=False,door_at=None)  # edge 8 L=5.3m floor0
panels(b,8,2,5.35,7.15,w=1.00,arch=False,door_at=None)  # edge 8 L=5.3m floor1
panels(b,9,3,1.85,3.65,w=1.00,arch=False,door_at=None)  # edge 9 L=8.6m floor0
panels(b,9,3,5.35,7.15,w=1.00,arch=False,door_at=None)  # edge 9 L=8.6m floor1
band(b,3.9,4.25,'trim',0.10)  # Stick spandrel band
b.porch(FRONT,width_frac=0.55,h=3.6,depth=2.0)  # balconied entrance porch
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); prism(b,a[0]+(c[0]-a[0])*0.25+n[0]*0.8,a[1]+(c[1]-a[1])*0.25+n[1]*0.8,1.9,0,7.2,mat='wall',n=6)  # 2st polygonal east bay
dormer(b,b.cx+3.8,b.cy,7.4,w=1.6,d=1.3,h=1.2,yaw=-1.57)  # eyebrow dormer approx
# Independent review fix (tranche17): balconied entrance porch and two-story polygonal bay were a slab/prism; added two-level columned porch and bay cap/gablet.
porch_cols(b,FRONT,width_frac=0.55,h=3.6,depth=2.0,ncols=3); porch_cols(b,FRONT,width_frac=0.55,h=6.4,depth=1.8,ncols=3); gablet(b,FRONT,t=0.25,w=2.6,h0=6.4,h=10.0)
finish(b,EAVE,TOTAL,['Queen Anne/Stick 1888, 2.5st raised basement irregular plan, 3-bay L entrance facade east to Gresham, 2st gable-roofed polygonal bay leaded glass sunburst/diagonal stick spandrels fishscale gable casement pent roof brackets, drop siding corner boards 1/1 sash, recessed balconied porch lattice basement Queen Anne posts fishscale railing double doors transom, eyebrow dormer. Photos east bay detail sunburst/fishscale, west rear', 'Queue footprint Nonem2 height None floors None score 76.5 front edge 2 extents 19.5x16.0m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
