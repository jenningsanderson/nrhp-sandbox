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
 {'gersId':'1cdcdc08-4907-45fe-8ea7-ea7f5fb1b149','version':2,
  'outline':[[-123.2633595,44.5599985],[-123.2633197,44.5599881],[-123.2632768,44.5600713],[-123.2632948,44.560076],[-123.2632924,44.5600807],[-123.2634516,44.5601225],[-123.2634546,44.5601166],[-123.2634809,44.5601235],[-123.2635168,44.5600541],[-123.2634977,44.5600491],[-123.2635015,44.5600417],[-123.2634902,44.5600387],[-123.2634942,44.5600309],[-123.2634368,44.5600158],[-123.2634337,44.5600218],[-123.2633578,44.5600019],[-123.2633595,44.5599985]]},
]
footprints.use(FOOTPRINTS, name='Burnap-Rickard House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="84002931";AZ=218
# Text+photos: 1915 Bungalow 2.5st, 87x25ft E/W mass, hip porch brick base
# square columns, narrow siding lower/shingle upper+gables, transverse steep
# gables brackets, squared bays N/S, 9/1 sash, south brick chimney.
b=B(REF,wall=(0.82,0.76,0.64),roof=(0.40,0.36,0.31),trim=(0.94,0.90,0.82),accent=(0.50,0.38,0.27))
b.colors.update({"shingle":(0.68,0.58,0.44),"glass":(0.32,0.40,0.44),"brick":(0.72,0.60,0.48)})
t=T(b,1.3,0.8,0)
t.walls(0,0,15.5,8.2,3.4,mat="wall");t.walls(0,0,15.5,8.2,6.7,3.4,mat="shingle")
t.gable(0,0,15.5,8.2,6.7,9.6,axis="u",over=0.75,gable_mat="shingle")
t.box(-2,0,6.2,8.6,5.6,8.8,"shingle");t.gable(-2,0,5.6,8.8,8.6,10.6,axis="v",over=0.6,gable_mat="shingle")
# front porch west hip
t.slab(-9.2,0,3.2,9.2,0.75,mat="brick");t.hip(-9.2,0,3.5,9.6,3.65,4.85,over=0.3)
for y in (-4.2,0,4.2):
 t.box(-10.65,y,0.75,1.65,0.72,0.72,"brick");t.box(-10.65,y,1.65,3.6,0.42,0.42,"trim")
t.panel(-7.75,1.2,-1,0,0.7,3.45,w=1.25,mat="door")
t.panel(-7.75,-2.4,-1,0,1.15,3.35,w=2.4)
for s in (1,-1):
 t.box(1.5,s*4.65,0.7,6.2,4.6,1.25,"wall");t.panel(1.5,s*5.3,0,s,1.2,3.35,w=2.5);t.panel(1.5,s*5.3,0,s,4.35,6.25,w=2.2)
 for x in (-5.5,5.8):t.panel(x,s*4.1,0,s,1.2,3.35,w=1.25);t.panel(x,s*4.1,0,s,4.35,6.25,w=1.15)
t.box(3.8,-4.65,0,10.2,1.25,0.85,"brick")
finish(b,6.7,11.0,["Text Sec.7 + photos: 1915 Bungalow transverse gables, hip porch brick pedestals/square columns, siding/shingle, N/S squared bays, south chimney"],["Garage excluded; bracket detail simplified","Render1->2 iteration in README.md"],az=AZ,height_note="Eave 6.7m cross ridge 11m; Overture 7.1m")
