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
 {'gersId':'2db8f08d-743e-48ae-b367-7b12670156a5','version':1,
  'outline':[[-122.6458761,45.5377954],[-122.6461001,45.5377951],[-122.6461001,45.5377774],[-122.6461311,45.5377774],[-122.6461309,45.5376913],[-122.6458759,45.5376916],[-122.6458761,45.5377954]]},
]
footprints.use(FOOTPRINTS, name='Chamberlain, George Earle, House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="91000815";AZ=28
# Text+photos: 1893 Colonial Revival 75x44x40ft south, cedar siding/shingle
# gables, 2st gambrel central, shed dormers south 3+2, east low hip wing,
# west sleeping porch, squared front, brick chimneys/foundation.
b=B(REF,wall=(0.84,0.78,0.66),roof=(0.40,0.40,0.42),trim=(0.95,0.92,0.85),accent=(0.48,0.38,0.28))
b.colors.update({"shingle":(0.66,0.56,0.42),"glass":(0.32,0.40,0.44),"brick":(0.58,0.38,0.30)})
t=T(b,0.7,-1.9,0)
t.walls(0,0,19,11,1.0,mat="brick");t.walls(0,0,19,11,6.8,1.0,mat="wall")
# gambrel approximated steep lower + shallow upper gables
t.gable(0,0,19,11.6,6.8,10.4,axis="u",over=0.55,gable_mat="wall")
t.gable(0,0,19,6.8,9.7,12.1,axis="u",over=0.35,gable_mat="shingle")
for x in (-5.5,0,5.5):
 t.box(x,-4.65,6.9,9.0,2.3,2.2,"wall");t.panel(x,-5.78,0,-1,7.25,8.75,w=1.5);t.slab(x,-4.65,2.7,2.6,9.25,mat="roof",thick=0.18)
for x in (-3,3):
 t.box(x,-3.1,9.8,11.4,1.8,1.8,"wall");t.panel(x,-4.02,0,-1,10.05,11.2,w=1.15)
# east hip wing + west sleeping porch
t.walls(10.8,-1,4.5,8,4.2,mat="wall");t.hip(10.8,-1,4.5,8,4.2,5.8,over=0.45)
t.walls(-10.8,0,4.2,9,6.6,mat="wall");t.hip(-10.8,0,4.2,9,6.6,8.2,over=0.4)
for y in (-2.8,0,2.8):t.panel(-12.92,y,-1,0,4.5,6.35,w=1.5)
t.panel(0,-5.5,0,-1,1.0,3.9,w=1.45,mat="door")
for fl,h0 in [(0,1.7),(1,4.65)]:
 for x in (-7.5,-4,4,7.5):t.panel(x,-5.5,0,-1,h0,h0+2.15,w=1.25)
 for x in (-7,-3.5,0,3.5,7):t.panel(x,5.5,0,1,h0,h0+2.15,w=1.2)
for x in (-5,5):t.box(x,0,10.8,13.3,0.85,0.85,"brick")
finish(b,6.8,13.3,["Text Sec.7 + photos: Colonial Revival gambrel, south shed dormers, east hip wing, west sleeping porch, cedar/shingle"],["Gambrel as two-pitch gables; porch history simplified","Render1->2 iteration in README.md"],az=AZ,height_note="40ft total approx 12.2m; Overture 11.9m")
