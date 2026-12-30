# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'9581caa0-c79d-44c5-9fa6-47e683982335','version':2,
  'outline':[[-122.6042182,45.3574127],[-122.6041394,45.3574924],[-122.6043217,45.3575816],[-122.6043874,45.3575148],[-122.6043418,45.3574926],[-122.604355,45.35748],[-122.6042182,45.3574127]]},
]
footprints.use(FOOTPRINTS, name='Cross, Harvey, House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="79002043";AZ=118
# Text+photos: c1885-90 Italianate L-plan east, gable boxed eaves triangle
# brackets, shiplap quoins, segmental windows, polygonal bay, 1915 two-story
# wrap veranda tapered columns, south brick chimney, rear room.
b=B(REF,wall=(0.88,0.82,0.69),roof=(0.40,0.37,0.33),trim=(0.96,0.93,0.86),accent=(0.50,0.40,0.29))
b.colors.update({"glass":(0.32,0.40,0.44),"conc":(0.68,0.64,0.56)})
t=T(b,1.5,1.45,0)
t.walls(0,2.5,14,10,1.0,mat="conc");t.walls(0,2.5,14,10,7.6,1.0,mat="wall")
t.gable(0,2.5,14,10,7.6,10.8,axis="u",over=0.65)
t.walls(-3,-4.5,8,5,6.8,mat="wall");t.gable(-3,-4.5,8,5,6.8,9.4,axis="v",over=0.5)
for cx,cy in [(-7,-2.5),(7,-2.5),(-7,7.5),(7,7.5)]:
 for k in range(6):t.box(cx,cy,1.3+k*1.1,1.85+k*1.1,0.6,0.6,"trim")
# two-story wrap veranda east+south-east
for lvl,z in [(0,4.15),(1,7.35)]:
 t.slab(8.65,1.5,3.3,13.5,z,mat="roof",thick=0.2)
 t.slab(3.5,-4.0,13.5,3.0,z,mat="roof",thick=0.2)
for y in (-4.5,-1,2.5,6,8):t.box(10.15,y,1.0,7.25,0.36,0.36,"trim")
for x in (-2,2,6,9.5):t.box(x,-5.35,1.0,7.25,0.36,0.36,"trim")
t.box(10.15,1.5,4.35,5.15,0.13,12.5,"trim");t.box(3.5,-5.35,4.35,5.15,12.5,0.13,"trim")
t.panel(7,4.8,1,0,1.0,3.9,w=1.4,arch=True,mat="door")
t.box(7.55,-0.5,1.0,7.3,1.35,4.4,"wall")
for h0 in (1.7,5.0):t.panel(8.25,-0.5,1,0,h0,h0+2.25,w=2.4,arch=True)
t.panel(7,4.8,1,0,5.0,7.25,w=1.2,arch=True)
for s in (1,-1):
 for x in (-4.5,0,4.5):t.panel(x,2.5+s*5,0,s,1.7,4.0,w=1.15,arch=True);t.panel(x,2.5+s*5,0,s,5.0,7.25,w=1.1,arch=True)
t.box(2,-2.85,0,10.4,1.25,0.8,"brick")
finish(b,7.6,10.8,["Text Sec.7 + photos: Italianate L gable brackets quoins segmental windows bay double veranda"],["Veranda balusters as rails","Render1->2 iteration in README.md"],az=AZ,height_note="Eave 7.6m ridge 10.8m; Overture 6.0m")
