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
 {'gersId':'e852bdf1-eca1-40c3-bf4f-f071565afc99','version':3,
  'outline':[[-123.1143398,44.0486884],[-123.1143398,44.0487054],[-123.1144168,44.0487054],[-123.1144168,44.0486995],[-123.1144398,44.0486995],[-123.1144397,44.0486418],[-123.1144471,44.0486417],[-123.114447,44.0485823],[-123.1143891,44.0485824],[-123.1143891,44.048572],[-123.1143304,44.0485721],[-123.1143304,44.0485811],[-123.114261,44.0485813],[-123.1142612,44.0486282],[-123.1142843,44.0486281],[-123.1142844,44.048667],[-123.1142722,44.048673],[-123.1142945,44.0486964],[-123.1143105,44.0486884],[-123.1143398,44.0486884]]},
]
footprints.use(FOOTPRINTS, name='Chambers, Frank L. and Ida H., House')
from _oregon_helpers import T
from _oregon_tranche1_helpers import cone,prism
from _oregon_finish import finish
REF="87001537";AZ=35
# Text+photos: 1891 Victorian cottage, off-white/dark green, squat vertical
# emphasis, gables/turret/porch balustrade/cresting in photos, cast-stone
# foundation after move c1921, skirt originally vertical board.
b=B(REF,wall=(0.92,0.89,0.80),roof=(0.36,0.34,0.31),trim=(0.20,0.34,0.26),accent=(0.42,0.32,0.24))
b.colors.update({"glass":(0.32,0.40,0.44),"stone":(0.68,0.64,0.56),"shingle":(0.62,0.52,0.40)})
t=T(b,-0.1,-0.8,0)
t.walls(0,0,12.5,11,0.9,mat="stone");t.walls(0,0,12.5,11,5.9,0.9,mat="wall")
t.gable(0,0,12.5,11,5.9,9.3,axis="u",over=0.65,gable_mat="shingle")
t.box(-2.5,-1,5.4,7.6,5.8,9,"shingle");t.gable(-2.5,-1,5.8,9,7.6,9.9,axis="v",over=0.55,gable_mat="shingle")
p=t.pt(5.6,-4.6);prism(b,p[0],p[1],2.0,0.9,8.4,mat="wall",n=10);cone(b,p[0],p[1],2.4,8.4,11.4,mat="roof",n=10)
for h0 in (1.6,4.4,7.0):t.panel(7.55,-4.6,1,0,h0,h0+1.9,w=0.95);t.panel(5.6,-6.55,0,-1,h0,h0+1.9,w=0.95)
# front porch south
t.slab(-1,-7.0,11,3.0,0.95,mat="stone");t.slab(-1,-7.0,11.5,3.5,4.05,mat="roof",thick=0.2)
for x in (-6,-3.5,-1,1.5,4):t.box(x,-8.55,0.95,3.95,0.26,0.26,"trim")
t.box(-1,-8.55,1.15,2.0,0.12,10.5,"trim")
t.panel(-1,-5.5,0,-1,0.95,3.8,w=1.3,mat="door")
for x in (-4.8,2.8):
 t.panel(x,-5.5,0,-1,1.55,3.7,w=1.35);t.panel(x,-5.5,0,-1,4.45,5.7,w=1.15)
for s in (1,-1):
 for y in (-3,1,4):t.panel(s*6.25,y,s,0,1.55,3.7,w=1.1);t.panel(s*6.25,y,s,0,4.45,5.7,w=1.0)
t.box(2.5,1.5,8.6,11.2,0.75,0.75,"brick")
finish(b,5.9,11.4,["Text + photos: Victorian cottage off-white/dark-green, turret/gables/porch balustrade, cast-stone foundation"],["Cresting/eaves ornament simplified","Render1->2 iteration in README.md"],az=AZ,height_note="Eave 5.9m turret 11.4m; Overture 5.67m eave-like")
