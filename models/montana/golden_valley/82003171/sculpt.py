#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003171 Grace Lutheran Barber MANUAL. Text+photos: 1917 wood clapboard white, shingle gable, steeple/bell tower lower SW corner, double doors front steps, pointed-arch stained/frosted windows wood tracery. Match 12fca804 NAMED Grace Lutheran Church 17 S Barber reassigned 255m; nearer f30c/00ba houses rejected.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _tierc_t4_builder import B,finish,ROOT
from _big_horn_helpers import band,panels
REF='82003171';GERS='12fca804-d5b0-4c81-afd9-9a74ec97979c'
b=B(REF,wall=(0.93,0.92,0.88),roof=(0.38,0.36,0.34),trim=(0.97,0.96,0.93),accent=(0.7,0.68,0.62))
b.colors['glass']=(0.55,0.62,0.66);b.colors['stone']=(0.6,0.58,0.54);b.colors['brick']=(0.6,0.4,0.32)
b.walls(4.3);band(b,0,0.4,'stone',0.08);b.gable_roof(4.3,7.0,axis=[1,0])
b.tower(-2.4,4.9,2.5,7.6,roof_h=2.8) # JUDGE r1 tower front corner taller
panels(b,6,3,1.3,3.6,w=0.85);panels(b,8,3,1.3,3.6,w=0.85)
panels(b,7,1,1.3,3.6,w=0.85);panels(b,1,1,0.1,2.6,w=1.3,door_at=0)
b.box('stone',-4.6,0,0,0.35,1.4,2.2) # front steps W
n=sys.argv[1] if len(sys.argv)>1 else '1'
finish(b,ROOT/f'models/montana/golden_valley/models-by-gers/{GERS}.gltf',f'{REF}-render{n}.png',az=215)
# county_package candidate: this building's own model (package builder's legacy glob would otherwise pick another building's gltf)
_Path(__file__).with_name('candidate.gltf').write_bytes((ROOT/f'models/montana/golden_valley/models-by-gers/{GERS}.gltf').read_bytes())
