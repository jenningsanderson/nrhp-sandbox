#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 01001014 Eagle Guard Station -- MANUAL bespoke, Tier C t3 WEST.
# Evidence: text+photos. 1-story 3-room log cabin 46x14.5ft, unpeeled logs,
# double roof sod+cedar shingle gable, dormer over middle room, stone/concrete
# foundation, S doors/windows, E window, stovepipes. Tack shed 15x18ft contrib.
# not modeled. Match 5071a1b4 (204m,75.5m2,14.4x5.2m vs cabin 14x4.4) + a83a9833
# (25.6m2 vs tack shed 25.1m2) pair convergence; only 2 buildings in 1km, NRHP
# point offset W. Assumptive pair, no competing candidate.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'5071a1b4-d695-4709-8598-61ac5a2d4baa','version':4,
  'outline':[[-111.7443948,46.323905],[-111.7443972,46.323952],[-111.7445847,46.3239474],[-111.7445823,46.3239004],[-111.7443948,46.323905]]},
]
footprints.use(FOOTPRINTS, name='Eagle Guard Station')
from _big_horn_helpers import band,panels,gable_dormer
REF='01001014'; GERS='5071a1b4-d695-4709-8598-61ac5a2d4baa'
b=B(REF,wall=(0.42,0.32,0.22),roof=(0.45,0.38,0.30),trim=(0.55,0.44,0.32),accent=(0.50,0.40,0.29))
b.colors['glass']=(0.22,0.28,0.30); b.colors['door']=(0.36,0.27,0.19); b.colors['stone']=(0.55,0.52,0.48)
EAVE=2.65
b.walls(EAVE)
for h in (0.5,1.0,1.5,2.0): band(b,h,h+0.08,'accent',0.05)  # log courses/chinking
band(b,0,0.32,'stone',0.07)
b.gable_roof(EAVE,4.7)
panels(b,1,5,1.0,2.1,w=0.8,doors={1,3})  # south doors/windows (long edge)
panels(b,3,3,1.1,2.0,w=0.7)
panels(b,0,1,1.1,2.1,w=0.75); panels(b,2,1,1.2,2.0,w=0.6)
gable_dormer(b,b.cx,b.cy-2.0,'S',2.4,2.7,3.9,nwin=1)  # JUDGE r2 dormer on door elevation, proud of slope
b.box('trim',b.cx+2.5,b.cy,4.2,5.3,0.22,0.22)  # stovepipe
finish(b,ROOT/f'models/montana/broadwater/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/broadwater/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
