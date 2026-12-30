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
 {'gersId':'23c3805c-dfb7-419f-ab1f-d53c2b847377','version':2,
  'outline':[[-123.0891435,44.0420992],[-123.0891469,44.0419662],[-123.0890262,44.0419646],[-123.0890246,44.0420255],[-123.0890059,44.0420252],[-123.089004,44.0420973],[-123.0891435,44.0420992]]},
]
footprints.use(FOOTPRINTS, name='Christian--Patterson Rental Property')
from _oregon_helpers import T
from _oregon_finish import finish
REF="91001567";AZ=185
# Text+photos: Italianate 2st hip square 22ft + wings to 52x42, shiplap,
# paired bracket cornice, north bay+door architraves, enclosed porch east,
# rear hip wing south, shed west, frieze/water table.
b=B(REF,wall=(0.88,0.83,0.71),roof=(0.40,0.37,0.33),trim=(0.96,0.93,0.86),accent=(0.50,0.40,0.29))
b.colors.update({"glass":(0.32,0.40,0.44),"conc":(0.68,0.65,0.58)})
t=T(b,-0.4,-0.8,0)
t.walls(-2,2.5,7,7,7.0,mat="wall");t.hip(-2,2.5,7,7,7.0,9.4,over=0.65)
for x in range(-52,13,8):
 t.box(x/10,6.18,6.45,6.9,0.28,0.34,"trim");t.box(x/10,-1.18,6.45,6.9,0.28,0.34,"trim")
# east enclosed porch/wing, south rear, west shed
t.walls(3.6,3.2,4.4,5.6,3.7,mat="wall");t.hip(3.6,3.2,4.4,5.6,3.7,5.2,over=0.4)
t.walls(0.5,-4.2,10,5.2,3.8,mat="wall");t.hip(0.5,-4.2,10,5.2,3.8,5.6,over=0.45)
t.walls(-6.2,-2.5,2.2,5,3.2,mat="wall");t.slab(-6.2,-2.5,2.7,5.5,3.55,mat="roof",thick=0.18)
# north bay + door
t.box(-3.6,6.55,0.5,4.15,3.2,1.25,"wall");t.slab(-3.6,6.6,3.7,1.7,4.45,mat="roof",thick=0.2)
t.panel(-3.6,7.2,0,1,1.15,3.75,w=2.0)
t.panel(-0.2,6.0,0,1,0.35,3.7,w=1.25,mat="door")
for x in (-4.2,-0.2):t.panel(x,6.0,0,1,4.75,6.65,w=1.1)
t.panel(3.6,6.0,0,1,1.15,3.25,w=2.0);t.panel(5.8,3.2,1,0,1.15,3.25,w=1.4)
for y in (0.5,4.5):t.panel(-5.5,y,-1,0,1.2,3.6,w=1.1);t.panel(-5.5,y,-1,0,4.75,6.65,w=1.05)
for x in (-3,2):t.panel(x,-1.0,0,-1,4.75,6.65,w=1.1)
finish(b,7.0,9.4,["Text Sec.7 + photos: Italianate hip square, bracket cornice, north bay, enclosed porch and wings"],["Addition volumes simplified","Render1->2 iteration in README.md"],az=AZ,height_note="Main eave 7m hip 9.4m; Overture 3.63m wing-like")
