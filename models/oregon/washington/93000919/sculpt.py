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
 {'gersId':'7e3114f3-3fea-4765-98f4-f21a8aa704f2','version':1,
  'outline':[[-123.1134494,45.5216769],[-123.1134508,45.5217575],[-123.1135462,45.5217574],[-123.1135469,45.5217692],[-123.1136078,45.5217696],[-123.1136074,45.52176],[-123.1136721,45.5217597],[-123.1136713,45.5216753],[-123.1136189,45.5216753],[-123.1136188,45.5216636],[-123.1135562,45.5216631],[-123.1135566,45.5216754],[-123.1134494,45.5216769]]},
]
footprints.use(FOOTPRINTS, name='Crosley, Harry A., House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="93000919";AZ=248
# Text+photos: 1895 Queen Anne/Eastlake 1.5st 56x35, cross-gable multi-level
# gable/hip roofs, bays, porches, weatherboard/shingles, west front.
b=B(REF,wall=(0.86,0.79,0.65),roof=(0.40,0.36,0.31),trim=(0.95,0.91,0.83),accent=(0.52,0.40,0.28))
b.colors.update({"shingle":(0.66,0.55,0.41),"glass":(0.34,0.43,0.45),"conc":(0.68,0.64,0.56)})
t=T(b,0.4,0.3,0)
t.walls(0,0,16.5,10.5,0.8,mat="conc");t.walls(0,0,16.5,10.5,4.6,0.8,mat="wall")
t.walls(0,0,16.5,10.5,6.2,4.6,mat="shingle")
t.hip(0,0,16.5,10.5,6.2,9.4,over=0.7)
t.box(-4.5,0,5.7,7.9,6.4,8.6,"shingle");t.gable(-4.5,0,6.4,8.6,7.9,10.2,axis="u",over=0.55,gable_mat="shingle")
t.box(4.5,-1,5.7,7.6,6.0,8,"shingle");t.gable(4.5,-1,6.0,8,7.6,9.7,axis="v",over=0.55,gable_mat="shingle")
t.slab(-9.6,0,3.2,9.5,0.85,mat="conc");t.slab(-9.6,0,3.6,9.9,3.95,mat="roof",thick=0.2)
for y in (-4.4,-1.5,1.5,4.4):t.box(-11.15,y,0.85,3.85,0.28,0.28,"trim")
t.panel(-8.25,0,-1,0,0.85,3.7,w=1.35,mat="door")
for y in (-3.2,3.2):t.panel(-8.25,y,-1,0,1.45,3.65,w=1.6);t.panel(-8.25,y,-1,0,4.9,6.0,w=1.2)
for s in (1,-1):
 t.box(1.5,s*5.75,0.8,5.4,4.4,1.25,"wall");t.panel(1.5,s*6.4,0,s,1.45,3.65,w=2.2)
 for x in (-6,6.5):t.panel(x,s*5.25,0,s,1.45,3.65,w=1.2)
t.box(0,1.5,8.8,11.6,0.8,0.8,"brick")
finish(b,6.2,11.6,["Text Sec.7 + photos: Queen Anne cross/hip roofs, bays, west porch, weatherboard/shingle"],["Eastlake ornament simplified","Render1->2 iteration in README.md"],az=AZ,height_note="Eave 6.2m ridge 11m; Overture 8.8m")
