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
 {'gersId':'8df42a11-2cf9-42a4-9bbc-cab2a3f0b732','version':3,
  'outline':[[-122.6853014,45.5123595],[-122.685403,45.5123865],[-122.6854965,45.512214],[-122.6853949,45.512187],[-122.6853014,45.5123595]]},
]
footprints.use(FOOTPRINTS, name='Benson, Simon, House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="01000155"; AZ=340
# Evidence: Text Sec.7 read + Photos viewed (east/front, NE corner porch,
# south, front). Simon Benson House c.1900 Queen Anne, moved 2000, 2.5
# stories balloon frame, concrete basement ashlar base, lapped weatherboard,
# asphalt roof hip+gables jerkin-head bracketed hoods, large front porch
# 5-7ft deep wrapping corner, paired fluted square posts, Moorish-arch
# grillwork railings repeated at 2nd-floor sleeping balcony + rear porch,
# plate glass + leaded toplights street elevations, 1-over-1 sash, bay
# window east, chimney. Footprint rotated rect 20.4x8.5m = house+porch strip.
b=B(REF, wall=(0.62,0.55,0.46), roof=(0.33,0.30,0.28), trim=(0.92,0.89,0.82),
    accent=(0.48,0.38,0.30))
b.colors.update({"brick":(0.54,0.36,0.29),"stone":(0.58,0.54,0.48),
                 "glass":(0.34,0.42,0.45)})
# u=69deg NE along long axis, v=NW; street front=-v (SE), porch wraps +u end
t=T(b,-1.5,-1.6,69)
SU,SV=17.5,7.6; EAVE,RIDGE=7.6,11.0
t.walls(0,0,SU,SV,1.0,mat="stone")
t.walls(0,0,SU,SV,EAVE,1.0,mat="wall")
# jerkin-head roof: hip with clipped gable ends (segmented slopes)
t.hip(0,0,SU,SV,EAVE,RIDGE,over=0.55)
for sgn in (1,-1):
    b.tri("wall",t.P(sgn*SU/2,-2.2,EAVE+0.9),t.P(sgn*SU/2,2.2,EAVE+0.9),t.P(sgn*SU/2,0,RIDGE-0.7))
    t.box(sgn*(SU/2+0.15),0,EAVE+0.75,EAVE+1.0,0.35,4.8,"trim")  # bracketed hood
# cross gable front (-v) near +u end with sleeping balcony below
t.box(5.2,-SV/2-0.55,EAVE-0.2,RIDGE-1.2,4.6,1.3,"wall")
b.tri("wall",t.P(2.9,-SV/2-1.2,RIDGE-1.2),t.P(7.5,-SV/2-1.2,RIDGE-1.2),t.P(5.2,-SV/2-1.2,RIDGE+0.15))
t.panel(5.2,-SV/2-1.2,0,-1,EAVE+0.4,RIDGE-1.7,w=1.5)
# wraparound porch front + NE end: deck, paired posts, grillwork rail, roof
py=-SV/2-1.05
t.slab(1.2,py,SU-1.5,2.3,0.65,mat="stone")
t.slab(1.2,py,SU-1.2,2.5,3.85,mat="roof",thick=0.18)
for u in (-6.5,-3.8,-1.1,1.6,4.3,7.0,8.6):
    for du in (-0.17,0.17): t.box(u+du,py-1.0,0.65,3.8,0.16,0.16,"trim")
t.box(1.2,py-1.0,0.75,1.55,SU-1.8,0.10,"trim")       # Moorish grillwork rail band
t.box(SU/2+0.9,0,0.65,3.8,0.18,SV-1.0,"trim")
t.slab(SU/2+0.55,0,1.9,SV-0.6,3.85,mat="roof",thick=0.18)
# sleeping balcony 2nd floor front
t.slab(5.2,py,5.2,2.3,4.55,mat="trim",thick=0.16)
t.box(5.2,py-1.0,4.6,5.35,5.2,0.10,"trim")
for u in (2.9,7.5): t.box(u,py-1.0,3.85,6.9,0.16,0.16,"trim")
t.slab(5.2,py,5.5,2.5,7.0,mat="roof",thick=0.16)
# openings: plate glass + leaded toplights front, sash sides/rear, door centre front
t.panel(0.4,-SV/2,0,-1,0.65,3.5,w=1.35,mat="door")
for u in (-6.2,-3.4,3.6,6.8):
    t.panel(u,-SV/2,0,-1,1.05,3.35,w=1.7); t.panel(u,-SV/2,0,-1,3.45,3.95,w=1.7,mat="accent")
for u in (-6.2,-3.4,-0.6,2.2,7.4): t.panel(u,-SV/2,0,-1,4.9,7.15,w=1.1)
# east bay window (+u end, photo detail)
t.box(SU/2+0.45,-1.2,0.8,6.9,1.1,3.2,"wall")
t.panel(SU/2+1.02,-1.2,1,0,1.2,3.4,w=2.2); t.panel(SU/2+1.02,-1.2,1,0,4.9,6.7,w=2.2)
t.hip(SU/2+0.45,-1.2,1.5,3.6,6.9,7.9,over=0.2)
for u in (-6.5,-3.2,0,3.2,6.5):
    t.panel(u,SV/2,0,1,1.1,3.4,w=1.05); t.panel(u,SV/2,0,1,4.9,7.15,w=1.05)
t.panel(-SU/2,0,-1,0,0.65,3.3,w=1.2,mat="door")      # rear porch entry
t.slab(-SU/2-0.8,0,1.8,3.6,3.6,mat="roof",thick=0.16)
t.box(-3.5,1.4,8.6,11.9,0.85,0.85,"brick")           # chimney
finish(b,EAVE,11.9,
 ["Text Sec.7: c.1900 Queen Anne 2.5 stories, ashlar-faced concrete basement, lapped weatherboard, hip+jerkin-head gable roof bracketed hoods, 5-7ft wraparound front porch paired fluted posts + Moorish-arch grillwork repeated at sleeping balcony/rear porch, plate glass leaded toplights, 1-over-1 sash",
  "Photos viewed: dark weatherboard, white porch/balcony grillwork, steep jerkin-head roof, east bay, corner porch"],
 ["Footprint 20.4x8.5m strip includes porch; walls inset, porch modelled in strip. Grillwork rendered as rail bands, not individual arches",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Eave 7.6m/ridge 11.0m from 2.5-story text + photos; no Overture height")
