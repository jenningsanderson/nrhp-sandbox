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
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'8a7e2650-518f-4efd-9981-5c6a1d7eba47','version':1,
  'outline':[[-122.6808777,45.5254829],[-122.6810815,45.5254798],[-122.6810775,45.5253497],[-122.6808737,45.5253527],[-122.6808777,45.5254829]]},
]
footprints.use(FOOTPRINTS, name='Portland Buddhist Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="03001476"; AZ=305
# Evidence: 3-story unreinforced brick 45x50ft (footprint 16.2x14.7m),
# cream/white brick west main elevation recessed centre bay, red brick
# side/rear, flat roof, wood cornice oversized modillions facade only,
# belt courses each story, segmental arches; entrance south bay arched +
# bracketed portico union-jack balustrade; 1st centre/north large windows;
# upper pair(south)/pair(centre)/triple(north) both stories, fire escape
# north bay; south wall 12 segmental windows; north no upper windows,
# painted sign; east lightwell recess. Foundation raised ~4ft.
b=B(REF, wall=(0.84,0.78,0.66), roof=(0.34,0.32,0.30), trim=(0.90,0.85,0.74), accent=(0.30,0.28,0.26))
b.colors["brick"]=(0.58,0.34,0.26); b.colors["glass"]=(0.22,0.28,0.32); b.colors["stone"]=(0.62,0.60,0.56)
EAVE=12.3
b.walls(EAVE,mat="brick")
# cream west facade overlay (edge1, x~-9.5) + recessed centre bay hint
b.box("wall",-9.88,-1.65,0,EAVE,0.30,14.5)  # proud of slanted footprint west edge
b.box("trim",-10.06,-1.65,0,EAVE,0.08,4.6)  # recessed centre bay, lighter cream
band(b,0,1.15,"stone",0.10)            # raised concrete foundation
band(b,12.3,12.78,"brick",0.06)  # indep: parapet rim, render2 roof read hollow/open
b.box("roof",-1.6,-1.65,12.45,12.68,15.9,14.4)  # flat roof inset behind parapet
# belt courses + frieze + modillion cornice, west only
for h in (4.55,8.35): b.box("trim",-10.10,-1.65,h,h+0.38,0.22,14.6)
b.box("trim",-10.12,-1.65,11.55,11.95,0.24,14.6)
b.box("trim",-10.30,-1.65,12.25,12.95,0.85,15.1)   # wide overhanging cornice
for k in range(11):
    b.box("trim",-10.22,-8.3+k*1.33,11.85,12.3,0.55,0.32)  # oversized modillions
def west(y,h0,h1,w,mat="glass",arch=False):
    b.box("trim",-10.10,y,h0-0.1,h1+0.1,0.20,w+0.24)
    b.box(mat,-10.18,y,h0,h1,0.20,w)
    if arch:
        b.box("trim",-10.14,y,h1,h1+0.34,0.22,w*0.78)
        b.box(mat,-10.22,y,h1,h1+0.24,0.22,w*0.58)
# first story west: entrance south, large centre+north
west(-6.4,1.15,4.35,2.1,"door",arch=True)
west(-1.65,1.7,4.35,2.7,arch=True); west(3.2,1.7,4.35,2.7,arch=True)
for y in (-6.4,-1.65,3.2):  # pilasters flanking bays
    for dy in (-1.85,1.85): b.box("trim",-10.08,y+dy,1.1,4.55,0.20,0.42)
# upper stories identical: pair / wider pair / triple
for h0,h1 in ((5.65,7.75),(9.45,11.45)):
    for y in (-7.15,-5.65): west(y,h0,h1,0.82)
    for y in (-2.75,-0.55): west(y,h0,h1,1.05)
    for y in (1.85,3.2,4.55): west(y,h0,h1,0.82)
# portico over entrance: slab, paired brackets, union-jack balustrade
b.box("trim",-10.65,-6.4,4.62,4.85,1.7,3.6)
for dy in (-1.35,1.35): b.box("accent",-10.3,-6.4+dy,3.95,4.62,0.9,0.24)
b.box("trim",-11.45,-6.4,5.62,5.78,0.14,3.6)  # indep: open union-jack balustrade top rail only, was solid panel
b.box("trim",-11.45,-6.4,4.85,4.98,0.14,3.6)
for sgn in (1,-1):  # diagonal union-jack bars as quads in YZ plane
    y0,y1=-8.1,-4.7; z0,z1=(4.95,5.65) if sgn>0 else (5.65,4.95)
    b.quad("accent",[-11.54,z0,-y0],[-11.54,z1,-y1],[-11.54,z1+0.12,-y1],[-11.54,z0+0.12,-y0])
# fire escape north bay west
for h in (5.45,9.25):
    b.box("accent",-10.75,3.2,h,h+0.10,1.5,3.6)
    for rh in (h+0.52,h+0.98): b.box("accent",-11.45,3.2,rh,rh+0.06,0.07,3.6)  # open rail, was solid slab
    for dy in (-1.7,-0.85,0,0.85,1.7): b.box("accent",-11.45,3.2+dy,h,h+1.0,0.07,0.07)
# south wall (edge2) 12 segmental windows approx; north (0) blocked+sign; east (3) lightwell
# indep: text south = 4 east 1st + 2 east upper floors + western stair windows (12 total), not 4/4/4
panels(b,2,5,1.7,3.9,w=0.95,arch=True); panels(b,2,3,5.65,7.75,w=1.0,arch=True); panels(b,2,3,9.45,11.45,w=1.0,arch=True)
panels(b,0,2,1.7,3.9,w=1.1,arch=True)
b.box("accent",-1.6,5.85,9.2,11.3,7.5,0.14)  # faded painted sign panel north
panels(b,3,2,5.65,7.75,w=1.1); panels(b,3,2,9.45,11.45,w=1.1)
b.box("accent",6.75,-1.65,4.6,12.3,0.18,3.4) # lightwell recess shading east
finish(b,EAVE,12.95,
 ["Text Sec7: 3-story unreinforced brick 45x50ft, cream west main elevation recessed centre bay, red side/rear, flat roof, modillion wood cornice facade only, belt courses, segmental arches, raised foundation; south-bay arched entrance + bracketed portico union-jack balustrade; 1st large centre/north windows; upper pair/pair/triple identical both stories, fire escape north; south 12 segmental windows; north no upper windows + painted sign; east lightwell",
  "Photos viewed: SW/west facade, entrance portico detail, south wall, context, interiors/skylight"],
 ["East lightwell is a recess in text; footprint is rectangle so modelled as shaded recess panel, not cut",
  "Footprint 16.2m E-W vs text 50ft/15.2m - close, retained as rooted",
  "Window sash replacements (text) not distinguished"],
 az=AZ,height_note="Cornice top 12.95 vs Overture heightM 13.2, 3 stories+raised foundation")
