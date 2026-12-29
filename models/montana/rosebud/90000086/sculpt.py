#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000086 BLE Hall, 262 S 7th Ave Forsyth -- MANUAL. Text+photo read/viewed:
# small 1-level stucco (white) wood frame, end-gable corrugated metal roof,
# stone foundation, entry E gable end w/ transom, high narrow 2/2 windows
# symmetric, triangular pediments, red brick chimney centered rear (W) wall.
# Match reassigned 909c8459 (49m2, 8.6x5.6m) NW of 280 S7th house 5295fa09;
# NRHP pt 88m W on 6th Ave rejected (house row). Assumptive flagged.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _rosebud_chouteau_builder import B,finish,ROOT
from _big_horn_helpers import band,panels
REF='90000086'; GERS='909c8459-6bd5-4fc0-946d-219fcaf029b4'
b=B(REF,wall=(0.92,0.90,0.85),roof=(0.45,0.47,0.48),trim=(0.96,0.95,0.92),accent=(0.5,0.3,0.22))
b.colors['brick']=(0.55,0.28,0.20); b.colors['stone']=(0.55,0.52,0.48)
EAVE=3.1; RIDGE=5.6
b.walls(EAVE); band(b,0,0.45,'stone',0.07)
# ridge E-W (long axis), gable ends E(edge0)/W(edge2)
ax=[0.98,0.18]
b.gable_roof(EAVE,RIDGE,axis=ax)
panels(b,0,2,1.15,2.75,w=0.85,door_at=1)   # E front: window + door (photo)
panels(b,1,3,1.25,2.75,w=0.8)              # N long side
panels(b,3,3,1.25,2.75,w=0.8)              # S long side (photo)
panels(b,2,1,1.25,2.75,w=0.8)              # W rear window
b.box('brick',-5.6,0.1,0,6.1,0.55,0.55)    # rear W chimney, corbel cap
b.box('brick',-5.6,0.1,5.85,6.15,0.72,0.72)
n=sys.argv[1] if len(sys.argv)>1 else '1'
finish(b,ROOT/f'models/montana/rosebud/models-by-gers/{GERS}.gltf',f'{REF}-render{n}.png',az=55)
