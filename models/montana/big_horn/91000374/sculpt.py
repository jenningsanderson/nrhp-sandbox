#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000374 Eder, Charles S., House, 416 W Third St, Hardin -- MANUAL bespoke.
# Evidence read/viewed 2026-12-28: Section 7 + photos (rear S gable; NE angle
# showing E sunroom + N front). 1.5-story rectangular Craftsman, clapboard +
# corner boards, shingle gable ends/dormers, side-gable front (N) with sides
# longer than front, intersecting gable over rear, N shed dormer two pairs
# 3/1, E/W dormers on rear gable, flat-roof E sunroom 6/1, centered gabled
# N vestibule, triple windows flanking vestibule, paired 6/1 elsewhere,
# two brick corbelled chimneys (central + W near front), stucco foundation.
# Match: reassigned 0fdda678 (416 address 0.2m from edge, 12.0x16.0m sides
# longer than front, E sunroom projection; nearest 9adba5ae rejected).
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'0fdda678-7466-4b1a-85fa-10ea1d2ed626','version':4,
  'outline':[[-107.6129352,45.7310485],[-107.612812,45.7310516],[-107.6128175,45.7311608],[-107.6128657,45.7311596],[-107.6128675,45.7311944],[-107.612941,45.7311926],[-107.6129392,45.7311578],[-107.6129713,45.731157],[-107.6129693,45.7311177],[-107.6129387,45.7311185],[-107.6129352,45.7310485]]},
]
footprints.use(FOOTPRINTS, name='Eder, Charles S., House')
from _oregon_tranche1_helpers import gable_prism
from _big_horn_helpers import band, panels, shed_dormer, win
REF='91000374'; GERS='0fdda678-7466-4b1a-85fa-10ea1d2ed626'
b=B(REF, wall=(0.87,0.83,0.72), roof=(0.34,0.31,0.28), trim=(0.94,0.92,0.86), accent=(0.55,0.48,0.38))
b.colors['glass']=(0.45,0.52,0.55); b.colors['stone']=(0.62,0.60,0.55); b.colors['brick']=(0.55,0.32,0.24); b.colors['door']=(0.28,0.20,0.13)  # INDEPENDENT pale sunroom glazing
EAVE,RIDGE=3.55,6.85
b.walls(EAVE,mat='wall')
band(b,0,0.7,'stone',0.07)
# rear intersecting gable (ridge N-S, S gable end per photo1) + front cross-gable (ridge E-W, N slope)
gable_prism(b,0.4,-1.6,9.8,13.6,EAVE,RIDGE,axis='y',over=0.5,gable_mat='accent')
gable_prism(b,0.4,4.6,9.8,6.4,EAVE,6.55,axis='x',over=0.5,gable_mat='accent')
# dormers: N large shed (2 pairs), E/W small on rear gable
shed_dormer(b,0.4,5.9,'N',width=5.6,z0=4.0,z1=5.85,depth=2.2,mat='accent',nwin=4)
shed_dormer(b,4.3,-2.2,'E',width=3.6,z0=4.0,z1=5.6,depth=2.0,mat='accent',nwin=2)
shed_dormer(b,-3.5,-2.2,'W',width=3.6,z0=4.0,z1=5.6,depth=2.0,mat='accent',nwin=2)
# E flat-roof sunroom: glass band + flat slab over E projection
b.box('glass',5.55,-1.2,0.75,2.75,3.9,8.4)  # render2 sunroom shortened, was full-length dark band
b.box('roof',5.55,-1.2,2.75,3.0,4.3,8.8)
for _i in range(10): b.box('door',7.58,-5.2+_i*0.95,0.75,2.75,0.21,0.21)  # INDEPENDENT: many thin dark sunroom mullions (6/1 rhythm), not white zebra stripes
b.box('door',7.58,-1.2,1.68,1.88,0.21,8.4)  # sunroom horizontal rail
b.box('wall',5.55,-1.2,0,0.75,3.9,8.4)
# N vestibule centered on front (e4 north edge x -2.5..3.2) + door + triple windows flanking
b.box('wall',0.35,7.75,0,2.75,2.0,1.3)
gable_prism(b,0.35,7.75,2.2,1.5,2.75,3.85,axis='y',over=0.25,gable_mat='accent')
b.box('door',0.35,8.45,0.05,2.35,0.95,0.16)
# INDEPENDENT: triple windows flanking vestibule per Section 7 (compressed to ML front width), was 3 singles
for _x in (-2.05,-1.55,-1.05,1.75,2.25,2.75): win(b,_x,7.38,0.95,2.55,w=0.42)
# S rear (photo1): central door + shed awning + triple windows, upper gable window
panels(b,0,5,0.95,2.55,w=0.85,door_at=2)
b.box('roof',2.7,-8.95,2.55,2.8,2.6,0.9)
win(b,0.4,-8.65,4.35,5.65,w=0.85)
# W side paired windows, E side north segment
panels(b,9,3,0.95,2.55,w=0.9); panels(b,7,2,0.95,2.55,w=0.9); panels(b,3,2,0.95,2.55,w=0.85)
# chimneys: central + W near front, corbelled caps
for x,y in [(0.4,0.6),(-3.6,5.2)]:
    b.box('brick',x,y,5.6,7.55,0.75,0.75); b.box('brick',x,y,7.4,7.7,0.95,0.95)  # render2 chimneys lowered
b.extras={'nrhpRef':REF,'overtureBuildingId':GERS,'reviewer':'independent','iterations':4,'scores':{'massingRoof':3.0,'openingsBays':3.5,'features':3.5,'materials':3.5,'footprintFit':2.5}}
finish(b,ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
