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
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'6901739b-34ef-4f5c-a2b3-1d51c4f54bf6','version':3,
  'outline':[[-123.2795391,44.6603839],[-123.2796001,44.6604044],[-123.2796334,44.6603543],[-123.2797405,44.6603903],[-123.2797723,44.6603425],[-123.2796042,44.6602859],[-123.2795391,44.6603839]]},
]
footprints.use(FOOTPRINTS, name='Soap Creek School')
from _oregon_helpers import T
from _oregon_finish import finish
REF="91000803"; AZ=295
# Evidence (text read, photos viewed): Soap Creek School, one-story
# one-room wooden vernacular school, 28'2 x 18'2 (8.6x5.5m) excl.
# porches, cedar shiplap painted red w/ white trim, cedar shingle gable
# roof open eaves, bell-tower w/ pointed shingle roof + wood louvres
# 4 sides, front (west) porch w/ shingle roof, railings, 6 steps, door
# 5-panel; south side five tall narrow 4/4 double-hung windows in a
# bank; back (east) open porch on 3 posts attached to detached woodshed;
# brackets under eaves. Photos: dark red walls, white trim/railings,
# full-width front porch, small square bell tower at front ridge.
# FOOTPRINT MISMATCH: queue polygon is an 18.5x13.1m hexagon, 120m2 -
# ~2.5x school area, evidently merging school+porches+woodshed. School
# modelled at true text dimensions rooted at footprint centroid,
# long axis E-W per text (front west); HELD for footprint rematch.
b=B(REF, wall=(0.52,0.17,0.13), roof=(0.42,0.38,0.34), trim=(0.92,0.90,0.85), accent=(0.35,0.12,0.10))
b.colors["glass"]=(0.30,0.38,0.42); b.colors["stone"]=(0.55,0.53,0.50)
t=T(b, b.cx, b.cy, 0)   # u=east (long axis), v=north; front gable at -u (west)
EAVE=3.35; RIDGE=5.15
t.box(0,0,0,0.45,8.8,5.7,mat="stone")            # poured concrete foundation
t.walls(0,0,8.6,5.5,EAVE,h0=0.4,mat="wall")      # red shiplap
t.gable(0,0,8.6,5.5,EAVE,RIDGE,axis="u",over=0.45,gable_mat="wall")
# south bank of five tall windows at TEXT bank size (15'0 wide x 6'6 high,
# centred) -- independent review: render2 bank spanned nearly whole wall
# and added two tall NORTH windows; text/inventory: no north windows in
# main room, only small ante-room windows at west end (both sides).
for k in range(5):
    t.panel(-1.83+k*0.915,-2.75,0,-1,0.95,2.93,w=0.60)
t.panel(-3.55,-2.75,0,-1,1.35,2.55,w=0.62)   # south ante-room window (text/photo)
t.panel(-3.55,2.75,0,1,1.35,2.55,w=0.62)     # north ante-room window (text)
t.row("-u",0,0,8.6,5.5,1,0.05,2.15,w=0.85,doors=(0,))   # front door
# front (west) porch: full width, shed shingle roof, posts, railing, steps
t.slab(-5.15,0,1.9,5.5,2.95,mat="roof",thick=0.14)
for v in (-2.55,2.55):
    t.box(-5.95,v,0.55,2.9,0.24,0.24,mat="trim")
    t.box(-5.95,v*0.62,1.15,1.28,0.08,1.9,mat="trim")   # railing top rail
    for k in range(5):
        t.box(-5.95,v*0.62-0.8+k*0.4,0.6,1.15,0.06,0.06,mat="trim")
t.box(-5.15,0,0.45,0.58,1.9,5.5,mat="trim")              # porch floor
for i in range(4):                                        # steps (photo: 6, slope)
    t.box(-6.35-i*0.28,0,0.42-i*0.13,0.55-i*0.13,0.3,1.7,mat="trim")
# back (east) open porch on posts (text), woodshed omitted (detached)
t.slab(5.0,0,1.5,4.6,2.8,mat="roof",thick=0.13)
for v in (-2.1,0,2.1): t.box(5.65,v,0,2.75,0.14,0.14,mat="trim")
t.row("+u",0,0,8.6,5.5,1,0.05,2.1,w=0.8,doors=(0,))
# bell tower at front ridge: shiplap, louvres 4 sides, pointed shingle cap
t.box(-3.55,0,RIDGE-0.55,RIDGE+0.75,1.05,1.05,mat="wall")
for nu,nv in ((1,0),(-1,0),(0,1),(0,-1)):
    t.panel(-3.55,0,nu,nv,RIDGE-0.25,RIDGE+0.6,w=0.78,mat="trim")
t.pyramid(-3.55,0,1.35,1.35,RIDGE+0.75,RIDGE+1.65,mat="roof")
# eave brackets (text: 3 each east/west) simplified at gable eaves
for u in (-4.35,4.35):
    for v in (-1.8,0,1.8): t.box(u,v,EAVE-0.42,EAVE-0.05,0.12,0.12,mat="trim")
# brick chimney through roof (text, plaster-covered)
t.box(1.6,0,RIDGE-1.2,RIDGE+0.45,0.45,0.45,mat="stone")
finish(b, EAVE, RIDGE+1.65,
 ["Text: 28'2x18'2 one-room wood school, cedar shiplap red/white trim, cedar shingle gable open eaves, bell-tower pointed shingle roof + louvres 4 sides, west front porch railings/6 steps/5-panel door, south bank of five tall 4/4 windows, east back porch on 3 posts, concrete foundation, eave brackets, plastered brick chimney",
  "Photos viewed: dark red walls, white trim, full-width front porch w/ railings+steps, small louvred bell tower w/ pyramidal cap at front ridge, south window bank"],
 ["HELD: queue footprint 18.5x13.1m hexagon 120m2 merges school+porches+woodshed (~2.5x true 47m2); school modelled at text dimensions at footprint centroid, not footprint-shaped",
  "Detached woodshed/outhouses (contributing) not modelled - single GERS packet is school only",
  "Eave/ridge from 10'3 interior ceiling + photo proportion"],
 held=True, held_reason="footprint hexagon merges school+porches+woodshed, 2.5x true area; rematch to school-only footprint",
 mismatch="queue area 120m2 vs text school 8.6x5.5=47m2 excl porches",
 az=AZ, height_note="Interior ceiling 10'3 in text; Overture 3.73 approx eave")
