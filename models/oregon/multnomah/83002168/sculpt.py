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
 {'gersId':'fa0d8d34-c8e5-477a-9e0f-0195315c7978','version':1,
  'outline':[[-122.6952342,45.5268552],[-122.6952712,45.5268545],[-122.6952834,45.5268669],[-122.6953068,45.5268668],[-122.6953161,45.5268543],[-122.6953301,45.5268543],[-122.695329,45.5267527],[-122.6951666,45.5267535],[-122.6951676,45.5268548],[-122.6951854,45.5268547],[-122.6951975,45.526867],[-122.6952268,45.5268665],[-122.6952342,45.5268552]]},
]
footprints.use(FOOTPRINTS, name='Bergman, Joseph, House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="83002168"; AZ=190
# Evidence: Text Sec.7 read + Photos viewed (east side, north front+west,
# back south). 1885 High Victorian Italianate symmetrical bracketed villa,
# 2 stories + basement, plan 34'10x39'10, brick foundation stucco ~4ft,
# cedar shiplap, corner boards, belt course 2nd story, two formal 2-story
# polygonal bays front (3 round-arch 1st / 3 segmental-arch 2nd windows
# each), small hip-roofed arcaded central porch square columns, double door
# toplight, pair round-arch windows + Eastlake pediment above porch,
# low-pitch hip roof bracketed paired cornice. Footprint main rect + 2
# north bay bumps exactly.
b=B(REF, wall=(0.80,0.76,0.68), roof=(0.38,0.35,0.32), trim=(0.93,0.90,0.83),
    accent=(0.52,0.42,0.32))
b.colors.update({"brick":(0.56,0.38,0.30),"glass":(0.30,0.38,0.42)})
# u=east v=north front=+v; main rect centre from footprint
t=T(b,0.15,-4.35,0)
SU,SV=12.4,11.3; EAVE,RIDGE=8.9,10.6
t.walls(0,0,SU,SV,1.25,mat="brick")
t.walls(0,0,SU,SV,EAVE,1.25,mat="wall")
t.box(0,SV/2+0.07,4.95,5.25,SU+0.15,0.18,"trim")      # belt course front
t.box(0,-SV/2-0.07,4.95,5.25,SU+0.15,0.18,"trim")
for du in (-SU/2,SU/2):
    for dv in (-SV/2,SV/2): t.box(du,dv,1.25,EAVE,0.34,0.34,"trim")
t.hip(0,0,SU,SV,EAVE,RIDGE,over=0.65)                 # low-pitch hip
# bracketed cornice: paired brackets under eave front/back
for u in range(-56,57,8):
    t.box(u/10,SV/2+0.28,EAVE-0.55,EAVE-0.05,0.22,0.5,"trim")
    t.box(u/10,-SV/2-0.28,EAVE-0.55,EAVE-0.05,0.22,0.5,"trim")
t.box(0,SV/2+0.18,EAVE-0.62,EAVE-0.42,SU+0.4,0.42,"trim")
# two polygonal bays front (footprint bumps x~-3.5 and +2.95 world)
for cx in (-3.65,2.8):
    t.box(cx,SV/2+0.72,1.25,EAVE-0.25,2.5,1.55,"wall")
    t.hip(cx,SV/2+0.72,2.7,1.8,EAVE-0.25,EAVE+0.55,over=0.18)
    for dx,nu,nv in [(0,0,1),(-1.25,-1,0),(1.25,1,0)]:
        # front face 3 arched windows each floor via offsets on front plane
        pass
    for dx in (-0.78,0,0.78):
        t.panel(cx+dx,SV/2+1.5,0,1,1.9,4.55,w=0.62,arch=True)
        t.panel(cx+dx,SV/2+1.5,0,1,5.55,7.95,w=0.62,arch=True)
# central arcaded porch + double door + pedimented pair above
py=SV/2+0.95
t.slab(-0.4,py,3.4,2.1,1.25,mat="brick")
t.hip(-0.4,py,3.6,2.3,4.35,5.15,over=0.25)
for dx in (-1.45,1.45):
    t.box(-0.4+dx,py+0.85,1.25,4.35,0.30,0.30,"trim")
    t.box(-0.4+dx,py+0.85,3.95,4.35,0.46,0.46,"trim")
t.panel(-0.4,SV/2,0,1,1.25,4.15,w=1.55,mat="door")
for dx in (-0.55,0.55): t.panel(-0.4+dx,SV/2,0,1,5.7,8.15,w=0.85,arch=True)
b.tri("trim",t.P(-1.9,SV/2+0.12,8.3),t.P(1.1,SV/2+0.12,8.3),t.P(-0.4,SV/2+0.12,9.05))
# side + rear tall sash (photos east/west/back)
for sgn in (1,-1):
    for v in (-3.6,0.2,3.8):
        t.panel(sgn*SU/2,v,sgn,0,1.9,4.55,w=0.95,arch=True)
        t.panel(sgn*SU/2,v,sgn,0,5.55,8.15,w=0.95)
for u in (-4.4,-1.5,1.5,4.4):
    t.panel(u,-SV/2,0,-1,1.9,4.55,w=0.95); t.panel(u,-SV/2,0,-1,5.55,8.15,w=0.95)
t.panel(0,-SV/2,0,-1,1.25,3.9,w=1.1,mat="door")
for u in (-3.4,3.2): t.box(u,0,9.3,11.6,0.8,0.8,"brick")
finish(b,EAVE,11.6,
 ["Text Sec.7: 1885 Italianate bracketed villa 2 stories+basement 34'10x39'10, stucco brick foundation, cedar shiplap corner boards belt course, two 2-story polygonal front bays round/segmental arch windows, hip-roofed arcaded central porch, pedimented pair above, low hip roof paired-bracket cornice",
  "Photos viewed: symmetrical shiplap facade, twin bays, central porch, low hip roof, plain tall-sash sides/back"],
 ["Bay polygonal sides simplified (front 3-window faces modelled, angled facets as box sides); bracket pairs as cornice blocks front/back",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Eave 8.9m from 12'3 ground ceilings + basement in text; ridge 10.6m low pitch, Overture heightM 9.9")
