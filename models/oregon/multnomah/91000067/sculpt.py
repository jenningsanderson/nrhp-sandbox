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
 {'gersId':'f3f81889-9386-4bb0-86e3-dc15249a3fcd','version':1,
  'outline':[[-122.6930255,45.5297404],[-122.6930231,45.5296829],[-122.6929398,45.5296846],[-122.6929403,45.5296957],[-122.6928004,45.5296985],[-122.6927997,45.529682],[-122.6926371,45.5296853],[-122.692643,45.529828],[-122.6930436,45.5298199],[-122.6930409,45.5297545],[-122.6930255,45.5297404]]},
]
footprints.use(FOOTPRINTS, name='Bretnor Apartments')
from _oregon_helpers import T
from _oregon_finish import finish
REF="91000067"; AZ=198
# Evidence: Text Sec.7 read + Photos viewed (east narrow end, north long,
# bay details). Bretnor Apartments 1912 Neo-Georgian, 50x100ft corner,
# 4 stories + basement, entrance at edge of narrow east end (20th Ave),
# rusticated cement base basement windows, dark clinker brick black joints,
# cast-iron/stone belt courses + quoins corners/jambs, 3-story polygonal
# bays 2 on each street elevation (north+east) pitched caps iron brackets,
# bracketed dentil cornice brick parapet, cast-stone low-arch entrance,
# wood sash. Footprint rect 31.7x16.1 = site.
b=B(REF, wall=(0.38,0.24,0.20), roof=(0.36,0.34,0.32), trim=(0.84,0.80,0.72),
    accent=(0.55,0.48,0.40))
b.colors.update({"glass":(0.34,0.42,0.45),"base":(0.66,0.62,0.56)})
t=T(b,4.7,2.9,1.5)
SU,SV=31.2,15.4; TOP=15.2
t.walls(0,0,SU,SV,1.6,mat="base")
t.walls(0,0,SU,SV,TOP,1.6,mat="wall")
t.slab(0,0,SU-0.9,SV-0.9,TOP+0.12,mat="roof")
# belt courses + cornice/parapet north+east
for h0,h1 in [(4.7,5.05),(8.35,8.65),(13.9,14.25),(14.55,15.25)]:
    t.box(0,SV/2+0.13,h0,h1,SU+0.3,0.32,"trim")
    t.box(SU/2+0.13,0,h0,h1,0.32,SV+0.3,"trim")
for x in range(-14,15,2): t.box(x,SV/2+0.28,14.25,14.6,0.4,0.45,"trim")  # brackets
# corner quoins NE/NW/SE
for cx,cy in [(SU/2,SV/2),(-SU/2,SV/2),(SU/2,-SV/2)]:
    for fl in range(8): t.box(cx,cy,1.9+fl*1.65,2.65+fl*1.65,0.85,0.85,"trim")
# polygonal bays 3-story: 2 north, 2 east, pitched caps
def bay(cx,cy,nu,nv):
    t.box(cx+nu*0.75,cy+nv*0.75,4.9,13.9,3.6 if nv else 1.7,1.7 if nv else 3.6,"wall")
    for fl in range(3):
        h0=5.5+fl*2.95; h1=h0+2.15
        t.panel(cx+nu*1.22,cy+nv*1.22,nu,nv,h0,h1,w=2.3)
        t.box(cx+nu*0.62,cy+nv*0.62,h1+0.12,h1+0.38,3.7 if nv else 1.45,1.45 if nv else 3.7,"trim")
    t.hip(cx+nu*0.55,cy+nv*0.55,3.9 if nv else 1.8,1.8 if nv else 3.9,13.9,15.05,over=0.25)
bay(-8.5,SV/2,0,1); bay(6.5,SV/2,0,1)
bay(SU/2,-3.6,1,0); bay(SU/2,3.8,1,0)
# windows north/east between bays, 4 floors; basement base windows
for fl in range(4):
    h0=2.15+fl*3.25; h1=h0+2.2
    if fl==3: h0,h1=11.9,13.85
    for x in (-13.6,-1.2,12.8): t.panel(x,SV/2,0,1,h0,h1,w=1.25)
    for y in (-6.6,0.1,6.8): t.panel(SU/2,y,1,0,h0,h1,w=1.15)
    for x in (-11,-4,3,10): t.panel(x,-SV/2,0,-1,h0,h1,w=1.15)
    for y in (-4.5,0,4.5): t.panel(-SU/2,y,-1,0,h0,h1,w=1.1)
for x in (-12,-6,0,6,12): t.panel(x,SV/2,0,1,0.35,1.35,w=1.1)
# entrance east narrow end edge, cast stone low arch
t.box(SU/2+0.22,-6.4,0,4.6,0.5,2.9,"trim")
t.panel(SU/2+0.5,-6.4,1,0,0.05,3.7,w=1.7,arch=True,mat="door")
t.panel(0,-SV/2,0,-1,0.05,2.6,w=1.2,mat="door")       # service south
finish(b,TOP,TOP+0.12,
 ["Text Sec.7: 1912 Neo-Georgian Bretnor 4st+basement 50x100ft, rusticated base, dark clinker brick, belt courses/quoins cast stone, 3-story polygonal bays 2 per street elevation pitched caps, bracketed dentil cornice, low-arch cast-stone entrance narrow east end",
  "Photos viewed: dark brick block, white-trimmed polygonal bays, strong cornice"],
 ["Bay polygonal facets simplified; header-brick spandrel pattern omitted",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Top 15.2m 4 floors+basement; Overture heightM 14.8")
