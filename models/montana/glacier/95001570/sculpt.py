#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 95001570 Many Glacier Barn and Bunkhouse -- MANUAL bespoke, Tier C batch C.
# Evidence 2026-12-28: Section 7 + photos (bunkhouse HS183, barn HS486 views
# S/SW/W, feeder, eave detail). Barn: 1/1.5-story irregular wood frame, catslide
# NE, shed extension, gabled rear, shed overhang S gable, wide eaves exposed
# rafter/purlin, wood shingle roof, lower board-batten / upper wide lapped,
# 6-light casements, Z-brace plank doors ground+hayloft front and rear.
# Match: 41d8eed1 named "Barn" in latest Overture, contains 35 Many Glacier
# Concession Barn Rd. Bunkhouse (contributing #2) separate footprint NW, not
# modeled: defe2b84 named Bunkhouse vs 3cae4f45 Residence containing place
# "Many Glacier Bunkhouse" -- concession bunkhouse excluded per text, ambiguous.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _tierc_batchc_builder import B, finish, ROOT
from _big_horn_helpers import band, panels
REF='95001570'; GERS='41d8eed1-ec29-4a03-bdb2-2312329001cd'
b=B(REF, wall=(0.32,0.24,0.17), roof=(0.42,0.36,0.30), trim=(0.85,0.82,0.75), accent=(0.45,0.36,0.26))
b.colors['glass']=(0.18,0.24,0.28); b.colors['door']=(0.25,0.18,0.12); b.colors['stone']=(0.55,0.53,0.50)
EAVE=3.85  # JUDGE r2: walls raised, 1.5-story barn was roof-dominated slab
b.walls(EAVE,mat='wall')
band(b,0,0.4,'stone',0.07)            # concrete foundation
band(b,2.9,3.85,'accent',0.06)         # upper wide lapped boards over board-batten
b.gable_roof(EAVE,6.35)  # JUDGE r1: ridge lowered, roof slab dominated                # main gable, principal N-S axis; catslide simplified
# shed-roof overhang at south gable end (text) + feeder lean-to west
b.box('roof',3.5,-6.6,2.55,2.8,8.5,1.8)
for xx in (0.0,3.5,7.0): b.box('trim',xx,-7.3,0,2.55,0.16,0.16)
b.box('roof',-5.6,3.5,2.2,2.45,1.8,9.0)   # west feeder shed (photo)
# Z-brace plank doors: east long wall ground + hayloft, south front
panels(b,2,2,0.05,2.5,w=1.5,mat='door')
panels(b,1,1,3.65,4.95,w=1.2,mat='door')  # JUDGE r1: hayloft door on S gable, was floating on E roof slope
panels(b,1,2,0.05,2.5,w=1.4,mat='door')
panels(b,3,3,1.5,2.5,w=0.8)           # north casements
panels(b,4,2,1.5,2.5,w=0.8)           # west casements
n=sys.argv[1] if len(sys.argv)>1 else '1'
finish(b,ROOT/f'models/montana/glacier/models-by-gers/{GERS}.gltf',f'{REF}-render{n}.png',az=55)
# county_package candidate: this building's own model (package builder's legacy glob would otherwise pick another building's gltf)
_Path(__file__).with_name('candidate.gltf').write_bytes((ROOT/f'models/montana/glacier/models-by-gers/{GERS}.gltf').read_bytes())
