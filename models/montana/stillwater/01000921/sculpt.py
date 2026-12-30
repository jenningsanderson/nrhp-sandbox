#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 01000921 Torgrimson Place MANUAL log house only. Text+photos: 1st hewn log half-dovetail mortar chink, L 33x40ft, steep hipped asphalt extended eaves, brick chimney each ridge, S entry porch frame slab-log hip 9/9 slider, paired 2/2, root cellar/bunkhouse/machine shed/dairy barn not modeled. Match 3c17fb29 contains 467 W Rosebud assumptive; fb32 N ag building rejected.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'3c17fb29-52c3-484c-b25c-cca07736ceea','version':4,
  'outline':[[-109.5474166,45.3947532],[-109.5474459,45.3946578],[-109.5472857,45.3946336],[-109.5472564,45.394729],[-109.5474166,45.3947532]]},
]
footprints.use(FOOTPRINTS, name='Torgrimson Place')
from _big_horn_helpers import band,panels
REF='01000921';GERS='3c17fb29-52c3-484c-b25c-cca07736ceea'
b=B(REF,wall=(0.48,0.36,0.25),roof=(0.32,0.30,0.28),trim=(0.85,0.80,0.70),accent=(0.38,0.28,0.20))
b.colors['brick']=(0.58,0.34,0.27);b.colors['stone']=(0.6,0.57,0.5)
b.walls(3.2)
for h in (0.8,1.6,2.4): band(b,h,h+0.09,'accent',0.05) # log courses
band(b,0,0.4,'stone',0.08);b.gable_roof(3.2,5.6,hip=True)
b.porch(1,width_frac=0.35,h=2.6,depth=1.5)
panels(b,1,3,0.9,2.3,w=0.9,door_at=1);panels(b,3,3,0.9,2.3,w=0.9)
panels(b,0,2,0.9,2.3,w=0.9,door_at=0);panels(b,2,2,0.9,2.3,w=0.9)
b.chimney(-2,0,h=5.9);b.chimney(3,-1,h=5.9)
finish(b,ROOT/f'models/montana/stillwater/models-by-gers/{GERS}.gltf')

# 2026-12-29 county-package redo (01000921 — Torgrimson Place): finish() above writes this
# building to a by-gers/models-by-gers path the legacy package lookup does
# not select (it would take the first county models-by-gers/*.gltf, i.e.
# another building, or fail). Also write this sculpt's own final geometry
# as candidate.gltf beside sculpt.py. Geometry and quality verdict are
# unchanged; legacy single-stage, no fabricated stages 1-2.
b.write(_Path(__file__).parent / "candidate.gltf")
