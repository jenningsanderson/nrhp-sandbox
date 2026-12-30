# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'e41093c5-873c-44f1-b3c5-32946330eeba','version':2,
  'outline':[[-123.2674225,44.5613142],[-123.2674105,44.5613113],[-123.2673551,44.5614266],[-123.2677258,44.5615169],[-123.267785,44.5613936],[-123.2674264,44.5613062],[-123.2674225,44.5613142]]},
]
footprints.use(FOOTPRINTS, name='Willamette Valley and Coast Railroad Depot-- Corvallis')
from _oregon_helpers import T
from _oregon_finish import finish
REF="97000137"; AZ=35
# INDEPENDENT REVIEW: nomination Text+Photos cache read/viewed. Was substitute:
# description (nomination-derived): 1887 Stick/Swiss Chalet, east 35ft two-story
# front-gabled depot (ridge perp. street), west 60'8" one-story freight wing
# (ridge parallel), total width 40'3", wide overhangs/scrolled rafter tails,
# drop siding, stick band between stories N/S, inverted-picket gable trim,
# 1/1 first + 4/4 second windows, N entry porch 5x23ft, S loading platform,
# freight doors. NOT photo-reviewed; siding colour inferred.
b=B(REF,wall=(0.78,0.68,0.50),roof=(0.42,0.34,0.26),trim=(0.45,0.32,0.20),accent=(0.35,0.25,0.16))
# local frame: u east-ish along long axis, v north-ish; extents from footprint
t=T(b,b.cx,b.cy,-19)
us=[(p[0]-b.cx)*t.U[0]+(p[1]-b.cy)*t.U[1] for p in b.pts]
vs=[(p[0]-b.cx)*t.V[0]+(p[1]-b.cy)*t.V[1] for p in b.pts]
u0,u1,v0,v1=min(us),max(us),min(vs),max(vs)
W=v1-v0-1.6; vc=(v0+v1)/2          # 40'3"=12.3m building inside platform-inclusive fp
# east two-story depot (10.7m) + west one-story freight wing
t.walls(u1-5.35,vc,10.7,W,6.1); t.gable(u1-5.35,vc,10.7,W,6.1,8.7,axis="v",over=0.85)
t.walls((u0+u1-10.7)/2,vc,u1-10.7-u0,W,3.7); t.gable((u0+u1-10.7)/2,vc,u1-10.7-u0,W,3.7,5.7,axis="u",over=0.85)
# stick band + gable picket strips on depot N/S
for sgn in (1,-1):
    t.box(u1-5.35,vc+sgn*(W/2+0.06),3.15,3.75,10.7,0.12,"trim")
    for k in range(9):
        t.box(u1-9.6+k*1.05,vc+sgn*(W/2+0.06),5.6,6.05,0.16,0.12,"trim")
# openings: depot N/S two floors, freight doors N + windows S, west gable door
t.row("+v",u1-5.35,vc,10.7,W,4,0.9,2.6,w=1.0,doors=(0,1,3))  # 3 north doors (nom.)
t.row("+v",u1-5.35,vc,10.7,W,4,4.0,5.6,w=0.95)
t.row("-v",u1-5.35,vc,10.7,W,4,0.9,2.6,w=1.0,doors=(2,))
t.row("-v",u1-5.35,vc,10.7,W,4,4.0,5.6,w=0.95)
t.row("+v",(u0+u1-10.7)/2,vc,u1-10.7-u0,W,3,0,2.9,w=2.3,doors=(0,1,2))
t.row("-v",(u0+u1-10.7)/2,vc,u1-10.7-u0,W,2,0,2.9,w=2.3,doors=(0,1))  # 2 south freight doors; NO freight windows (nom./photos) - was 5 windows
t.row("-u",(u0+u1-10.7)/2,vc,u1-10.7-u0,W,1,0,2.7,w=2.0,doors=(0,))
# north entry porch (5x23ft) at depot + south loading platform full length
t.slab(u1-5.35,vc+W/2+0.8,7.0,1.6,3.1,mat="roof")
for du in (-3.2,0,3.2): t.box(u1-5.35+du,vc+W/2+1.45,0,2.95,0.18,0.18,"trim")
t.box((u0+u1)/2,vc-W/2-0.9,0,0.55,u1-u0-1,1.8,"accent")   # loading platform
t.row("+u",u1-5.35,vc,10.7,W,3,0.9,2.6,w=1.0,doors=(1,))  # render1 east gable blank
t.row("+u",u1-5.35,vc,10.7,W,3,4.0,5.6,w=0.95)
# south canopy: extended 5ft overhang over loading platform, across wing+depot
t.slab((u0+u1)/2,vc-W/2-0.85,u1-u0-0.8,1.9,3.45,mat="roof")
for du in range(-12,13,4): t.box((u0+u1)/2+du,vc-W/2-1.65,0,3.3,0.16,0.16,"trim")
# two BRICK chimneys (nom./photos): exterior south gable + interior east partition
b.colors["brick"]=(0.55,0.30,0.22)
t.box(u1-3.6,vc-W/2-0.28,0,9.3,0.95,0.6,"brick")
t.box(u1-2.2,vc+1.5,5.5,9.1,0.75,0.75,"brick")
finish(b,6.1,8.7,
 ["Nomination Text+Photos read/viewed in independent review: east 35ft two-story front-gabled depot ridge perp. street, west 60ft8 one-story freight wing ridge parallel, 40ft3 wide, wide overhangs, drop siding, stick band/picket trim N+S, 5x23ft N porch, 8ft S loading platform + extended south canopy, freight doors 3N/2S/1W and NO freight windows, two brick chimneys (exterior S + interior)",
  "Footprint ~31x13.5m vs documented ~29.2x12.3m + platform/overhangs - shape/dims agree"],
 ["Siding colour inferred from B&W photos; scrolled rafter tails/brackets simplified; heights estimated; independent review removed invented S freight windows, added S freight doors/canopy/brick chimneys, 3N+1S depot doors",
  "Render1/2 iteration in README.md"],
 materials=[{"kind":"nominationText","cache":"conflation/oregon/cache/97000137-Text.pdf"},{"kind":"nominationPhotos","cache":"conflation/oregon/cache/97000137-Photos.pdf"}],
 az=AZ,height_note="Estimated 2-story eave 6.1/ridge 8.7; Overture heightM 4.49 is wing-scale, contradicted by 2-story depot")
