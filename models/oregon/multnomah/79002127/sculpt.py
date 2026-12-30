# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'c262a19b-f664-4974-a5ab-d018739f022e','version':1,
  'outline':[[-122.7002027,45.5257641],[-122.7002054,45.5258249],[-122.7003142,45.5258224],[-122.7003067,45.5256573],[-122.7002949,45.5256576],[-122.7002939,45.5256342],[-122.7000458,45.5256398],[-122.7000494,45.525717],[-122.7000691,45.5257166],[-122.7000714,45.5257671],[-122.7001882,45.5257644],[-122.7002027,45.5257641]]},
]
footprints.use(FOOTPRINTS, name='Bates-Seller House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="79002127"; AZ=18
# Evidence: Text Description read + Photos viewed (1979 south front, south+
# east, west+south). 1908 Whidden&Lewis Colonial Revival, 2.5 stories,
# random ashlar foundation, main block ~60x35ft, rear wing ~20x25ft, full
# 70ft verandah south (Tuscan flank columns), 2-story central portico Ionic
# below/Corinthian above, clapboard + corner pilasters, modillion entablature,
# pedimented dormers, wood sash, 2 brick chimneys main roof ends + 1 rear
# wing, composition shingle roof. Footprint L: main south block + NW rear
# wing, extents match text+verandah.
b=B(REF, wall=(0.88,0.85,0.78), roof=(0.34,0.32,0.30), trim=(0.95,0.93,0.88),
    accent=(0.45,0.36,0.28))
b.colors.update({"brick":(0.55,0.36,0.29),"stone":(0.58,0.54,0.48),
                 "glass":(0.30,0.38,0.42)})
# u=east, v=north; front south=-v. Main block inset from verandah strip.
t=T(b,0.8,-1.2,0)
SU,SV=18.6,11.2; EAVE,RIDGE=8.3,11.3
t.walls(0,0,SU,SV,1.0,mat="stone")
t.walls(0,0,SU,SV,EAVE,1.0,mat="wall")
t.hip(0,0,SU,SV,EAVE,RIDGE,over=0.55)
# corner pilasters + entablature band
for du in (-SU/2,SU/2):
    for dv in (-SV/2,SV/2): t.box(du,dv,1.0,EAVE,0.42,0.42,"trim")
t.box(0,-SV/2-0.08,EAVE-0.55,EAVE, SU+0.2,0.22,"trim")
t.box(0,SV/2+0.08,EAVE-0.55,EAVE, SU+0.2,0.22,"trim")
# pedimented dormers south + north
for sgn in (-1,1):
    for u in (-6.2,0,6.2):
        t.box(u,sgn*(SV/2-0.7),EAVE+0.15,EAVE+1.55,1.25,1.5,"wall")
        t.panel(u,sgn*(SV/2+0.06),0,sgn,EAVE+0.35,EAVE+1.4,w=0.75)
        b.tri("trim",t.P(u-0.85,sgn*(SV/2+0.12),EAVE+1.55),t.P(u+0.85,sgn*(SV/2+0.12),EAVE+1.55),t.P(u,sgn*(SV/2+0.12),EAVE+2.25))
# verandah south: deck, Tuscan columns, 2nd deck, central 2-story portico
vy=-SV/2-1.85
t.slab(0,vy,SU+1.6,3.9,0.55,mat="stone")
t.slab(0,vy,SU+1.2,3.7,4.35,mat="trim",thick=0.22)
for u in (-9.2,-6.9,-4.6,-2.3,2.3,4.6,6.9,9.2):
    t.box(u,vy-1.65,0.55,4.3,0.30,0.30,"trim")
for u in (-2.3,2.3):  # portico upper columns to entablature
    t.box(u,vy-1.65,4.45,8.15,0.34,0.34,"trim")
t.box(0,vy-1.65,8.15,8.55,5.6,0.5,"trim")
b.tri("trim",t.P(-2.8,vy-1.65,8.55),t.P(2.8,vy-1.65,8.55),t.P(0,vy-1.65,9.7))
# front openings: door off-centre (2 bays to 3, text), tall sash both floors
t.panel(-1.6,-SV/2,0,-1,0.55,3.6,w=1.35,mat="door")
for u in (-7.6,-4.9,1.8,5.0,7.8): t.panel(u,-SV/2,0,-1,1.15,3.75,w=1.15)
for u in (-7.6,-4.9,-1.6,1.8,5.0,7.8): t.panel(u,-SV/2,0,-1,5.0,7.55,w=1.15)
for sgn in (1,-1):  # east/west flanks formal sash
    for v in (-3.4,0,3.4):
        t.panel(sgn*SU/2,v,sgn,0,1.15,3.75,w=1.1)
        t.panel(sgn*SU/2,v,sgn,0,5.0,7.55,w=1.1)
for u in (-6.5,-2.2,2.2,6.5):
    t.panel(u,SV/2,0,1,1.15,3.75,w=1.1); t.panel(u,SV/2,0,1,5.0,7.55,w=1.1)
# rear wing NW (footprint north lobe): lower, hip roof
w=T(b,-5.5,7.4,0)
w.walls(0,0,8.6,6.8,7.4,mat="wall"); w.hip(0,0,8.6,6.8,7.4,9.7,over=0.45)
for u in (-2.6,0.4,3.0):
    w.panel(u,3.4,0,1,1.1,3.4,w=1.05); w.panel(u,3.4,0,1,4.5,6.9,w=1.05)
w.panel(-4.3,0,-1,0,1.1,3.4,w=1.05); w.panel(-4.3,0,-1,0,4.5,6.9,w=1.05)
# chimneys: both main roof ends + rear wing
for u in (-7.6,7.6): t.box(u,0,9.2,12.3,0.85,0.85,"brick")
w.box(1.8,0,8.2,10.7,0.8,0.8,"brick")
finish(b,EAVE,12.3,
 ["Text: 1908 Whidden & Lewis Colonial Revival 2.5 stories, ashlar foundation, main block 60x35ft + rear wing 20x25ft, full 70ft south verandah Tuscan columns, 2-story portico Ionic/Corinthian, clapboard corner pilasters, modillion entablature, pedimented dormers, 3 brick chimneys",
  "Photos viewed: symmetrical white clapboard facade, 2-level verandah/portico, hip roof with dormers, end chimneys"],
 ["Verandah balustrade missing in 1979 photos (text) - omitted as photographed; column capitals simplified",
  "Footprint main depth includes verandah; walls inset to text 35ft depth",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Eave 8.3m from 13ft+10.5ft ceilings in text + foundation; ridge 11.3m photo proportions (Overture heightM 6.1 too low)")
