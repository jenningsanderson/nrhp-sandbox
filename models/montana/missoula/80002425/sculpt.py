#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80002425 Forest Service Remount Depot (Ninemile) -- MANUAL bespoke, Tier C t3 WEST.
# Evidence: text+photos read/viewed. Complex of 13 white frame CCC buildings;
# matched building only = Feature 3 barn 39x90ft gambrel roof, 2 cupolas/weathervanes,
# sliding doors each end, drop siding, green asphalt shingles, Cape Cod shutters/dormers.
# Match c4943112 (79m,462m2,39.1x11.7m): width=39ft barn width, length over (ML merged
# scales/lean-to in front per text feature2); nearest 6cd9e2b5 20240 Ninemile house-scale
# and named 784f99fb Ninemile Ranger Station rejected for barn entry. Assumptive.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _tierc_t3_builder import B,finish,ROOT
from _big_horn_helpers import band,panels
REF='80002425'; GERS='c4943112-6d19-4b68-818e-1fd9e6558505'
b=B(REF,wall=(0.92,0.90,0.85),roof=(0.22,0.32,0.25),trim=(0.95,0.94,0.90),accent=(0.35,0.42,0.36))
b.colors['glass']=(0.18,0.24,0.28); b.colors['door']=(0.85,0.83,0.78); b.colors['stone']=(0.55,0.53,0.50)
EAVE=4.3
b.walls(EAVE); band(b,0,0.55,'stone',0.07)
b.gable_roof(EAVE,10.3)  # JUDGE r1: gambrel approximated steep gable, ridge raised (render1 roof read flat/long)
band(b,6.6,6.85,'accent',-0.9)  # gambrel break line
# cupolas along principal axis
ax=b._axis()
for t in (-9,9):
    x,y=b.cx+ax[0]*t,b.cy+ax[1]*t
    b.box('trim',x,y,9.2,10.9,1.5,1.5); b.tower(x-b.cx,y-b.cy,1.7,10.9,1.3,mat='trim')  # JUDGE r1 cupolas enlarged
panels(b,0,7,1.5,2.6,w=0.8); panels(b,2,7,1.5,2.6,w=0.8)      # long-side stall windows
panels(b,1,1,0.1,3.4,w=3.2,door_at=0); panels(b,3,1,0.1,3.4,w=3.2,door_at=0)  # sliding end doors
n=sys.argv[1] if len(sys.argv)>1 else '1'
finish(b,ROOT/f'models/montana/missoula/models-by-gers/{GERS}.gltf',f'{REF}-render{n}.png',az=55)
