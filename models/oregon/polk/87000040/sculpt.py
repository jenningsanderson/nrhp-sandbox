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
 {'gersId':'ec0fb0b0-30ff-4633-b644-1f01ed58a51e','version':2,
  'outline':[[-123.1878414,44.8513037],[-123.1876805,44.8513064],[-123.1876836,44.8513976],[-123.187894,44.8513941],[-123.1878949,44.8514207],[-123.1880062,44.8514188],[-123.1880017,44.8512858],[-123.1878409,44.8512885],[-123.1878414,44.8513037]]},
]
footprints.use(FOOTPRINTS, name="Saint Patrick's Roman Catholic Church")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="87000040"; AZ=35
# Evidence: 1874 church, 1910 Georgian remodel: wood frame, horizontal shiplap,
# elongated E-W, gabled transept, bungalow priest quarters west/rear, composition
# gable roofs, elongated arched multi-light yellow Cathedral-glass windows
# (3/side nave, 1/transept end), square tower projecting from east front in 4
# sections, 16-light square windows top section, octagonal belfry, bell dome+cross.
# Photos viewed: white siding, dark steep roof, tower dominates east front.
b=B(REF, wall=(0.92,0.90,0.84), roof=(0.30,0.28,0.26), trim=(0.96,0.95,0.90), accent=(0.45,0.40,0.35))
b.colors["glass"]=(0.72,0.60,0.32); b.colors["brick"]=(0.55,0.32,0.24); b.colors["stone"]=(0.60,0.58,0.54)
b.walls(5.0)                                   # footprint-rooted nave+transept+quarters
band(b,0.0,0.55,"stone",0.06)                  # skirting/water table
gable_prism(b,0.8,0.45,26.5,11.6,5.0,8.5,axis="x")      # main nave roof E-W
gable_prism(b,-5.0,0.7,5.2,13.6,4.8,7.3,axis="y")       # gabled transept cross roof
gable_prism(b,-8.0,4.6,9.0,7.6,3.4,5.3,axis="x")        # bungalow quarters, lower
panels(b,0,3,1.1,4.1,w=1.15,arch=True)         # south nave: 3 arched (text)
panels(b,2,3,1.1,4.1,w=1.15,arch=True)         # north nave: 3 arched
panels(b,6,3,1.0,2.9,w=1.0)                    # quarters south 1/1 sash
b.porch(6,width_frac=0.85,h=3.0,depth=1.7)     # full-length recessed south porch, turned posts
panels(b,4,3,1.0,2.9,w=1.0)                    # quarters north
panels(b,5,2,1.0,3.0,w=1.0)                    # west end
panels(b,1,2,1.1,4.0,w=1.1,arch=True)          # east front flanking tower
b.box("brick",-6.0,6.2,4.5,7.7,0.65,0.65)  # indep: less dominant vs photo        # tall corbelled furnace chimney (text)
b.box("brick",-9.0,4.6,4.2,6.2,0.7,0.7)        # shorter quarters chimney at ridge
# Square bell tower projecting from east front, four sections (text/photo)
tx,ty=13.1,0.45
b.box("wall",tx,ty,0,9.8,3.5,3.5)
for h in (3.2,6.7,9.35): b.box("trim",tx,ty,h,h+0.32,3.85,3.85)  # entablature/belt/dentil cornices
b.box("door",tx+1.82,ty,0.05,2.9,0.18,1.7)     # double doors in tower base
b.box("trim",tx+1.80,ty,3.7,6.25,0.16,1.35)    # arched tower window trim
b.box("glass",tx+1.88,ty,3.85,6.1,0.16,1.1)
b.box("glass",tx+1.82,ty,7.35,8.65,0.16,1.25)  # 16-light square window, east face
b.box("glass",tx,ty+1.82,7.35,8.65,1.25,0.16)
b.box("glass",tx,ty-1.82,7.35,8.65,1.25,0.16)
prism(b,tx,ty,1.85,9.85,12.35,mat="trim",n=8)   # indep: taller octagonal belfry (photo)
for dx,dy,sx,sy in [(1.78,0,0.18,1.15),(-1.78,0,0.18,1.15),(0,1.78,1.15,0.18),(0,-1.78,1.15,0.18)]:
    b.box("accent",tx+dx,ty+dy,10.15,12.15,sx,sy)  # indep: large dark arched belfry openings
prism(b,tx,ty,2.05,12.35,12.65,mat="trim",n=8)
cone(b,tx,ty,1.80,12.65,14.35,mat="roof",n=8)    # indep: small octagonal bell cap, not large cone
b.box("accent",tx,ty,14.35,15.45,0.20,0.20); b.box("accent",tx,ty,14.95,15.15,1.0,0.20)  # readable Latin cross
finish(b,5.0,15.45,
 ["Text: 1874/1910 Georgian remodel; shiplap wood frame; elongated E-W nave + gabled transept + west bungalow quarters; composition gable roofs; 3 arched Cathedral-glass bays/side, 1/transept end; square 4-section east tower, octagonal belfry, bell dome, Latin cross; brick chimneys; south porch turned posts",
  "Nomination photos viewed (8pp): white siding, steep dark roof, dominant east tower, arched nave windows, lower quarters west"],
 ["Overture heightM 3.47 contradicted by photos/text (original steeple 50ft); heights estimated from photo proportions",
  "Transept/quarters roof intersections simplified where they merge into nave roof"],
 az=AZ,height_note="Overture 3.47m rejected as roof-mean; eave 5.0/total 14.55 from text+photo proportions")
