#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86002787 Ringeling House, Philipsburg -- MANUAL bespoke.
# Evidence: inventory description + photo looking NE. 1.5-story brick,
# intersecting gable/shed/hip roofs wood shingle, enclosed porch, bay windows,
# chimneys, rubble stone foundation. Footprint bf5198c5 12.3x11.9 OSM.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'bf5198c5-d22a-4b76-ad72-fa055368118f','version':1,
  'outline':[[-113.290138,46.327901],[-113.290136,46.328009],[-113.290296,46.32801],[-113.290298,46.327902],[-113.290138,46.327901]]},
]
footprints.use(FOOTPRINTS, name='Ringeling House')
from _big_horn_helpers import band,panels,win,screen_porch,gable_dormer
from _oregon_tranche1_helpers import hip_prism,gable_prism
REF='86002787'; GERS='bf5198c5-d22a-4b76-ad72-fa055368118f'
b=B(REF,wall=(0.55,0.36,0.27),roof=(0.40,0.34,0.28),trim=(0.88,0.84,0.77),accent=(0.72,0.68,0.60))
b.colors['glass']=(0.20,0.27,0.32); b.colors['stone']=(0.56,0.52,0.47); b.colors['door']=(0.30,0.22,0.15); b.colors['brick']=(0.55,0.36,0.27)
EAVE=3.45; b.walls(EAVE); band(b,0,0.55,'stone',0.09)
# intersecting gables: main E-W + cross N-S east portion (photo NE gable)
gable_prism(b,-1.1,1.2,12.9,9.2,EAVE,6.55,axis='x',over=0.35)
gable_prism(b,2.7,1.2,6.4,12.5,EAVE,6.15,axis='y',over=0.35)
gable_dormer(b,-3.6,-2.9,'S',1.9,3.7,5.15,depth=1.9,mat='wall',nwin=1)
# enclosed porch south-west (photo left) + bay window east
b.box('accent',-4.4,-6.15,0,2.45,5.6,2.3); b.box('glass',-4.4,-7.32,0.9,2.25,4.8,0.18); b.box('roof',-4.4,-6.15,2.45,2.72,6.0,2.7)  # render2: enclosed porch box, no floating screen slab
b.box('accent',6.15,1.2,0.5,2.95,1.5,3.6)
hip_prism(b,6.15,1.2,1.9,4.0,2.95,3.55,over=0.18)
panels(b,3,3,1.05,2.65,w=0.95,door_at=1)  # south
panels(b,0,3,1.05,2.65,w=0.95); panels(b,2,3,1.05,2.65,w=0.95); panels(b,1,3,1.05,2.65,w=0.95)
win(b,2.7,7.35,3.9,5.2,w=0.9)  # north gable window
for x,y,h in [(-4.8,2.6,7.0),(1.2,3.4,7.2),(4.6,-1.8,6.7)]:
 b.box('brick',x,y,4.8,h,0.62,0.62)
finish(b,ROOT/f'models/montana/granite/models-by-gers/{GERS}.gltf')
# county_package candidate: this building's own model (package builder's legacy glob would otherwise pick another building's gltf)
_Path(__file__).with_name('candidate.gltf').write_bytes((ROOT/f'models/montana/granite/models-by-gers/{GERS}.gltf').read_bytes())
