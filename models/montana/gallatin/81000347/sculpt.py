#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000347 Lower Bridger School -- MANUAL Tier C t2.
# Text+photos (1901 + 1979 NW): gable-ended frame school, enclosed entry vestibule
# added N side 1920s, windows relocated to band on W wall, clapboard covered white
# wood shingles, privies S (not modeled), community center.
# Match reassigned ea10ed56 (965m from queue pt, 127.5m2 11.2x14.6, 7001 Bridger
# Canyon Rd): only school-scale building at Kelly Canyon corner; place 'Lower
# Bridger School' inside 3c228c9d 453m2/7003 rejected = expanded fire hall/community
# bldg, oversize merged. Nearest a1b7 64.8m2 at queue pt rejected: no name/address,
# S of corner site. Assumptive.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ea10ed56-b90a-4167-886f-460bf7b1b21c','version':4,
  'outline':[[-110.9319011,45.7117315],[-110.9318778,45.711612],[-110.9317567,45.7116235],[-110.93178,45.711743],[-110.9319011,45.7117315]]},
]
footprints.use(FOOTPRINTS, name='Lower Bridger School')
from _big_horn_helpers import band,panels
REF='81000347'; GERS='ea10ed56-b90a-4167-886f-460bf7b1b21c'
b=B(REF,wall=(0.90,0.88,0.82),roof=(0.42,0.40,0.38),trim=(0.95,0.94,0.90),accent=(0.78,0.74,0.66))
EAVE=3.5; b.walls(EAVE); band(b,0,0.3,'stone',0.07)
b.gable_roof(EAVE,6.3)  # ridge along long N-S axis
# enclosed vestibule, north end (edge3): lower gabled box
vx,vy=b.cx-0.9,b.cy+6.2
b.box('wall',vx,vy,0,2.7,4.6,3.4)
# JUDGE r1: vestibule gable ridge N-S, slopes E/W (was broken triangles)
b.quad('roof',[vx-2.6,2.7,-(vy-1.9)],[vx,3.9,-(vy-1.9)],[vx,3.9,-(vy+1.9)],[vx-2.6,2.7,-(vy+1.9)])
b.quad('roof',[vx+2.6,2.7,-(vy+1.9)],[vx,3.9,-(vy+1.9)],[vx,3.9,-(vy-1.9)],[vx+2.6,2.7,-(vy-1.9)])
b.tri('wall',[vx-2.3,2.7,-(vy+1.7)],[vx+2.3,2.7,-(vy+1.7)],[vx,3.9,-(vy+1.7)])
b.box('door',vx,vy+1.78,0.05,2.25,0.95,0.16)
panels(b,0,4,1.15,2.75,w=0.95)  # west window band (relocated 1920s)
panels(b,2,1,1.15,2.75,w=0.9)   # east largely blank after relocation
panels(b,1,1,1.15,2.75,w=0.9)   # south gable end
b.box('brick',b.cx+1.2,b.cy-3.5,5.2,6.7,0.45,0.45)  # stove chimney (photo)
finish(b,ROOT/f'models/montana/gallatin/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 81000347 Lower Bridger School): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/ea10ed56-b90a-4167-886f-460bf7b1b21c.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/ea10ed56-b90a-4167-886f-460bf7b1b21c.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
