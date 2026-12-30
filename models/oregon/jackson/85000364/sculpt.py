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
 {'gersId':'543f5e05-2239-41de-afcd-42fdcb2f1fc0','version':1,
  'outline':[[-122.7123807,42.1954603],[-122.7121833,42.1956667],[-122.7123689,42.1957642],[-122.7125619,42.1955517],[-122.7123807,42.1954603]]},
]
footprints.use(FOOTPRINTS, name="Citizen's Banking & Trust Co. Building")
from _oregon_helpers import T
from _oregon_finish import finish
REF="85000364";AZ=215
# Text+photos: 1910 Citizen's Bank/Payne blocks 62x90ft 2st buff brick,
# granite base, pilasters north 2 bays/west 4, band course, Corinthian
# capitals, modillion entablature, parapet panels, flat roof, storefronts.
b=B(REF,wall=(0.78,0.66,0.50),roof=(0.40,0.38,0.35),trim=(0.88,0.78,0.62),accent=(0.52,0.42,0.31))
b.colors.update({"glass":(0.34,0.43,0.46),"granite":(0.58,0.56,0.52)})
t=T(b,0.2,3.5,0)
t.walls(0,0,27.5,18.9,1.0,mat="granite");t.walls(0,0,27.5,18.9,8.8,1.0,mat="wall")
t.slab(0,0,26.5,17.9,9.05,mat="roof",thick=0.25)
for h0,h1 in [(4.35,4.75),(7.95,8.35),(8.55,9.25)]:
 t.box(0,9.62,h0,h1,28.0,0.38,"trim");t.box(-13.92,0,h0,h1,0.38,19.4,"trim")
for x in (-13.7,0,13.7):
 t.box(x,9.65,1.0,8.0,1.05,0.5,"wall");t.box(x,9.72,7.55,8.05,1.35,0.62,"trim")
for y in (-9.4,-4.7,0,4.7,9.4):
 t.box(-13.95,y,1.0,8.0,0.5,1.05,"wall");t.box(-14.02,y,7.55,8.05,0.62,1.35,"trim")
for x in (-9,-4.5,4.5,9):
 t.panel(x,9.45,0,1,5.25,7.75,w=1.7);t.panel(x,9.45,0,1,0.55,3.95,w=3.2)
for y in (-7,-2.35,2.35,7):
 t.panel(-13.75,y,-1,0,5.25,7.75,w=1.6);t.panel(-13.75,y,-1,0,0.55,3.95,w=2.8)
t.panel(0,9.45,0,1,0.05,3.9,w=1.7,mat="door")
for x in range(-12,13,2):t.box(x,9.85,8.25,8.6,0.45,0.5,"trim")
finish(b,8.8,9.25,["Text Sec.7 + photos: buff brick bank blocks, granite base, pilasters/capitals, band/entablature/parapet, storefronts"],["Bank vs Payne interior division not modelled","Render1->2 iteration in README.md"],az=AZ,height_note="2 stories parapet 9.25m; queue height null")
