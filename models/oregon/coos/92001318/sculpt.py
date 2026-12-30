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
 {'gersId':'ef12cdef-6ffb-4541-a152-d506d81f684d','version':1,
  'outline':[[-124.1881516,43.1757912],[-124.1884688,43.1757917],[-124.1884738,43.1756516],[-124.1881165,43.1756495],[-124.1881127,43.1757658],[-124.1881516,43.1757912]]},
]
footprints.use(FOOTPRINTS, name='Coquille City Hall')
from _oregon_helpers import T
from _oregon_finish import finish
REF="92001318";AZ=145
# Text+photos: 1912-13 American Renaissance brick 46x99, east 1st/west 2st,
# NE recessed entry masonry supports curved rails 8 risers, ogee frieze,
# bracketed cornice City Hall/1912, quoined corners, voussoir windows.
b=B(REF,wall=(0.62,0.38,0.29),roof=(0.40,0.37,0.34),trim=(0.90,0.85,0.74),accent=(0.50,0.40,0.30))
b.colors.update({"glass":(0.34,0.43,0.45),"conc":(0.72,0.68,0.60)})
t=T(b,-3.8,-2.1,0)
t.walls(5,0,20,14,1.15,mat="conc");t.walls(5,0,20,14,6.2,1.15,mat="wall")
t.walls(-10,0,10,14,1.15,mat="conc");t.walls(-10,0,10,14,9.4,1.15,mat="wall")
t.slab(5,0,19.2,13.2,6.5,mat="roof",thick=0.28);t.slab(-10,0,9.2,13.2,9.7,mat="roof",thick=0.28)
for h0,h1 in [(5.35,5.85),(8.55,9.05)]:
 t.box(0,7.18,h0,h1,30.5,0.42,"trim")
t.box(15.18,0,5.35,5.85,0.42,14.4,"trim")
for x in range(-14,15,2):t.box(x,7.35,5.85,6.25,0.42,0.5,"trim")
for cx,cy in [(-15,7),(15,7),(-15,-7),(15,-7)]:
 for k in range(6):t.box(cx,cy,1.4+k*1.25,2.0+k*1.25,0.7,0.7,"trim")
# NE recessed entry
t.box(13.4,7.65,1.15,6.2,4.6,1.5,"wall")
t.panel(13.4,8.42,0,1,1.15,4.85,w=2.0,arch=True,mat="door")
for k in range(5):t.slab(13.4,9.25+k*0.55,4.2,0.6,1.05-k*0.2,mat="conc")
for dx in (-2.25,2.25):t.box(13.4+dx,8.9,0.4,2.2,0.55,2.6,"conc")
for x in (-12,-8,-3,2,7):
 t.panel(x,7.0,0,1,2.0,5.0,w=1.45,arch=True)
 if x<-5:t.panel(x,7.0,0,1,6.55,8.9,w=1.35,arch=True)
for y in (-4,0,4):t.panel(15,y,1,0,2.0,5.0,w=1.4,arch=True)
t.panel(-15,0,-1,0,0.05,3.8,w=3.8,mat="door")
finish(b,9.4,9.7,["Text Sec.7 + photos: brick American Renaissance, NE recessed entry curved rails, bracket cornice, quoins"],["City Hall lettering omitted","Render1->2 iteration in README.md"],az=AZ,height_note="West 2st 9.4m east 1st 6.2m; queue height null")
