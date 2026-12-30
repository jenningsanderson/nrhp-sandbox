#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 08000334 Logan Pass Visitor Center (1963-66 Mission66) MANUAL TierC t1. Text read
# (Photos PDF not digitized): two-level upper square exhibit bldg massive wood-shingle
# gable, battered stone-embedded concrete walls, Mondrian vertical-mullion glazing,
# large battered chimney, long canopy over entrance stair to lower restroom wing
# parallel gable + 1985 office addition. Match d34187a3 named Logan Pass Visitor
# Center 211m (point at pass/parking), footprint = upper+canopy+lower complex.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d34187a3-eec7-4654-9f1d-9404fdb90495','version':1,
  'outline':[[-113.718117,48.6953409],[-113.7181523,48.6953338],[-113.7180843,48.6951855],[-113.717866,48.6952291],[-113.7179155,48.6953372],[-113.7177712,48.695366],[-113.7177552,48.6953313],[-113.7177972,48.6953113],[-113.7177044,48.6951089],[-113.7175326,48.6951432],[-113.7175663,48.6952167],[-113.7176325,48.6952035],[-113.717677,48.6953005],[-113.7177432,48.6954448],[-113.7177793,48.6954376],[-113.7178045,48.6954326],[-113.7177922,48.6954058],[-113.718117,48.6953409]]},
]
footprints.use(FOOTPRINTS, name='Logan Pass Visitor Center')
from _big_horn_helpers import band,panels,win
REF='08000334'; GERS='d34187a3-eec7-4654-9f1d-9404fdb90495'
b=B(REF,wall=(0.58,0.52,0.44),roof=(0.36,0.30,0.24),trim=(0.30,0.24,0.18),accent=(0.48,0.40,0.32))
b.colors['glass']=(0.28,0.38,0.44); b.colors['door']=(0.32,0.26,0.20)
b.walls(4.4); band(b,2.4,3.9,'glass',0.05)  # Mondrian glazing band  # stone-embedded concrete complex walls (footprint-rooted)
band(b,0,1.1,'stone',0.10); band(b,3.9,4.4,'accent',0.08)
# upper exhibit block W: raised walls + massive gable (box approx inside footprint west lobe)
b.box('wall',b.cx-13,b.cy-2,4.4,7.6,17,15,yaw=0.28)
b.box('glass',b.cx-13,b.cy+5.8,4.9,7.3,15,0.3,yaw=0.28)  # Mondrian glazing band NE
for k in range(-3,4): b.box('trim',b.cx-13+k*2.1,b.cy+6.0-k*0.6,4.9,7.3,0.28,0.35)
b.box('stone',b.cx-8,b.cy+2,7.0,10.6,2.6,2.6)  # battered chimney
b.gable_roof(4.4,8.4)  # JUDGE r1: footprint-rooted gable replaces floating slab quads; upper/lower/canopy lobes read in plan
band(b,4.4,5.0,'accent',0.06)
panels(b,10,4,1.2,3.6,w=1.6,door_at=1)  # lower wing facade doors/ribbon windows
finish(b,ROOT/f'models/montana/glacier/models-by-gers/{GERS}.gltf')
# county_package candidate: this building's own model (package builder's legacy glob would otherwise pick another building's gltf)
_Path(__file__).with_name('candidate.gltf').write_bytes((ROOT/f'models/montana/glacier/models-by-gers/{GERS}.gltf').read_bytes())
