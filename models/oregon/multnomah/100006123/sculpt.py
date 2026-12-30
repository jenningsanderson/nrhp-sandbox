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
 {'gersId':'f34a2de9-6d1b-4096-91d2-ccc9c2de86b2','version':1,
  'outline':[[-122.60527,45.5170844],[-122.6052701,45.5171256],[-122.6053188,45.5171257],[-122.6053183,45.517112],[-122.6053865,45.5171118],[-122.6053869,45.5170413],[-122.6054245,45.5170417],[-122.6054253,45.5169839],[-122.6053849,45.5169836],[-122.6053851,45.5169503],[-122.6051944,45.5169497],[-122.6051941,45.516982],[-122.6051829,45.5169822],[-122.6051829,45.5170624],[-122.6051941,45.5170632],[-122.6051948,45.5170838],[-122.60527,45.5170844]]},
]
footprints.use(FOOTPRINTS, name='Cook, Jacob H. and Etna M., House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="100006123";AZ=28
# SUBSTITUTE ARCIFORM description: 1892-93 Victorian remodelled 1909
# Neoclassical, massive Tuscan portico, full-width porch + 2nd balcony,
# smaller 3rd balcony, 3 floors/7 bedrooms. Footprint-rooted mass.
b=B(REF,wall=(0.88,0.83,0.71),roof=(0.40,0.37,0.33),trim=(0.97,0.94,0.88),accent=(0.50,0.40,0.29))
b.colors.update({"glass":(0.32,0.41,0.44),"stone":(0.68,0.64,0.56)})
t=T(b,-0.8,-0.8,0)
t.walls(0,0,16.5,14.5,1.0,mat="stone");t.walls(0,0,16.5,14.5,9.6,1.0,mat="wall")
t.hip(0,0,16.5,14.5,9.6,13.0,over=0.75)
t.box(0,-3.5,9.2,11.2,6.8,7.5,"wall");t.gable(0,-3.5,6.8,7.5,11.2,13.2,axis="v",over=0.55)
# full porch + massive portico south
t.slab(0,-9.3,17.5,4.2,1.05,mat="stone");t.slab(0,-9.3,17.9,4.6,4.55,mat="roof",thick=0.25)
t.slab(0,-9.3,17.5,4.2,4.75,mat="trim",thick=0.18)
for x in (-8,-5.3,-2.7,0,2.7,5.3,8):t.box(x,-11.25,1.05,4.45,0.42,0.42,"trim")
for x in (-3.6,-1.2,1.2,3.6):t.box(x,-11.25,4.75,9.35,0.52,0.52,"trim")
t.gable(0,-10.2,9.5,3.2,9.35,11.15,axis="v",over=0.4,gable_mat="trim")
t.box(0,-11.45,5.55,6.35,16.8,0.14,"trim")
t.slab(0,-8.6,6.5,2.6,8.05,mat="trim",thick=0.18)
t.panel(0,-7.25,0,-1,1.05,4.25,w=1.6,mat="door")
for fl,h0 in [(0,1.7),(1,5.15),(2,8.15)]:
 for x in (-6.5,-3.5,3.5,6.5):
  if fl<2:t.panel(x,-7.25,0,-1,h0,h0+2.35,w=1.25)
 for x in (-6,-2,2,6):t.panel(x,7.25,0,1,h0,h0+2.1,w=1.15)
 for y in (-4,0,4):
  t.panel(8.25,y,1,0,h0,h0+2.1,w=1.15);t.panel(-8.25,y,-1,0,h0,h0+2.1,w=1.15)
t.box(5,2,11.4,14.6,0.9,0.9,"brick")
finish(b,9.6,14.6,["SUBSTITUTE ARCIFORM: Neoclassical remodel, Tuscan portico, full porch, 2nd/3rd balconies"],["Nomination not digitized; roof/side detail inferred from massing","Render1->2 iteration in README.md"],az=AZ,height_note="3 floors eave 9.6m; Overture 11.7m")
