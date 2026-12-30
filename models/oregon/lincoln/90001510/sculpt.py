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
 {'gersId':'81c97ad8-2258-4858-827e-f8bd4785bf14','version':3,
  'outline':[[-123.9355994,44.6207273],[-123.9357249,44.620728],[-123.9357598,44.6207283],[-123.9357601,44.6207007],[-123.9357605,44.6206731],[-123.9357909,44.6206733],[-123.9357918,44.6206015],[-123.9355608,44.6206001],[-123.9355607,44.6206092],[-123.9355445,44.6206091],[-123.9355438,44.620663],[-123.93556,44.6206631],[-123.9355599,44.6206719],[-123.9356001,44.6206721],[-123.9355994,44.6207273]]},
]
footprints.use(FOOTPRINTS, name="St. John's Episcopal Church")
from _oregon_helpers import T
from _oregon_tranche1_helpers import cone, prism
from _oregon_finish import finish
REF="90001510"; AZ=35
# Evidence: Text Sec.7 read + Photos viewed (east/front, south, west+south,
# west+north, west). St John's Episcopal 1937, Ellis Lawrence, Historic Period
# Gothic, 2 stories + bell tower/steeple, unpainted wood shingle siding,
# clipped-gable (jerkinhead) shingle roof, 6 Gothic-arched leaded windows on
# south 2nd story (north similar), square multi-pane 1st-story windows, east
# main entrance under arched board-and-batten gabled portico with red Gothic
# door, west rear: shingle lower / board-and-batten upper gable, bright red
# wooden cross, recessed central door + small window, shingled steeple above
# west roof line; 1948 one-story north addition.
# Footprint: main church is the south strip x[-11.4,6.9] y[-7.7,0.2] with east
# portico bump x[6.9,8.2]; north lobe x[-8.9,3.8] y[0.3,6.5] is the 1948
# addition (possibly merged with rectory link) modelled low as described.
b=B(REF, wall=(0.52,0.44,0.36), roof=(0.40,0.34,0.28), trim=(0.90,0.87,0.80),
    accent=(0.62,0.16,0.12))
b.colors.update({"batten":(0.85,0.82,0.74),"red":(0.65,0.15,0.11),
                 "glass":(0.42,0.46,0.50)})
# u=east, v=north; origin at main church centre
t=T(b,-2.25,-3.75,0)
SU,SV=18.3,7.9; EAVE,RIDGE=5.3,9.4
t.walls(0,0,SU,SV,EAVE,mat="wall")
# clipped-gable roof: segmented slopes, ridge shortened, hip clips at ends
for k in range(8):
    u0,u1=-SU/2-0.35+k*(SU+0.7)/8,-SU/2-0.35+(k+1)*(SU+0.7)/8
    for sgn in (1,-1):
        b.quad("roof",t.P(u0,sgn*(SV/2+0.35),EAVE),t.P(u1,sgn*(SV/2+0.35),EAVE),
               t.P(u1*0.88,0,RIDGE),t.P(u0*0.88,0,RIDGE))
for sgn in (1,-1):  # gable infill: west upper board-and-batten (Text+photo #5),
    # east shingled surface behind portico (Text Sec.7 + photo #1) -- render2
    # wrongly made the east gable a giant cream batten triangle (indep. review)
    mat="batten" if sgn<0 else "wall"
    b.tri(mat,t.P(sgn*SU/2,-SV/2,EAVE),t.P(sgn*SU/2,SV/2,EAVE),t.P(sgn*SU/2*0.88,0,RIDGE))
    b.quad("roof",t.P(sgn*(SU/2+0.35),-SV/2-0.35,EAVE),t.P(sgn*(SU/2+0.35),SV/2+0.35,EAVE),
           t.P(sgn*SU/2*0.88,0,RIDGE),t.P(sgn*SU/2*0.88,0,RIDGE))
# south (-v): 6 Gothic arched windows upper, square windows lower (text/photo)
for u in (-7.4,-4.7,-2.0,0.7,3.4,6.1):
    t.panel(u,-SV/2,0,-1,2.9,4.85,w=0.85,arch=True)
for u in (-6.0,-2.6,0.8,4.2):
    t.panel(u,-SV/2,0,-1,0.85,2.0,w=1.0)
