#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86002949 Sandstone+Cobblestone Schools MANUAL Cobblestone main. Text+photos: Cobblestone 70x79ft 1st on 5ft raised cobble base+concrete band, central pavilion full height HIGH SCHOOL relief, paired doors, 5 1/1 +5 foundation fixed each side, end pavilions, brick diamonds, low gable (1975, orig flat), SE shed. Sandstone School (1910 hip, demolished 2025 per reports) not modeled. Match 483bca08 contains Cobblestone place 142 S Woodard; queue point 700m S erroneous; footprint merges complex, labelled.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'483bca08-7baa-41f4-994f-41ce8e4ff1ed','version':2,
  'outline':[[-109.44565,45.516742],[-109.445797,45.516575],[-109.445515,45.516453],[-109.445355,45.516635],[-109.44567,45.516771],[-109.445683,45.516756],[-109.44565,45.516742]]},
]
footprints.use(FOOTPRINTS, name='Sandstone and Cobblestone Schools')
from _big_horn_helpers import band,panels
REF='86002949';GERS='483bca08-7baa-41f4-994f-41ce8e4ff1ed'
b=B(REF,wall=(0.66,0.58,0.48),roof=(0.34,0.32,0.30),trim=(0.84,0.80,0.72),accent=(0.58,0.36,0.28))
b.colors['brick']=(0.6,0.38,0.3);b.colors['stone']=(0.62,0.57,0.5)
b.walls(6.0);band(b,0,1.5,'stone',0.12);band(b,1.5,1.85,'trim',0.1);band(b,5.55,5.95,'trim',0.1)
b.gable_roof(6.0,7.6)
b.box('wall',8,4.5,0,6.6,7,5,yaw=-0.6) # JUDGE r1 pavilion moved to NE edge3 midpoint, was inside
b.box('roof',8,4.5,6.6,7.3,7.6,5.6,yaw=-0.6)
b.box('trim',9.5,6.2,5.2,5.9,5.5,0.3,yaw=-0.6) # HIGH SCHOOL slab no lettering
for e in (0,3):
 panels(b,e,5,2.6,5.0,w=1.1);panels(b,e,5,0.35,1.25,w=0.9)
panels(b,1,4,2.6,5.0,w=1.1);panels(b,2,5,2.6,5.0,w=1.1,door_at=2);panels(b,2,5,0.35,1.25,w=0.9)
finish(b,ROOT/f'models/montana/stillwater/models-by-gers/{GERS}.gltf')

# 2026-12-29 county-package redo (86002949 — Sandstone and Cobblestone Schools): finish() above writes this
# building to a by-gers/models-by-gers path the legacy package lookup does
# not select (it would take the first county models-by-gers/*.gltf, i.e.
# another building, or fail). Also write this sculpt's own final geometry
# as candidate.gltf beside sculpt.py. Geometry and quality verdict are
# unchanged; legacy single-stage, no fabricated stages 1-2.
b.write(_Path(__file__).parent / "candidate.gltf")
