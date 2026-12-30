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
 {'gersId':'d1a47d9d-30e2-47d4-b273-8092c265a23f','version':2,
  'outline':[[-123.37487,44.541573],[-123.374867,44.541696],[-123.374908,44.541696],[-123.374907,44.541734],[-123.375054,44.541736],[-123.375055,44.541677],[-123.375031,44.541676],[-123.375034,44.541575],[-123.37487,44.541573]]},
]
footprints.use(FOOTPRINTS, name='Bethers, George W., House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="97000590"; AZ=18
# Evidence: Text Sec.7 read + Photos viewed (south front restoration, west+
# south, east window detail). Bethers House c.1873/1900 Gothic Revival
# vernacular, 2-story box construction cross-gable steep roof, drop siding,
# corrugated aluminum roof, concrete/log foundation, front (south) gable
# diamond window, boxed eaves, large porch south+east (1900, to be restored;
# absent/dilapidated in 1996 photos - modelled as described historic form),
# centre picture window ground south, 1-over-1 sash, corbelled chimney
# centre ridge, NE entry. Footprint main south block + north-west wing.
b=B(REF, wall=(0.72,0.68,0.60), roof=(0.55,0.55,0.53), trim=(0.90,0.87,0.80),
    accent=(0.45,0.38,0.30))
b.colors.update({"brick":(0.54,0.36,0.29),"glass":(0.32,0.40,0.44),
                 "conc":(0.60,0.58,0.54)})
# u=east v=north front south=-v; main block centre
t=T(b,-0.2,-2.8,0)
SU,SV=13.6,13.4; EAVE,RIDGE=5.9,9.6
t.walls(0,0,SU,SV,0.8,mat="conc")
t.walls(0,0,SU,SV,EAVE,0.8,mat="wall")
t.gable(0,0,SU,SV,EAVE,RIDGE,axis="u",over=0.45)      # steep side-gable main
# front cross gable south centre + diamond window
t.box(0,-SV/2+0.9,EAVE-0.1,RIDGE-1.5,5.2,2.2,"wall")
b.tri("wall",t.P(-2.6,-SV/2-0.25,EAVE+1.9),t.P(2.6,-SV/2-0.25,EAVE+1.9),t.P(0,-SV/2-0.25,RIDGE+0.1))
for sgn in (1,-1):
    b.quad("roof",t.P(sgn*2.9,-SV/2-0.45,EAVE+1.8),t.P(sgn*2.9,0.5,EAVE+1.8),
           t.P(0,0.5,RIDGE+0.15),t.P(0,-SV/2-0.45,RIDGE+0.15))
# diamond window in front gable
b.tri("glass",t.P(0,-SV/2-0.34,RIDGE-0.55),t.P(0.42,-SV/2-0.34,RIDGE-1.15),t.P(0,-SV/2-0.34,RIDGE-1.75))
b.tri("glass",t.P(0,-SV/2-0.34,RIDGE-0.55),t.P(-0.42,-SV/2-0.34,RIDGE-1.15),t.P(0,-SV/2-0.34,RIDGE-1.75))
t.panel(0,-SV/2,0,-1,3.6,5.5,w=1.0)                  # centre 2nd sash
t.panel(0,-SV/2,0,-1,1.15,3.15,w=1.9)                # picture window
for u in (-4.6,4.6):
    t.panel(u,-SV/2,0,-1,1.3,3.1,w=0.95); t.panel(u,-SV/2,0,-1,3.7,5.5,w=0.95)
# porch south + east (1900 form described; absent in 1996 photos)
t.slab(0,-SV/2-1.15,SU+0.6,2.5,0.55,mat="conc")
t.slab(0,-SV/2-1.15,SU+0.8,2.7,3.35,mat="roof",thick=0.16)
for u in (-6.4,-3.2,0,3.2,6.4): t.box(u,-SV/2-2.25,0.55,3.3,0.20,0.20,"trim")
t.slab(SU/2+1.15,-2.0,2.5,9.0,0.55,mat="conc")
t.slab(SU/2+1.15,-2.0,2.7,9.2,3.35,mat="roof",thick=0.16)
for v in (-6.0,-2.0,2.0): t.box(SU/2+2.25,v,0.55,3.3,0.20,0.20,"trim")
t.panel(-2.6,-SV/2,0,-1,0.55,2.95,w=1.1,mat="door")
# east/west sash pairs, north wing
for sgn in (1,-1):
    for v in (-3.8,0.4,4.2):
        t.panel(sgn*SU/2,v,sgn,0,1.3,3.1,w=0.95); t.panel(sgn*SU/2,v,sgn,0,3.7,5.5,w=0.95)
w=T(b,-2.0,6.2,0)                                     # north footprint wing
w.walls(0,0,11.4,4.6,4.9,mat="wall"); w.gable(0,0,11.4,4.6,4.9,7.0,axis="u",over=0.4)
for u in (-3.8,0,3.8): w.panel(u,2.3,0,1,1.2,3.2,w=0.95)
w.panel(5.7,0,1,0,0.05,2.7,w=1.05,mat="door")         # NE entry (text)
t.box(0,0,RIDGE-0.7,RIDGE+1.15,0.85,0.85,"brick")     # corbelled centre chimney
t.box(0,0,RIDGE+0.85,RIDGE+1.15,1.05,1.05,"brick")
finish(b,EAVE,RIDGE+1.15,
 ["Text Sec.7: 2-story box-construction Gothic vernacular cross-gable steep roof, drop siding, corrugated roof, front gable diamond window, boxed eaves, porch south+east (1900), centre picture window, 1-over-1 sash, corbelled ridge chimney, NE entry",
  "Photos viewed: steep cross-gabled weatherboard house south front, diamond gable window, dilapidated/no porch in 1996"],
 ["Porch modelled in described 1900 historic form though absent in 1996 restoration photos - labelled inference; north wing roof form from footprint+photos",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Eave 5.9m/ridge 9.6m steep pitch from photos (Overture heightM 4.0 is below eave, unused)")
