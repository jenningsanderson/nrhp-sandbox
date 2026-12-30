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
 {'gersId':'557f7f09-2c24-4293-be90-988466ef8163','version':2,
  'outline':[[-123.1898791,45.2117172],[-123.1899548,45.2117168],[-123.1899534,45.2115222],[-123.1894273,45.2115243],[-123.1894279,45.2115857],[-123.1892895,45.2115865],[-123.1892915,45.2117734],[-123.1892337,45.2118264],[-123.1893133,45.2118695],[-123.1893391,45.2118803],[-123.1894315,45.2117951],[-123.1895172,45.2118403],[-123.1895622,45.2118039],[-123.1894785,45.211755],[-123.1894734,45.2117187],[-123.1897828,45.211714],[-123.189789,45.2117461],[-123.1898826,45.2117478],[-123.1898791,45.2117172]]},
]
footprints.use(FOOTPRINTS, name='Buchanan Cellers Mill')
from _oregon_helpers import T
from _oregon_finish import finish
REF="11001065"; AZ=28
# Evidence: Text Sec.7 read; Photos PDF NOT digitized - TEXT-ONLY.
# Buchanan Cellers Mill 1888 heavy-timber flour mill originally 4 stories
# low gable fir shiplap 4-over-4 sash S/E/W, now 5.5-story mill + 2-story
# east warehouse (1937/49 corrugated metal grey, medium gable + shed),
# grey composition/metal siding over mill, 1949 north 38ft cribbed-bin
# addition 6 bins truck ramp low gable, south retail front awning 1945,
# equidistant 4-pane windows floors 2-4, 5th central window/vent, west/east
# horizontal window rows top floors, east sign painted. Footprint south
# long complex + NE angled bin lobe.
b=B(REF, wall=(0.58,0.57,0.54), roof=(0.42,0.41,0.39), trim=(0.82,0.80,0.75),
    accent=(0.30,0.29,0.27))
b.colors.update({"metal":(0.66,0.67,0.66),"glass":(0.34,0.42,0.45),
                 "wood":(0.55,0.47,0.38)})
t=T(b,0,0,0)
# mill west/centre tall block
m=T(b,-15.5,-12.2,0)
m.walls(0,0,27.5,20.5,15.8,mat="wall")
m.gable(0,0,27.5,20.5,15.8,19.6,axis="u",over=0.5)
m.box(0,0,15.8,18.9,12.0,9.0,"metal")                  # 5th-floor penthouse mass
m.gable(0,0,12.0,9.0,18.9,20.6,axis="u",over=0.4)
# warehouse east 2-story
w=T(b,10.5,-12.4,0)
w.walls(0,0,24.0,20.0,8.6,mat="metal")
w.gable(0,0,24.0,20.0,8.6,12.4,axis="u",over=0.5)
w.slab(0,-10.9,24.4,2.2,5.2,mat="roof",thick=0.18)     # shed/awning south
# north bin addition angled lobe: 6 cribbed bins in 2 rows + low gable cap
bn=T(b,15.5,5.5,38)
bn.walls(0,0,17.0,11.0,11.6,mat="metal")
bn.gable(0,0,17.0,11.0,11.6,13.8,axis="u",over=0.45)
for dx in (-5.6,0,5.6):
    bn.box(dx,0,0,12.3,0.35,11.3,"accent")             # bin divisions
bn.panel(0,-5.5,0,-1,0.05,4.6,w=5.2,mat="door")        # truck ramp opening
# mill south windows equidistant floors 2-4 + retail ground + awning
for fl in range(3):
    h0=4.6+fl*3.7
    for x in (-11,-6.6,-2.2,2.2,6.6,11): m.panel(x,-10.25,0,-1,h0,h0+2.3,w=1.25)
m.panel(0,-10.25,0,-1,15.0,17.6,w=1.3)                 # 5th central (penthouse face approx)
for x in (-10,-4,3,9): m.panel(x,-10.25,0,-1,0.5,3.6,w=3.4)
m.panel(-1,-10.25,0,-1,0.05,3.5,w=1.7,mat="door")
m.slab(0,-11.1,20.0,1.9,4.15,mat="wood",thick=0.16)    # 1945 awning
for sgn in (1,-1):  # mill west/east top horizontal rows + sash
    for fl in range(3):
        h0=4.6+fl*3.7
        for y in (-6.5,0,6.5): m.panel(sgn*13.75,y,sgn,0,h0,h0+2.3,w=1.25)
    m.panel(sgn*13.75,0,sgn,0,13.6,14.7,w=7.5)
# warehouse south/east windows + loading doors + sign band east
for x in (-9,-4.5,0,4.5,9):
    w.panel(x,-10.0,0,-1,5.6,7.9,w=1.4)
for x in (-7,2): w.panel(x,-10.0,0,-1,0.05,4.4,w=4.2,mat="door")
for y in (-6,0,6):
    w.panel(12.0,y,1,0,5.6,7.9,w=1.4); w.panel(12.0,y,1,0,0.6,3.8,w=1.6)
w.box(12.14,0,8.9,10.3,0.18,13.0,"accent")             # painted sign band (no text)
finish(b,15.8,20.6,
 ["Text Sec.7 (TEXT-ONLY, photos not digitized): 1888 mill now 5.5st grey siding low gable equidistant 4-pane sash + 2st east corrugated warehouse medium gable + 1949 north 38ft 6-bin addition truck ramp, south retail awning, east sign"],
 ["TEXT-ONLY: Photos PDF not digitized at NPS; bin lobe angled footprint approximated as rotated block, sign as blank band",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Mill eave 15.8m/penthouse ridge 20.6m from floor heights in text (5th floor 20ft); Overture heightM 5.8 unused")