# north (+v): arched chapel windows above addition roof, square below at ends
for u in (-7.4,-4.7,-2.0,0.7,3.4,6.1):
    t.panel(u,SV/2,0,1,2.9,4.85,w=0.85,arch=True)
t.panel(7.6,SV/2,0,1,0.85,2.0,w=1.0)
# east entrance portico: white board-and-batten, gabled, red Gothic door
t.box(SU/2+0.85,0,0,5.3,1.9,3.0,"batten")
t.gable(SU/2+0.85,0,1.9,3.0,5.3,7.3,axis="u",over=0.3,gable_mat="batten")
t.panel(SU/2+1.82,0,1,0,0.05,3.85,w=1.75,arch=True,mat="trim")  # pointed-arch surround
t.panel(SU/2+1.88,0,1,0,0.05,3.6,w=1.30,arch=True,mat="red")
# west rear: recessed central door, small window north, red cross on gable
t.panel(-SU/2,0,-1,0,0.05,2.6,w=1.15,mat="door")
t.panel(-SU/2,2.3,-1,0,1.1,2.2,w=0.85)
t.box(-SU/2-0.12,0,5.7,7.5,0.14,0.16,"red")
t.box(-SU/2-0.12,0,6.85,7.01,0.14,1.0,"red")
# steeple at west ridge end: shingled tapered spire, louvered base, cross
su_=-SU/2+1.1
t.box(su_,0,RIDGE-1.3,RIDGE+0.5,1.7,1.7,"wall")
for nu,nv,cu,cv in [(1,0,su_+0.86,0),(-1,0,su_-0.86,0),(0,1,su_,0.86),(0,-1,su_,-0.86)]:
    t.panel(cu,cv,nu,nv,RIDGE-0.75,RIDGE+0.3,w=0.7,arch=True,mat="door")
p=t.pt(su_,0); cone(b,p[0],p[1],1.35,RIDGE+0.5,RIDGE+3.6,mat="roof",n=8)
t.box(su_,0,RIDGE+3.55,RIDGE+4.35,0.1,0.1,"trim")
t.box(su_,0,RIDGE+4.0,RIDGE+4.1,0.55,0.1,"trim")
t.box(su_,0,RIDGE+4.0,RIDGE+4.1,0.1,0.55,"trim")
# 1948 one-story north addition (footprint north lobe), shingle-clad, low gable
a=T(b,-2.55,3.4,0)   # x[-8.9,3.8], y[0.3,6.5] in footprint coords
a.walls(0,0,12.7,6.2,2.9,mat="wall")
a.gable(0,0,12.7,6.2,2.9,4.35,axis="u",over=0.3)
for u in (-4.5,-1.5,1.5,4.5):
    a.panel(u,3.1,0,1,1.0,2.3,w=1.15)
a.panel(-6.35,0,-1,0,0.05,2.35,w=1.05,mat="door")   # west entrance (text)
a.panel(-6.35,1.9,-1,0,1.0,2.2,w=0.95)
a.panel(-6.35,-1.9,-1,0,1.0,2.2,w=0.95)  # two west windows (Text)
a.panel(6.35,0,1,0,1.0,2.3,w=1.1)
finish(b,EAVE,RIDGE+4.35,
 ["Text Sec.7: 1937 Ellis Lawrence Historic Period Gothic, 2 stories + bell tower, unpainted wood shingle siding, clipped-gable shingle roof, 6 Gothic-arched leaded windows south 2nd story (north similar), square multi-pane 1st-story windows, east arched board-and-batten portico with red Gothic door, west board-and-batten upper gable with bright red cross + recessed door, shingled steeple at west roof line, 1948 one-story north addition",
  "Photos viewed: steep shingled roof, white east portico gable, arched side windows, west gable cross, tapered shingled spire"],
 ["North footprint lobe modelled as the described 1948 one-story addition; if it also merges the rectory/link, that portion is simplified to the addition form - main church strip + east portico bump in footprint are unambiguous",
  "Steeple height from photo proportions; Overture heightM 4.81 is below eave and not used",
  "Render1->2 iteration recorded in README.md"],
 mismatch={"note":"main church = south strip 18.3x7.9m + east portico bump; north lobe 12.7x6.2m modelled as 1948 addition, possible rectory merge simplified"},
 az=AZ,height_note="Eave 5.3m/ridge 9.4m from 2-story text + photo pitch; spire+cross top 13.75m from photos")
