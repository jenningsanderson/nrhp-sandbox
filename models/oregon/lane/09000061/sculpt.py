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
 {'gersId':'d85bee54-35f9-49fa-9491-725472f83e5e','version':2,
  'outline':[[-123.0756784,44.0354146],[-123.0757432,44.0354151],[-123.0757445,44.0353285],[-123.0756706,44.0353279],[-123.075671,44.0353036],[-123.0755598,44.0353028],[-123.0755582,44.0354145],[-123.0756243,44.035415],[-123.075624,44.0354358],[-123.0756781,44.0354362],[-123.0756784,44.0354146]]},
]
footprints.use(FOOTPRINTS, name='Boyer, Clarence and Ethel, House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="09000061"; AZ=190
# Evidence: Text Sec.7 read; Photos PDF NOT digitized - TEXT-ONLY.
# Boyer House 1927 Georgian Colonial Revival 2.5 stories L-plan, red brick
# running bond wood frame, steep 14/12 intersecting hip roof simple cornice,
# north symmetrical facade paired 6-over-1 sash black shutters, accentuated
# entry sidelights elliptical fanlight projecting front-gabled portico
# paired columns/pilasters Tuscan Doric entablature brick stoop, 3 gabled
# dormers north shingle-clad 6-over-6, south ell eastern third, later garage
# not in footprint. Footprint main + north portico bump + south ell.
b=B(REF, wall=(0.56,0.32,0.26), roof=(0.34,0.32,0.30), trim=(0.93,0.90,0.84),
    accent=(0.14,0.14,0.14))
b.colors.update({"glass":(0.32,0.40,0.44),"shingle":(0.62,0.54,0.44),
                 "brick":(0.50,0.30,0.24)})
t=T(b,0.4,-1.2,0)
SU,SV=14.8,9.6; EAVE,RIDGE=7.0,11.4
t.walls(0,0,SU,SV,EAVE,mat="wall")
t.hip(0,0,SU,SV,EAVE,RIDGE,over=0.5)
# south ell eastern third
e=T(b,3.8,-6.2,0)
e.walls(0,0,8.6,4.2,5.6,mat="wall"); e.hip(0,0,8.6,4.2,5.6,8.4,over=0.45)
for x in (-2.8,0.4,3.2): e.panel(x,-2.1,0,-1,1.1,3.4,w=1.0)
e.panel(-1.2,-2.1,0,-1,0.05,2.7,w=1.05,mat="door")
# north portico: gabled, paired columns, entablature, fanlight door
py=SV/2+1.15
t.slab(0,py,4.8,2.6,0.55,mat="brick")
t.gable(0,py,4.9,2.7,3.85,5.15,axis="v",over=0.3,gable_mat="trim")
for dx in (-2.05,-1.65,1.65,2.05): t.box(dx,py+1.05,0.55,3.85,0.26,0.26,"trim")
t.box(0,py+1.05,3.55,3.9,4.9,0.4,"trim")
t.panel(0,SV/2,0,1,0.55,3.35,w=1.25,mat="accent")
for dx in (-1.05,1.05): t.panel(dx,SV/2,0,1,0.9,3.2,w=0.5)
t.panel(0,SV/2,0,1,3.4,3.95,w=1.7,arch=True)          # elliptical fanlight
# symmetrical paired sash + black shutters north, both floors
for fl,(h0,h1) in enumerate([(1.15,3.55),(4.35,6.55)]):
    for cx in (-5.2,-2.9,2.9,5.2):
        t.panel(cx,SV/2,0,1,h0,h1,w=1.0)
        for dx in (-0.82,0.82): t.box(cx+dx,SV/2+0.08,h0,h1,0.5,0.12,"accent")
    if fl==1:
        for dx in (-0.55,0.55): t.panel(dx,SV/2,0,1,h0,h1,w=0.8)
# 3 shingle dormers north roof
for x in (-4.6,0,4.6):
    t.box(x,SV/2-0.85,EAVE+0.5,EAVE+2.15,1.5,1.7,"shingle")
    t.panel(x,SV/2+0.02,0,1,EAVE+0.75,EAVE+1.95,w=0.9)
    t.gable(x,SV/2-0.85,1.7,1.9,EAVE+2.15,EAVE+2.95,axis="v",over=0.18,gable_mat="shingle")
# side/rear sash
for sgn in (1,-1):
    for y in (-2.8,0.4,3.2):
        t.panel(sgn*SU/2,y,sgn,0,1.15,3.55,w=1.0); t.panel(sgn*SU/2,y,sgn,0,4.35,6.55,w=1.0)
for x in (-5.4,-2.4,0.6): t.panel(x,-SV/2,0,-1,4.35,6.55,w=1.0)
t.box(4.8,0,9.0,12.3,0.85,0.85,"brick")
finish(b,EAVE,12.3,
 ["Text Sec.7 (TEXT-ONLY, photos not digitized): 1927 Georgian Colonial Revival 2.5st L-plan red brick, steep 14/12 hip, north symmetry paired sash black shutters, gabled portico paired columns fanlight, 3 shingle dormers north, south ell"],
 ["TEXT-ONLY: Photos PDF not digitized at NPS; later garage excluded (not in footprint, non-original per text)",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Eave 7.0m/ridge 11.4m steep 14/12 pitch in text; Overture heightM 5.38 below eave unused")
