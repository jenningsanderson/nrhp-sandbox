#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 12001221 Bay View Brewery MANUAL bespoke 2026-12-28 -- HELD.
# Read S7 (29 additions [1]-[29], 1886-1962 complex ~300m N-S, Romanesque
# Revival brick brewhouse core 3st, 5st S addition, 100ft octagonal stack,
# silos/head house, concrete later additions) + site/addition maps + historic
# photos in nomination appendix. Matched footprint 1008m2 40x25m h5.4 named
# "SJS Mechanical" is ONE small piece at N end, << nominated complex
# (footprint ratio >>2.5): HELD, do not publish as sited brewery. Model =
# matched piece only: 2st brick industrial flat parapet, multi-lite sash,
# loading doors W (e2). Not the brewery whole; rematch/delineate complex.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _wa_king_c_builder import *
import footprints
FOOTPRINTS=[
 {'gersId':'213c5a3d-12b4-48d2-9702-a116277d4002','version':2,
  'outline':[[-122.3216111,47.5779665],[-122.3216128,47.5781886],[-122.3221475,47.5781867],[-122.3221458,47.5779659],[-122.3220215,47.5779664],[-122.3220211,47.5779208],[-122.3219563,47.577921],[-122.3219566,47.5779653],[-122.3216111,47.5779665]]},
]
footprints.use(FOOTPRINTS, name='Bay View Brewery')
REF='12001221'; EAVE=6.2
b=B(REF,wall=(0.55,0.33,0.25),roof=(0.32,0.30,0.28),trim=(0.68,0.55,0.45),accent=(0.18,0.24,0.28))
b.walls(EAVE); b.flat_roof(EAVE)
for e,c in [(2,6),(0,6),(1,9),(7,6)]:
    b.face_openings(e,c,3.6,5.6,w=1.4)
    b.face_openings(e,c,0.9,2.8,w=1.4,door_at=(1 if e==2 else None))
# JUDGE render1 fixes (iter2):
# corbelled cornice strip + corner pilasters (Romanesque industrial piece)
for a,bb in b.edges():
    nn,L=b.outward(a,bb)
    if L<4: continue
    b.quad("trim",b.P([a[0]+nn[0]*.14,a[1]+nn[1]*.14],5.55),b.P([bb[0]+nn[0]*.14,bb[1]+nn[1]*.14],5.55),b.P([bb[0]+nn[0]*.14,bb[1]+nn[1]*.14],6.2),b.P([a[0]+nn[0]*.14,a[1]+nn[1]*.14],6.2))
# JUDGE render2 fixes (iter3):
b.box("trim",-18.7,7.8,0,6.2,0.6,0.6); b.box("trim",21.5,8.0,0,6.2,0.6,0.6)
finish(b,ROOT/f"models/washington/king/models-by-gers/{record(REF)['gers']}.gltf")
