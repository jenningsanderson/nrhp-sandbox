#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003167 Crail Ranch Buildings -- MANUAL Tier C t2.
# Text+photos SE/NE: 1.5-story hand-hewn log home 38x17ft dovetail notches mortar
# chinking, straight gable roof (wood shingles N, asphalt S), shed dormer over
# central stair, concrete chimneys W+E ends, shed porch at front stoop, 10x17
# lean-to N frame; older 12x16 round-log cabin nearby NOT modeled (no defensible
# separate footprint; complex = main house only).
# Match: queue pt 1.9km W (nearest 43199 cabin-scale rejected); corrected envelope
# at museum coords (2110 Spotted Elk), b02963a9 68.5m2 12.2x5.9 = 38x17ft+lean-to,
# only small long rectangle near museum; museum place inside 2c16562e 517m2 Crail
# Ranch Dr condos rejected merged. Assumptive.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b02963a9-c090-4baa-8559-db3501a42edb','version':4,
  'outline':[[-111.2954828,45.2693154],[-111.2956368,45.269313],[-111.2956352,45.269262],[-111.2954812,45.2692644],[-111.2954828,45.2693154]]},
]
footprints.use(FOOTPRINTS, name='Crail Ranch Buildings')
from _big_horn_helpers import band,panels,shed_dormer
REF='82003167'; GERS='b02963a9-c090-4baa-8559-db3501a42edb'
b=B(REF,wall=(0.42,0.32,0.22),roof=(0.34,0.30,0.27),trim=(0.62,0.52,0.40),accent=(0.52,0.42,0.30))
b.colors['stone']=(0.60,0.58,0.54)
EAVE=2.95; b.walls(EAVE)
for h in (0.5,1.0,1.5,2.0,2.5): band(b,h,h+0.08,'accent',0.05)  # log courses/chinking
b.gable_roof(EAVE,5.35)
shed_dormer(b,b.cx,b.cy+1.55,'N',3.2,3.3,4.55,depth=1.45,mat='accent',nwin=2)  # JUDGE r2: dormer slab floated  # stair shed dormer
b.porch(2,width_frac=0.34,h=2.55,depth=1.5)  # front shed porch over stoop
panels(b,2,4,1.0,2.2,w=0.8,door_at=1)  # south front small windows+door
panels(b,0,3,1.0,2.2,w=0.8)  # north (lean-to zone)
panels(b,3,1,1.2,2.3,w=0.75); panels(b,1,1,1.2,2.3,w=0.75)  # gable ends
b.box('stone',b.cx-5.6,b.cy,4.2,5.9,0.55,0.55); b.box('stone',b.cx+5.6,b.cy,4.2,5.9,0.55,0.55)  # concrete chimneys both ends
finish(b,ROOT/f'models/montana/gallatin/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 82003167 Crail Ranch Buildings): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/b02963a9-c090-4baa-8559-db3501a42edb.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/b02963a9-c090-4baa-8559-db3501a42edb.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
