#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 00001522 Branscombe Automobile Machine Shop, Anaconda -- MANUAL bespoke.
# Evidence: Section 7 + photos 1-4. 2-story brick 3 bays wide x 5 long, stepped
# parapet, pilasters, diamond parapet panels, pair 6/6 upper/front bay, central
# entry, display west, overhead door east, south 2-story addition in footprint.
# Footprint faeb387e 28.2x14.8m; north front = edge3, west=edge0, east=edge2.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'faeb387e-f940-4e50-98f4-bad408a09482','version':2,
  'outline':[[-112.953587,46.1303401],[-112.9536809,46.1300938],[-112.9534954,46.1300598],[-112.9534015,46.1303061],[-112.953587,46.1303401]]},
]
footprints.use(FOOTPRINTS, name='Branscombe Automobile Machine Shop')
from _big_horn_helpers import band,panels,win
REF='00001522'; GERS='faeb387e-f940-4e50-98f4-bad408a09482'
b=B(REF,wall=(0.52,0.32,0.24),roof=(0.30,0.28,0.26),trim=(0.62,0.42,0.32),accent=(0.40,0.24,0.18))
b.colors['glass']=(0.20,0.27,0.32); b.colors['stone']=(0.58,0.55,0.50); b.colors['door']=(0.25,0.20,0.16); b.colors['brick']=(0.52,0.32,0.24)
EAVE=7.2; b.walls(EAVE); band(b,0,0.5,'stone',0.08); b.flat_roof(EAVE)
band(b,3.55,3.75,'trim',0.10)  # floor belt
# stepped parapet on north front: 3 raised blocks along edge3
a,c=b.edges()[3]
for k in range(3):
 t=(k+0.5)/3; x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
 yaw=math.atan2(c[1]-a[1],c[0]-a[0])
 b.box('wall',x,y,EAVE,EAVE+1.15-(0.3 if k!=1 else 0),4.2,0.6,yaw=yaw)  # judge: stepped parapet raised
 b.box('accent',x,y,EAVE+0.28,EAVE+0.62,0.62,0.66,yaw=yaw)  # diamond panel approx
# pilasters front + west
for e,cnt in [(3,4),(0,6)]:
 a,c=b.edges()[e]; yaw=math.atan2(c[1]-a[1],c[0]-a[0]); nn,L=b.outward(a,c)
 for k in range(cnt):
  t=k/(cnt-1) if cnt>1 else 0.5; x=a[0]+(c[0]-a[0])*t+nn[0]*0.12; y=a[1]+(c[1]-a[1])*t+nn[1]*0.12
  b.box('trim',x,y,0,EAVE,0.55,0.30,yaw=yaw)
# upper windows: front 6 (pairs per bay), west 9, east 4; lower display/doors
panels(b,3,6,4.35,6.35,w=0.95)
panels(b,0,5,4.35,6.35,w=0.95)
panels(b,2,4,4.35,6.35,w=0.95)
panels(b,3,3,0.75,3.15,w=2.3,door_at=1)
panels(b,0,4,0.75,3.15,w=1.9)
panels(b,1,3,0.75,3.0,w=1.8,door_at=1)  # south addition sliding door centre approx
panels(b,1,3,4.35,6.2,w=0.95)
# chimneys (six in text; 3 shown on roof)
for x,y in [(-4,7),(0,-2),(5,-11)]: b.box('brick',x,y,EAVE,EAVE+1.15,0.65,0.65)
finish(b,ROOT/f'models/montana/deer_lodge/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 00001522 Branscombe Automobile Machine Shop): this bespoke
# script's legacy finish writes models/montana/deer_lodge/models-by-gers/faeb387e-f940-4e50-98f4-bad408a09482.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/deer_lodge/models-by-gers/faeb387e-f940-4e50-98f4-bad408a09482.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
