#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 08000335 Saint Mary Visitor Center/Entrance/Checking Stations (1964-68) MANUAL TierC t1.
# Text read (Photos not digitized): 1-story irregular T-plan, dramatic sweeping gabled
# wood-shingle roof deep soffits, stone-embedded concrete + wood frame, glazing set back
# behind columns. Match 46612973 named Saint Mary Visitor Center 192m, contains
# 48/50 Going To The Sun Rd + St Mary VC places; Entrance Station 6cc8f7ae separate
# contributing, not modeled in this footprint.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'46612973-92c0-48e3-a488-66043caebac2','version':1,
  'outline':[[-113.4390487,48.7470604],[-113.4390766,48.7470967],[-113.4390149,48.7471495],[-113.4389948,48.7471667],[-113.4389502,48.7471429],[-113.4388271,48.7472434],[-113.4389022,48.747306],[-113.4388607,48.7473587],[-113.438808,48.7474257],[-113.4388379,48.7474142],[-113.4389229,48.747508],[-113.4389698,48.7475612],[-113.4390252,48.74754],[-113.4390878,48.7476112],[-113.4392104,48.7475958],[-113.4393093,48.747521],[-113.4391322,48.7473008],[-113.4392337,48.7472617],[-113.4390427,48.7471689],[-113.4391104,48.7471143],[-113.4391682,48.747122],[-113.4392203,48.7470719],[-113.4391791,48.7470254],[-113.4391117,48.7470096],[-113.4390487,48.7470604]]},
]
footprints.use(FOOTPRINTS, name='Saint Mary Visitor Center, Entrance Station and Checking Stations')
from _big_horn_helpers import band,panels
REF='08000335'; GERS='46612973-92c0-48e3-a488-66043caebac2'
b=B(REF,wall=(0.58,0.52,0.44),roof=(0.38,0.32,0.26),trim=(0.32,0.26,0.20),accent=(0.48,0.40,0.32))
b.colors['glass']=(0.28,0.38,0.44); b.colors['door']=(0.32,0.26,0.20)
EAVE=5.4; b.walls(EAVE); band(b,0,1.2,'stone',0.10); band(b,2.4,4.9,'glass',0.06)  # glazing behind columns
b.gable_roof(EAVE,8.8)  # sweeping gable, principal N-S axis, deep eaves via offset
for e in (5,6,7,8,15,16):
    try: panels(b,e,3,1.0,4.0,w=1.8)
    except Exception: pass
b.box('stone',b.cx-2,b.cy+8,6.5,9.2,2.2,2.2)
finish(b,ROOT/f'models/montana/glacier/models-by-gers/{GERS}.gltf')
# county_package candidate: this building's own model (package builder's legacy glob would otherwise pick another building's gltf)
_Path(__file__).with_name('candidate.gltf').write_bytes((ROOT/f'models/montana/glacier/models-by-gers/{GERS}.gltf').read_bytes())
