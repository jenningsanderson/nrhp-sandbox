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
 {'gersId':'42314f41-3fdc-4d1d-a767-773360f23c21','version':2,
  'outline':[[-123.0838746,44.0475245],[-123.0840089,44.0475268],[-123.084011,44.0474641],[-123.0840309,44.0474644],[-123.0840327,44.0474085],[-123.083993,44.0474079],[-123.0839944,44.0473649],[-123.0839066,44.0473635],[-123.083905,44.0474135],[-123.0838782,44.0474131],[-123.0838746,44.0475245]]},
]
footprints.use(FOOTPRINTS, name='Calkins, Windsor W., House')
from _oregon_helpers import T
from _oregon_finish import finish
from _oregon_tranche1_helpers import cone,prism
REF="81000498";AZ=148
# Text+photos: 1902 Queen Anne 2.5st 33x66, four 2st bays, corner tower,
# hip main + cross pedimented gables, corbel chimneys, variegated siding,
# veranda N/E nine Tuscan columns pedimented portico, stone foundation.
b=B(REF,wall=(0.76,0.68,0.54),roof=(0.38,0.34,0.30),trim=(0.94,0.90,0.82),accent=(0.50,0.38,0.27))
b.colors.update({"shingle":(0.62,0.50,0.37),"glass":(0.32,0.42,0.45),"stone":(0.60,0.57,0.50)})
t=T(b,0.1,0.2,0)
t.walls(0,0,10.5,15.5,0.9,mat="stone");t.walls(0,0,10.5,15.5,7.4,0.9,mat="wall")
t.box(0,0,3.55,4.05,10.75,15.75,"shingle")
t.hip(0,0,10.5,15.5,7.4,11.2,over=0.7)
t.box(0,3.8,7.0,9.2,6.8,6.5,"shingle");t.gable(0,3.8,6.8,6.5,9.2,11.3,axis="v",over=0.5,gable_mat="shingle")
t.box(0,-4.2,7.0,8.9,7.8,5.5,"shingle");t.gable(0,-4.2,7.8,5.5,8.9,10.9,axis="u",over=0.5,gable_mat="shingle")
# corner tower NE
p=t.pt(5.0,7.4);prism(b,p[0],p[1],2.15,0.9,9.6,mat="wall",n=10);cone(b,p[0],p[1],2.55,9.6,13.0,mat="roof",n=10)
for h0 in (1.6,4.8,7.7):
 t.panel(7.05,7.4,1,0,h0,h0+2.0,w=1.0);t.panel(5.0,9.45,0,1,h0,h0+2.0,w=1.0)
# veranda north+east
t.slab(0,9.15,12.4,2.7,0.95,mat="stone");t.slab(0,9.15,12.8,3.1,4.15,mat="roof",thick=0.2)
t.slab(6.65,1.5,2.7,13.5,0.95,mat="stone");t.slab(6.65,1.5,3.1,13.9,4.15,mat="roof",thick=0.2)
for x in (-5.6,-2.8,0,2.8,5.6):t.box(x,10.35,0.95,4.05,0.3,0.3,"trim")
for y in (-4.5,-1.5,1.5,4.5):t.box(7.85,y,0.95,4.05,0.3,0.3,"trim")
t.gable(0,9.15,4.2,3.2,4.15,5.45,axis="v",over=0.25,gable_mat="trim")
t.panel(0,7.75,0,1,0.95,3.85,w=1.35,mat="door")
for s,face in [(1,'n'),(-1,'s')]:
 for x in (-3.4,3.4):
  t.panel(x,s*7.75,0,s,1.55,3.75,w=1.35);t.panel(x,s*7.75,0,s,4.8,6.95,w=1.2)
for y in (-5,0,5):
 t.panel(5.25,y,1,0,4.8,6.95,w=1.2);t.panel(-5.25,y,-1,0,1.55,3.75,w=1.2);t.panel(-5.25,y,-1,0,4.8,6.95,w=1.2)
for x,y in [(-2.5,1.5),(2.8,-2.5)]:t.box(x,y,9.8,12.7,0.85,0.85,"brick");t.box(x,y,12.35,12.75,1.1,1.1,"brick")
finish(b,7.4,13.0,["Text Sec.7 + photos: Queen Anne corner tower, hip/cross gables, N/E Tuscan veranda, bays, variegated siding, corbel chimneys"],["Kitchen wing merged in footprint mass; tower facets simplified","Render1->2 iteration in README.md"],az=AZ,height_note="Eave 7.4m tower 13m; Overture 7.2m")
