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
 {'gersId':'30b0d333-628a-4f4a-aa8f-455a81f36c2a','version':2,
  'outline':[[-122.6980062,45.5118614],[-122.6981654,45.5119035],[-122.6982181,45.5118095],[-122.6981966,45.5118058],[-122.6982038,45.511792],[-122.6981704,45.5117831],[-122.6981756,45.5117665],[-122.6980438,45.5117281],[-122.6980257,45.5117626],[-122.698,45.5117521],[-122.6979415,45.5118476],[-122.6979769,45.5118579],[-122.697977,45.5118606],[-122.6980065,45.5118682],[-122.6980062,45.5118614]]},
]
footprints.use(FOOTPRINTS, name='Bradley, J. S., House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="91000133"; AZ=115
# Evidence: Text Sec.7 read + Photos viewed (historic front, east front
# stairs, window detail, entry). Bradley House 1906 Craftsman, square
# volume 46x46ft 2 stories + half basement + 3rd floor in roof gables,
# clapboard 1st/2nd shingle gable ends, wood shingle roof broad eaves,
# large front porch curving to south paired columns rectangular balusters,
# rectangular bay left of front door 2 floors, polygonal bay north 2 floors,
# pair of English gables north, 1-over-1 / 6-over-1 sash leaded transoms,
# red brick foundation/chimneys/porch piers. Footprint rotated square+porch.
b=B(REF, wall=(0.72,0.66,0.56), roof=(0.40,0.34,0.27), trim=(0.90,0.86,0.78),
    accent=(0.48,0.38,0.28))
b.colors.update({"shingle":(0.60,0.52,0.42),"brick":(0.56,0.34,0.27),
                 "glass":(0.34,0.42,0.44)})
# u=ESE front-east, v=NNE; origin footprint centre; square inset from porch
t=T(b,-1.6,-0.2,-20)
SU,SV=13.6,13.6; EAVE,RIDGE=7.4,12.0
t.walls(0,0,SU,SV,1.5,mat="brick")                    # half basement
t.walls(0,0,SU,SV,EAVE,1.5,mat="wall")
t.hip(0,0,SU,SV,EAVE,RIDGE,over=0.85)                 # broad eaves
# front (+u) gable dormer volume 3rd floor + north pair of gables
def dormer(cu,cv,nu,nv,w=4.2):
    t.box(cu+nu*0.4,cv+nv*0.4,EAVE-0.3,RIDGE-1.7,w if nv else 1.6,1.6 if nv else w,"shingle")
    if nv: b.tri("shingle",t.P(cu-w/2,cv+nv*1.25,RIDGE-1.7),t.P(cu+w/2,cv+nv*1.25,RIDGE-1.7),t.P(cu,cv+nv*1.25,RIDGE+0.1))
    else: b.tri("shingle",t.P(cu+nu*1.25,cv-w/2,RIDGE-1.7),t.P(cu+nu*1.25,cv+w/2,RIDGE-1.7),t.P(cu+nu*1.25,cv,RIDGE+0.1))
    t.panel(cu+nu*1.27,cv+nv*1.27,nu,nv,EAVE+0.35,RIDGE-2.3,w=1.35)
dormer(SU/2-0.6,0,1,0,4.2)
dormer(-2.8,SV/2-0.6,0,1,3.6); dormer(2.8,SV/2-0.6,0,1,3.6)   # English pair north
dormer(0,-SV/2+0.6,0,-1,4.4)
# wraparound porch front+south: deck, paired columns brick piers, rail, roof
for face in ("front","south"):
    if face=="front":
        t.slab(SU/2+1.25,0,2.7,SV-0.6,1.35,mat="brick")
        t.slab(SU/2+1.25,0,2.9,SV-0.3,4.65,mat="roof",thick=0.2)
        for v in (-5.6,-2.8,0,2.8,5.6):
            t.box(SU/2+2.35,v,1.35,2.15,0.62,0.62,"brick")
            for dv in (-0.2,0.2): t.box(SU/2+2.35,v+dv,2.15,4.6,0.22,0.22,"trim")
        t.box(SU/2+2.35,0,1.55,2.35,0.12,SV-1.2,"trim")
    else:
        t.slab(1.5,-SV/2-1.25,10.5,2.7,1.35,mat="brick")
        t.slab(1.5,-SV/2-1.25,10.8,2.9,4.65,mat="roof",thick=0.2)
        for u in (-2.8,0.4,3.6,6.4):
            t.box(u,-SV/2-2.35,1.35,2.15,0.62,0.62,"brick")
            for du in (-0.2,0.2): t.box(u+du,-SV/2-2.35,2.15,4.6,0.22,0.22,"trim")
# entry front centre sidelights; rectangular bay left (+v) 2 floors
t.panel(SU/2,0.8,1,0,1.35,4.35,w=1.5,mat="door")
for dv in (-1.05,1.05): t.panel(SU/2,0.8+dv,1,0,1.7,4.2,w=0.5)
t.box(SU/2+0.5,4.6,1.5,7.0,1.2,3.6,"wall")
t.panel(SU/2+1.12,4.6,1,0,2.0,4.25,w=2.4); t.panel(SU/2+1.12,4.6,1,0,5.0,6.8,w=2.4)
t.panel(SU/2,-3.6,1,0,2.0,4.25,w=1.5); t.panel(SU/2,-3.6,1,0,5.0,6.8,w=1.5)
# polygonal bay north 2 floors
t.box(0,SV/2+0.65,1.5,7.0,4.2,1.5,"wall")
t.panel(0,SV/2+1.42,0,1,2.0,4.25,w=2.8); t.panel(0,SV/2+1.42,0,1,5.0,6.8,w=2.8)
for sgn in (1,-1):
    for u in (-4.6,4.6):
        t.panel(u,sgn*SV/2,0,sgn,2.0,4.25,w=1.2); t.panel(u,sgn*SV/2,0,sgn,5.0,6.8,w=1.2)
for v in (-4.2,0,4.2):
    t.panel(-SU/2,v,-1,0,2.0,4.25,w=1.2); t.panel(-SU/2,v,-1,0,5.0,6.8,w=1.2)
t.box(-3.8,-2.5,9.2,12.9,0.95,0.95,"brick"); t.box(3.6,3.8,9.2,12.6,0.9,0.9,"brick")
finish(b,EAVE,12.9,
 ["Text Sec.7: 1906 Craftsman square 46x46ft 2st+half basement+3rd in gables, clapboard/shingle gables, broad eaves, wraparound front/south porch paired columns brick piers, rectangular front bay + polygonal north bay, pair north gables, brick chimneys",
  "Photos viewed: steep gabled clapboard house high above street, paired porch columns, grouped sash"],
 ["Porch curve simplified to front+south straight runs; south kitchen extension simplified into porch run",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Eave 7.4m/ridge 12.0m from 46ft square + 3rd-floor gables; Overture heightM 6.53 below eave")
