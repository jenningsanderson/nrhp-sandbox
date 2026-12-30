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
from _oregon_builder import B, record
from _oregon_helpers import T
from _oregon_finish import finish
REF="90000832"; AZ=120
# Evidence: Text Sec.7 read + Photos viewed (north/street, east/lake, interiors).
# 1954 Wade Pipes Arts&Crafts/Modern house: square main volume, rooms around
# enclosed central courtyard, white unornamented stucco, dark-stained vertical
# boards on flat gables N/E/S, cedar-shingle roof laced at junctures, open
# front porch hipped hood on slender iron rods, recessed door, 2-story
# 3-sided bay east with oversized windows, metal casements irregular,
# daylight basement, brick chimney. FOOTPRINT: 705m2 two angled lobes joined
# by a neck (south lobe ~19x20m, north lobe ~14x15m) - far larger than the
# square main volume described; north lobe is not the described house
# (garage/other merged). Model south lobe only; HELD for rematch.
b=B(REF, wall=(0.93,0.92,0.88), roof=(0.36,0.30,0.24), trim=(0.25,0.20,0.16),
    accent=(0.45,0.32,0.24))
b.colors.update({"darkboard":(0.30,0.24,0.18),"brick":(0.52,0.34,0.27),
                 "stone":(0.55,0.52,0.47),"glass":(0.35,0.45,0.48)})
# u=19deg toward lake/east bay, v=north-west; origin centre of south lobe
t=T(b,-1.5,-15.0,19)
SU,SV=18.6,19.4; EAVE,RIDGE=3.6,7.0
t.walls(0,0,SU,SV,1.15,mat="stone")          # daylight basement
t.walls(0,0,SU,SV,EAVE,1.15,mat="wall")
t.hip(0,0,SU,SV,EAVE,RIDGE,over=0.7)         # broad cedar hip, deep eaves
# dark vertical-board flat gables on east(+u), north(+v), south(-v)
for face in ("+u","+v","-v"):
    if face=="+u": b.tri("darkboard",t.P(SU/2,-4.5,EAVE),t.P(SU/2,4.5,EAVE),t.P(SU/2,0,RIDGE-0.5))
    elif face=="+v": b.tri("darkboard",t.P(-4.5,SV/2,EAVE),t.P(4.5,SV/2,EAVE),t.P(0,SV/2,RIDGE-0.5))
    else: b.tri("darkboard",t.P(-4.5,-SV/2,EAVE),t.P(4.5,-SV/2,EAVE),t.P(0,-SV/2,RIDGE-0.5))
# central courtyard hint: recessed paved court + part roof at centre top
t.box(0,0,RIDGE-1.15,RIDGE-0.95,4.6,4.6,"stone")
# east 2-story 3-sided bay, oversized windows both levels
t.box(SU/2+0.8,0,-0.2,3.15,1.9,6.4,"wall")
for h0,h1 in [(0.25,1.05),(1.55,3.0)]:
    t.panel(SU/2+1.76,0,1,0,h0,h1,w=4.6)
    t.panel(SU/2+0.8,3.2,0,1,h0,h1,w=1.5)
    t.panel(SU/2+0.8,-3.2,0,-1,h0,h1,w=1.5)
t.slab(SU/2+0.8,0,2.5,7.0,3.35,mat="roof")
# irregular metal casements: north, south, west(street)
for u in (-6.5,-2.5,3.5,7.0): t.panel(u,SV/2,0,1,1.6,3.0,w=1.3)
for u in (-7.0,-3.0,2.0,6.5): t.panel(u,-SV/2,0,-1,1.6,3.0,w=1.3)
for v in (-6.0,5.5): t.panel(-SU/2,v,-1,0,1.6,3.0,w=1.2)
for u in (-5.0,5.0): t.panel(u,-SV/2,0,-1,0.25,1.0,w=1.6)  # basement lights
# front porch west: floating hipped hood on slender iron rods, recessed door
t.panel(-SU/2,0,-1,0,0.05,2.55,w=1.25,mat="door")
t.hip(-SU/2-1.5,0,3.2,5.2,2.95,3.75,over=0.25)
for dv in (-2.3,2.3): t.box(-SU/2-2.85,dv,0,2.9,0.09,0.09,"trim")
t.slab(-SU/2-1.5,0,3.4,5.4,0.14,mat="stone")
# brick chimney through ridge, bull-nosed top (text plans)
t.box(2.8,1.8,4.6,7.6,0.85,0.85,"brick")
finish(b,EAVE,7.6,
 ["Text Sec.7: 1954 Wade Pipes house, square main volume around enclosed central courtyard, white stucco, dark-stained vertical-board flat gables N/E/S, cedar-shingle roof, open front porch hipped hood on slender iron rods + recessed door, 2-story 3-sided east bay oversized windows, irregular metal casements, daylight basement, 2-bay garage in plan",
  "Photos viewed: low white stucco house under broad dark cedar hip/gable roof, wide eaves, east bay band windows, brick chimney, rubblestone street wall"],
 ["HELD: footprint 705m2 is two angled lobes joined by a neck; south lobe modelled as the square main volume, north lobe (garage/other merged) not modelled - needs rematch",
  "Courtyard shown only as recessed roof court; interior court walls not visible from outside in photos",
  "Render1->2 iteration recorded in README.md"],
 held=True,
 held_reason="Footprint merges described square main house (south lobe) with a second angled north lobe (705m2 total); modelled south lobe only, needs rematch",
 mismatch={"footprintAreaM2":705,"note":"south lobe ~19x20m modelled; north lobe ~14x15m at a different angle joined by neck, not modelled"},
 az=AZ,height_note="Eave 3.4m/ridge 6.4m from 1-story+daylight basement text and photo proportions; Overture heightM 6.9 close to ridge+chimney")
