#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000381 Tupper House 502 N Cody MANUAL. Text+photo: 1st wood bungalow weatherboard, concrete foundation, gable asphalt, front hipped porch near full width enclosed 1/1, square columns, polygonal bay S, ornate rafter tails, brick chimney SW, rear addition gable extension row windows. Match 11816589 at 502 Cody address point (queue/nomination UTM ~10km W erroneous).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'11816589-ff5f-4d38-9538-005ec86dde66','version':4,
  'outline':[[-107.6109968,45.7335174],[-107.611021,45.7335176],[-107.6110216,45.7334865],[-107.6107843,45.7334839],[-107.6107827,45.7335569],[-107.6109959,45.7335592],[-107.6109968,45.7335174]]},
]
footprints.use(FOOTPRINTS, name='Tupper, J. S., House')
from _big_horn_helpers import band,panels
REF='91000381';GERS='11816589-ff5f-4d38-9538-005ec86dde66'
b=B(REF,wall=(0.88,0.84,0.74),roof=(0.32,0.30,0.29),trim=(0.95,0.93,0.88),accent=(0.45,0.42,0.36))
b.colors['brick']=(0.58,0.34,0.27);b.colors['stone']=(0.6,0.58,0.54)
b.walls(3.1);band(b,0,0.45,'stone',0.08);b.gable_roof(3.1,5.9,axis=[1,0]) # JUDGE r1 ridge raised
b.porch(3,width_frac=0.92,h=2.75,depth=1.7)
panels(b,3,4,0.85,2.45,w=0.95,door_at=1)
panels(b,2,5,0.9,2.4,w=0.9);panels(b,4,5,0.9,2.4,w=0.9);panels(b,1,1,0.9,2.4,w=0.9,door_at=0)
b.box('wall',2,-4.6,0,2.5,3.4,1.4) # polygonal S bay suggested
b.box('roof',2,-4.6,2.5,2.85,3.7,1.7)
b.chimney(-4.5,-2.5,h=5.6)
finish(b,ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
