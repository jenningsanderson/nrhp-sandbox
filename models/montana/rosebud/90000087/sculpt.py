#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000087 Forsyth Water Pumping Station -- MANUAL. Text+photo: 1-level
# load-bearing red brick, reinforced corners, overhanging brick cornice,
# slight-slope end-gable roof, concrete foundation, S facade large vehicular
# overhead door w/ metal lintel, concrete sills + brick relieving arches,
# 2/2 windows mostly blocked. Match nearest 0ffb28fa 108m2 OSM at N end
# 3rd Ave/river; 7c158b77 W rejected (smaller, bridge-side).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _rosebud_chouteau_builder import B,finish,ROOT
from _big_horn_helpers import band,panels
REF='90000087'; GERS='0ffb28fa-debe-4d13-b94c-4a5a8202473a'
b=B(REF,wall=(0.58,0.30,0.22),roof=(0.30,0.28,0.26),trim=(0.82,0.78,0.70),accent=(0.45,0.22,0.16))
b.colors['stone']=(0.62,0.60,0.56); b.colors['door']=(0.35,0.32,0.28)
EAVE=4.4; RIDGE=5.5
b.walls(EAVE); band(b,0,0.5,'stone',0.08); band(b,4.05,4.4,'accent',0.14)  # brick cornice
b.gable_roof(EAVE,RIDGE,axis=[0.55,0.83])  # ridge S-N, gable ends S/N
panels(b,0,3,1.2,3.2,w=1.0,door_at=1)      # S facade: windows + vehicular door centre
# widen vehicular door
b.box('door',3.4,-3.7,0.05,3.4,2.6,0.25,yaw=0.55)
panels(b,1,3,1.4,3.3,w=0.95)               # E long side
panels(b,3,3,1.4,3.3,w=0.95)               # W long side
panels(b,2,2,1.4,3.3,w=0.95)               # N gable end
n=sys.argv[1] if len(sys.argv)>1 else '1'
finish(b,ROOT/f'models/montana/rosebud/models-by-gers/{GERS}.gltf',f'{REF}-render{n}.png',az=35)
