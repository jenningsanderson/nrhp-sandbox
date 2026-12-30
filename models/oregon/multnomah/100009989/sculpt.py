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
 {'gersId':'a9ba71c3-b95c-41fe-8966-64a9e3b2bc16','version':1,
  'outline':[[-122.6389172,45.5408434],[-122.6389178,45.5407416],[-122.6387577,45.5407411],[-122.6387571,45.5408429],[-122.6389172,45.5408434]]},
]
footprints.use(FOOTPRINTS, name='Cannady, Beatrice Morrow and E.D., House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="100009989";AZ=252
# SUBSTITUTE Oregon SHPO nomination read: 1911 Craftsman 2.5st+basement,
# rectangular, full west porch shed+center gable, side gable + forward cross
# gable, rear dormer, lap siding/shingle gables, north brick chimney,
# south garage + east mudroom shed additions, leaded/casement windows.
b=B(REF,wall=(0.78,0.70,0.56),roof=(0.40,0.36,0.31),trim=(0.94,0.90,0.82),accent=(0.50,0.38,0.27))
b.colors.update({"shingle":(0.64,0.53,0.39),"glass":(0.34,0.43,0.45),"brick":(0.58,0.36,0.29),"conc":(0.68,0.65,0.58)})
t=T(b,1.2,-1.1,0)
t.walls(0,0,9.5,9.0,0.9,mat="conc");t.walls(0,0,9.5,9.0,7.0,0.9,mat="wall")
t.gable(0,0,9.5,9.0,7.0,10.3,axis="v",over=0.7,gable_mat="shingle")
t.box(-3.2,0,6.5,8.7,4.4,4.6,"shingle");t.gable(-3.2,0,4.4,4.6,8.7,10.3,axis="u",over=0.5,gable_mat="shingle")
# west porch
t.slab(-6.15,0,3.0,9.4,0.95,mat="conc");t.slab(-6.15,0,3.4,9.8,3.95,mat="roof",thick=0.2)
t.gable(-6.15,0,3.2,3.4,3.95,5.15,axis="u",over=0.25,gable_mat="shingle")
for y in (-4.4,-1.5,1.5,4.4):
 t.box(-7.55,y,0.95,1.85,0.62,0.62,"brick");t.box(-7.55,y,1.85,3.85,0.4,0.4,"trim")
t.panel(-4.75,0.9,-1,0,0.95,3.7,w=1.25,mat="door")
for y in (-2.8,3.2):t.panel(-4.75,y,-1,0,1.35,3.6,w=1.6)
t.panel(-5.65,0,-1,0,7.4,9.15,w=1.0)
for y in (-1.35,1.35):t.panel(-5.65,y,-1,0,7.4,9.0,w=0.75)
# additions south garage/east mudroom
t.walls(0,-6.2,8.0,3.2,3.2,mat="wall");t.slab(0,-6.35,8.4,3.7,3.55,mat="roof",thick=0.18)
t.panel(-2,-7.85,0,-1,0.05,2.75,w=2.6,mat="door")
t.walls(5.9,0,2.6,5.5,3.4,mat="wall");t.slab(6.0,0,3.0,5.9,3.75,mat="roof",thick=0.18)
t.panel(7.25,0,1,0,0.05,2.9,w=1.15,mat="door")
for s in (1,-1):
 for x in (-2.8,1.8):t.panel(x,s*4.5,0,s,1.4,3.65,w=1.2);t.panel(x,s*4.5,0,s,4.65,6.65,w=1.1)
t.box(0.8,4.85,0,11.2,1.25,0.8,"brick")
finish(b,7.0,11.2,["SUBSTITUTE SHPO nomination: Craftsman side/cross gables, full west porch, lap/shingle, north chimney, south garage/east mudroom"],["NPS photos not digitized; SHPO text used","Render1->2 iteration in README.md"],az=AZ,height_note="Eave 7m ridge 10.3m; Overture 10m")
