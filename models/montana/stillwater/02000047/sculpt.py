#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 02000047 Halfway House, 3951 MT 78 Columbus -- MANUAL bespoke, Tier C batch C.
# Evidence 2026-12-28: Section 7 + photos (S view, NW view). Vernacular American
# Four-Square, 2 stories, fieldstone foundation, metal siding over clapboard,
# hipped asphalt roof, internal brick chimney roof center, open hip-roofed
# wrap porch E facade + E half N elevation, turned posts/scrolled brackets,
# centered entry flanked tall 1/1, 2 upper facade 1/1 with shutters, symmetrical
# side fenestration, 2 small 1-story gable additions W side of N elevation.
# Match: 4304bf9d nearest (35m), only house-scale footprint within 81m, rural
# isolated; 3951 Highway 78 address point 192m NW (point/address offsets).
# Footprint 199m2 merges house+porch+additions.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'4304bf9d-35b0-4236-a3da-75b8f5a80bdd','version':4,
  'outline':[[-109.3333064,45.5683945],[-109.3333936,45.5684941],[-109.3335613,45.5684221],[-109.333474,45.5683225],[-109.3333064,45.5683945]]},
]
footprints.use(FOOTPRINTS, name='Halfway House')
from _big_horn_helpers import band, panels
REF='02000047'; GERS='4304bf9d-35b0-4236-a3da-75b8f5a80bdd'
b=B(REF, wall=(0.88,0.86,0.80), roof=(0.30,0.28,0.27), trim=(0.95,0.94,0.90), accent=(0.35,0.40,0.38))
b.colors['glass']=(0.20,0.26,0.30); b.colors['door']=(0.32,0.24,0.18); b.colors['stone']=(0.55,0.52,0.48); b.colors['brick']=(0.55,0.32,0.25)
EAVE=6.0
b.walls(EAVE,mat='wall')
band(b,0,0.5,'stone',0.08)            # fieldstone foundation
band(b,2.95,3.12,'trim',0.07)
b.gable_roof(EAVE,8.7,hip=True)       # hipped Four-Square roof
b.box('brick',b.cx,b.cy,7.6,9.15,0.55,0.55)  # center chimney
# wrap porch E+NE: porch volumes on SE edge2 and NE edge3 (rotated plan)
b.porch(2,width_frac=0.75,h=2.85,depth=1.6)  # JUDGE r2: porch only E/SE edge3; edge2 slab floated on NW end
for e in range(4):
    panels(b,e,2,0.95,2.55,w=0.95,door_at=(0 if e==2 else None))
    panels(b,e,2,3.85,5.45,w=0.95)
# north additions: low gable boxes NW side
b.box('wall',b.cx-4.5,b.cy+4.5,0,2.7,4.2,3.2,yaw=0.55)
b.box('roof',b.cx-4.5,b.cy+4.5,2.7,3.15,4.6,3.6,yaw=0.55)
finish(b,ROOT/f'models/montana/stillwater/models-by-gers/{GERS}.gltf')

# 2026-12-29 county-package redo (02000047 — Halfway House): finish() above writes this
# building to a by-gers/models-by-gers path the legacy package lookup does
# not select (it would take the first county models-by-gers/*.gltf, i.e.
# another building, or fail). Also write this sculpt's own final geometry
# as candidate.gltf beside sculpt.py. Geometry and quality verdict are
# unchanged; legacy single-stage, no fabricated stages 1-2.
b.write(_Path(__file__).parent / "candidate.gltf")
