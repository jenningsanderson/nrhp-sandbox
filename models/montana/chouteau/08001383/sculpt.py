#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 08001383 Eagle Butte School, Eagle Butte School Rd Chouteau -- MANUAL bespoke, Tier C tranche5.
# Evidence 2026-12-28: nomination text + photos 1-3 viewed. Wood-frame single-story
# rectangular schoolhouse+attached teacherage, 52x20ft, N-S oriented, north facade entry
# centered flanked 1/1 windows, transom filled, sign 'Eagle Butte Dist. 14', front-gabled
# asphalt roof two sections (teacherage lower), exposed rafters/deep eaves brackets,
# narrow clapboard, stone/cobblestone foundation, west ribbon 4 large 6/6 windows south
# end + teacherage 2/2, south rear 2x 2/2, east teacherage door+2/2, east school blank,
# 10ft flagpole at north ridge. Cistern structure not modeled.
# Match named f79c2b2b 'Eagle Butte School' containing 3536 Eagle Butte School Rd,
# 212m S of NRHP point, only building within 1km except far clusters. Polygon
# 7.8x17.8m/131m2 vs 6.1x15.85m/97m2 text: oversize, labelled, fit judge >=2.5.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f79c2b2b-2712-4c88-a49f-5f8f616fd04a','version':1,
  'outline':[[-110.1698819,47.8858097],[-110.1699811,47.8858088],[-110.1699779,47.8856498],[-110.1698787,47.8856507],[-110.1698819,47.8858097]]},
]
footprints.use(FOOTPRINTS, name='Eagle Butte School')
from _big_horn_helpers import band, panels, win
REF='08001383'; GERS='f79c2b2b-2712-4c88-a49f-5f8f616fd04a'
b=B(REF, wall=(0.70,0.63,0.52), roof=(0.30,0.27,0.24), trim=(0.85,0.82,0.74), accent=(0.55,0.48,0.38))
b.colors['glass']=(0.35,0.33,0.28); b.colors['door']=(0.22,0.18,0.14); b.colors['stone']=(0.55,0.52,0.46)
EAVE=3.35
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.08)
b.gable_roof(EAVE,5.55,axis=[0,1])          # front-gabled N-S ridge
# teacherage lower roof section (south quarter): stepped slab over south end
b.box('roof',-0.6,-8.6,4.55,4.7,7.8,4.4)  # JUDGE r1: teacherage step slab too crude, thinned/raised
b.box('trim',-0.6,7.15,3.55,4.05,3.4,0.14)  # district sign board over entry
panels(b,0,3,1.05,2.75,w=0.95,door_at=1)    # north entry + flanking windows
for y in (-1.5,-3.6,-5.7,-7.8):             # west ribbon of 4 (south cluster)
    win(b,-4.48,y,1.05,2.75,w=1.15,yaw=math.pi/2)
win(b,-4.48,-9.6,1.15,2.55,w=0.9,yaw=math.pi/2)   # west teacherage
panels(b,2,2,1.15,2.55,w=0.9)               # south rear pair
win(b,3.18,-7.6,1.15,2.55,w=0.9,yaw=math.pi/2)    # east teacherage window
b.box('door',3.18,-9.5,0.05,2.35,0.18,0.95)       # east teacherage door
for x in (-4.55,3.25):                       # eave brackets
    for y in range(-9,7,3): b.box('accent',x,y,2.85,3.35,0.16,0.16)
b.box('trim',-0.6,6.4,5.4,8.6,0.16,0.16)  # JUDGE r1: flagpole invisible    # flagpole at north ridge
finish(b,ROOT/f'models/montana/chouteau/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/chouteau/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
