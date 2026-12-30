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
 {'gersId':'fba88d48-aad2-4c52-a75f-eb35a0701a0b','version':1,
  'outline':[[-123.0393148,44.9315207],[-123.0394091,44.9313435],[-123.0392354,44.9312974],[-123.0392004,44.9313634],[-123.0391777,44.9313573],[-123.0391188,44.931468],[-123.0393148,44.9315207]]},
]
footprints.use(FOOTPRINTS, name='Bush, Asahel, House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="74001700";AZ=38
# Text+photo: 1877-78 Italianate Bush House, drop siding, bracketed gable
# roofs, elongated segmental windows, high basement, polygonal bay, veranda
# with long stair, 12 rooms. Footprint large mansion mass.
b=B(REF,wall=(0.86,0.80,0.68),roof=(0.36,0.33,0.30),trim=(0.96,0.93,0.86),accent=(0.48,0.38,0.28))
b.colors.update({"glass":(0.30,0.38,0.42),"stone":(0.66,0.62,0.55)})
b.walls(1.5,0,"stone");b.walls(8.2,1.5,"wall");b.gable_roof(8.2,11.8,axis=[1,0])
t=T(b,-0.8,0,0)
t.box(2,0,7.6,9.8,6,14,"wall");t.gable(2,0,6,14,9.8,12.2,axis="v",over=0.55)
for x in range(-10,11,2):t.box(x,-8.1,7.55,8.15,0.35,0.55,"trim")
# veranda south + stair
t.slab(0,-9.6,17,3.0,1.55,mat="stone");t.slab(0,-9.6,17.6,3.5,5.05,mat="roof",thick=0.2)
for x in (-8,-5.3,-2.7,0,2.7,5.3,8):t.box(x,-11.05,1.55,4.95,0.28,0.28,"trim")
for k in range(5):t.slab(0,-11.8-k*0.55,3.2,0.6,1.42-k*0.27,mat="stone")
t.panel(0,-8.0,0,-1,1.55,4.75,w=1.5,arch=True,mat="door")
for fl,h0 in [(0,2.2),(1,5.65)]:
 for x in (-7.5,-4.5,4.5,7.5):t.panel(x,-8.0,0,-1,h0,h0+2.35,w=1.1,arch=True)
 for x in (-7,-3.5,0,3.5,7):t.panel(x,8.0,0,1,h0,h0+2.35,w=1.1,arch=True)
# polygonal bay east
t.box(11.2,0,1.5,8.0,2.2,5.2,"wall")
for y in (-1.6,0,1.6):t.panel(12.32,y,1,0,2.2,4.6,w=1.05,arch=True);t.panel(12.32,y,1,0,5.65,7.9,w=1.05,arch=True)
t.hip(11.2,0,2.8,5.8,8.0,9.4,over=0.25)
for x in (-6,6):t.box(x,0,10.2,13.4,0.85,0.85,"brick")
finish(b,8.2,13.4,["Text + photo: Italianate drop siding, bracketed gables, segmental elongated windows, high basement, polygonal bay, veranda/long stair"],["Interior-rich nomination; exterior bay/veranda placement from photo/footprint","Render1->2 iteration in README.md"],az=AZ,height_note="Eave 8.2m ridge 13m; queue height null")
