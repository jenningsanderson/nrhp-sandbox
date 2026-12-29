#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 70000363 Fort Owen -- MANUAL bespoke, Tier C t3 WEST.
# Evidence: text+photos. Adobe fort, only east wing/barracks remains: long low
# 1-story adobe range, many doors/windows, flat/shed roof, Major Owen quarters/
# office/library+dormitory. Match 8d815eeb (46m,182m2,27x6.6m, contains 99 Fort
# Owen Ranch Rd, Fort Owen State Park place 12m) = east barracks; 0a2d2b39 small
# 55m2 S rejected (well-house/bastion scale), fbbf/25bf 100 Fort Owen Ranch
# Summit Career Center buildings rejected. Assumptive.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _tierc_t3_builder import B,finish,ROOT
from _big_horn_helpers import band,panels
REF='70000363'; GERS='8d815eeb-565f-4633-8eb0-bcac10ce50dd'
b=B(REF,wall=(0.76,0.66,0.52),roof=(0.48,0.40,0.32),trim=(0.45,0.34,0.24),accent=(0.68,0.57,0.44))
b.colors['glass']=(0.20,0.24,0.27); b.colors['door']=(0.40,0.29,0.19); b.colors['stone']=(0.60,0.55,0.47)
b.walls(3.3); band(b,0,0.4,'stone',0.06)
b.flat_roof(3.3); band(b,2.95,3.15,'trim',0.12)  # JUDGE r1 viga/parapet band
panels(b,1,9,1.1,2.5,w=0.85,doors={1,4,7})  # east range doors/windows
panels(b,3,7,1.3,2.5,w=0.75)
panels(b,0,1,1.2,2.4,w=0.8); panels(b,2,1,1.2,2.4,w=0.8)
n=sys.argv[1] if len(sys.argv)>1 else '1'
finish(b,ROOT/f'models/montana/ravalli/models-by-gers/{GERS}.gltf',f'{REF}-render{n}.png',az=215)
