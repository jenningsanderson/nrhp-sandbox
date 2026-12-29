#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 08001287 Wold Barn Melrose MANUAL text-only photos not digitized. Text: 2st front-gabled main + 2st front-gable S addition + 1st shed E, log 1st square-hewn cement chink, board-batten frame 2nd, corrugated metal roofs, N double barn doors+hayloft door+diamond window, E 4 square loft windows, S paired doors. Match 3e3cd3b9 S of Melrose School W Hecla assumptive; queue lon -106.687 erroneous (Melrose -112.687).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _tierc_t4_builder import B,finish,ROOT
from _big_horn_helpers import band,panels
REF='08001287';GERS='3e3cd3b9-410f-4191-b12f-564c41d8ea39'
b=B(REF,wall=(0.55,0.42,0.30),roof=(0.55,0.56,0.55),trim=(0.85,0.80,0.70),accent=(0.45,0.34,0.24))
b.colors['brick']=(0.55,0.4,0.3);b.colors['stone']=(0.6,0.57,0.5)
b.walls(5.9)
for h in (0.7,1.4,2.1): band(b,h,h+0.1,'accent',0.05) # log courses lower
band(b,2.9,3.1,'trim',0.08)
b.gable_roof(5.9,8.8,axis=[0.15,1])
panels(b,2,1,0.1,2.7,w=3.2,door_at=0) # JUDGE r1 wider barn doors;panels(b,2,1,3.4,5.2,w=1.1,door_at=0)
panels(b,0,1,0.1,2.5,w=2.0,door_at=0);panels(b,0,1,3.4,5.0,w=1.0,door_at=0)
panels(b,1,4,3.8,5.2,w=0.8);panels(b,3,2,3.8,5.2,w=0.9)
b.box('wall',6.5,-2,0,2.6,3.2,7,yaw=0.15) # E shed addition
b.box('roof',6.5,-2,2.6,2.85,3.4,7.2,yaw=0.15)
n=sys.argv[1] if len(sys.argv)>1 else '1'
finish(b,ROOT/f'models/montana/silver_bow/models-by-gers/{GERS}.gltf',f'{REF}-render{n}.png',az=35)
