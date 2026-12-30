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
from _oregon_builder import B
from _oregon_helpers import T
from _oregon_finish import finish
REF="91001563";AZ=28
# Text+photos: 1935 Sundeleaf English Cottage/Tudor stucco 2.5st, multi-
# gabled shingle roof, intersecting E/W gable wings, south French doors
# segmental arches/shutters, entrance gable timber post, hip dormers north,
# octagonal gable windows, corbel chimney, iron balconies.
b=B(REF,wall=(0.88,0.83,0.72),roof=(0.42,0.36,0.29),trim=(0.55,0.42,0.30),accent=(0.30,0.28,0.26))
b.colors.update({"glass":(0.34,0.43,0.45),"weather":(0.76,0.68,0.54),"brick":(0.60,0.40,0.31)})
t=T(b,-4.3,-1,0)
t.walls(0,0,26,15,7.2,mat="wall")
t.gable(0,0,26,15,7.2,11.4,axis="u",over=0.7,gable_mat="weather")
for x in (-10.5,10.5):
 t.box(x,0,6.6,9.3,6.5,16.2,"wall");t.gable(x,0,6.5,16.2,9.3,11.8,axis="v",over=0.6,gable_mat="weather")
 t.panel(x,-8.12,0,-1,10.35,11.25,w=0.85)
for x in (-7.5,-2.5,2.5,7.5):
 t.panel(x,-7.5,0,-1,0.45,3.65,w=1.65,arch=True,mat="door")
 for dx in (-1.15,1.15):t.box(x+dx,-7.62,0.6,3.5,0.42,0.12,"trim")
 t.panel(x,-7.5,0,-1,4.65,6.75,w=1.25)
 t.box(x,6.2,7.5,9.3,2.0,2.4,"wall");t.panel(x,7.52,0,1,7.85,9.05,w=1.1);t.hip(x,6.2,2.4,2.8,9.3,10.35,over=0.25)
# entrance gable south-west of center
t.box(-11,-8.4,0,5.4,4.2,2.2,"wall");t.gable(-11,-8.4,4.2,2.2,5.4,7.2,axis="v",over=0.35,gable_mat="weather")
t.panel(-11,-9.52,0,-1,0.05,3.7,w=1.45,arch=True,mat="door")
t.box(-11,-9.75,0,4.6,0.38,0.38,"trim")
for s in (1,-1):
 for y in (-4,0,4):t.panel(s*13,y,s,0,1.2,3.5,w=1.25);t.panel(s*13,y,s,0,4.65,6.75,w=1.15)
 t.box(s*13.35,0,4.25,5.15,0.7,5.5,"accent")
t.box(0,0,10.4,13.4,1.15,1.15,"brick");t.box(0,0,12.7,13.45,1.5,1.5,"brick")
finish(b,7.2,13.4,["Text Sec.7 + photos: stucco English Cottage multi-gable, south French doors/shutters, entrance gable, dormers, octagonal windows"],["1968 addition merged in footprint mass","Render1->2 iteration in README.md"],az=AZ,height_note="Eave 7.2m ridge 12.6m; Overture 6.4m")
