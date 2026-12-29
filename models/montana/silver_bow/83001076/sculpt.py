#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 83001076 Silver Bow Brewery Malt House MANUAL. Text+photos S/E+N/E: 2st coursed rubble stone 20x60ft N-S, cut quoins, hip rolled asphalt, 5 windows S, 6 E brick relieving arches stone sills, 2 E doors, S basement double door stone voussoirs, brick chimneys N inset + SE, washroom 15x15 NW not modeled. Match a9ad5457 8x19.7m size/orientation fit 61m; 3132 E-W rejected.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _tierc_t4_builder import B,finish,ROOT
from _big_horn_helpers import band,panels
REF='83001076';GERS='a9ad5457-a903-4354-b2a1-859ba053f3ad'
b=B(REF,wall=(0.62,0.56,0.47),roof=(0.34,0.32,0.30),trim=(0.80,0.75,0.66),accent=(0.55,0.38,0.30))
b.colors['brick']=(0.58,0.36,0.28);b.colors['stone']=(0.6,0.56,0.5)
b.walls(6.3);band(b,0,1.0,'stone',0.1);band(b,3.1,3.28,'trim',0.07)
b.gable_roof(6.3,8.4,hip=True,axis=[0,1])
panels(b,3,5,1.2,2.7,w=0.9,doors={1,3});panels(b,3,6,3.9,5.6,w=0.9)
panels(b,2,3,1.0,2.6,w=1.0,door_at=1);panels(b,2,3,3.9,5.6,w=0.9)
panels(b,1,4,1.2,2.7,w=0.9);panels(b,1,4,3.9,5.6,w=0.9)
panels(b,0,2,3.9,5.6,w=0.9)
b.chimney(-1,7,h=8.8);b.chimney(2,-10.5,h=8.6)
n=sys.argv[1] if len(sys.argv)>1 else '1'
finish(b,ROOT/f'models/montana/silver_bow/models-by-gers/{GERS}.gltf',f'{REF}-render{n}.png',az=300)
