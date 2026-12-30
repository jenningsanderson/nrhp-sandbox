#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000346 Rea School (1915) -- MANUAL bespoke. Evidence: nomination text
# read + Photos p.1 viewed (south front, road foreground, addition east).
# One-storey detached square-plan frame building, hip roof, clapboard; five
# large windows north wall; west wall three small square windows + secondary
# + basement doors; central (south) door flanked by four symmetrical windows;
# raised L porch across south+west; gable dormer two small windows N+S roof
# (covered by 1980); 1962 addition east wall (photo low flat block east, not
# in footprint -- omitted, labelled). Poured concrete foundation.
# Match (latest Overture 2026-12-16.0): d9619cbd 121.4 m2, lidar h5.3, 11.4 m
# from NRHP point, assumptive flagged. fa506337 rejected: 5170 Gooch Hill Rd
# address point inside it, h3.8 house. Footprint 8.9x13.5 m is longer N-S than
# text square plan: main block north, L porch fills south/west of footprint.
import sys
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _gallatin_churn_builder import B, finish, ROOT, PLANS
import footprints
FOOTPRINTS=[
 {'gersId':'d9619cbd-7a66-454b-9ff0-b47ddf9f0391','version':1,
  'outline':[[-111.12485,45.671972],[-111.124735,45.671972],[-111.124735,45.672094],[-111.12485,45.672094],[-111.12485,45.671972]]},
]
footprints.use(FOOTPRINTS)
from _oregon_tranche1_helpers import panels, band, hip_prism, dormer
REF='81000346'; GERS=PLANS[REF][1]
b=B(REF, wall=(0.90,0.88,0.80), roof=(0.32,0.28,0.24), trim=(0.95,0.94,0.88), accent=(0.16,0.20,0.24))
b.colors['brick']=(0.55,0.32,0.24)
EAVE,RIDGE=3.7,6.1
# main square block set north in footprint; walls full footprint to eave of
# porch zone are lowered by porch roof visually (porch proud S/W)
b.walls(EAVE,mat='wall'); band(b,0,0.55,'trim',0.07)
hip_prism(b,0,1.6,8.9,10.0,EAVE,6.45,over=0.4,ridge_frac=0.38)  # render1 fix: square-plan hip, was long flat slab
# south front (edge0): central door flanked by four windows (2+2)
panels(b,0,5,1.05,2.75,w=0.95,doors={2})
# north wall (edge2): five large windows
panels(b,2,5,1.0,2.85,w=1.0)
# west wall (edge3): three small square windows + secondary door
panels(b,3,4,1.55,2.45,w=0.75,doors={3})
# east wall (edge1): blank per Plew plan (addition wall), one small window
panels(b,1,1,1.55,2.45,w=0.75)
# raised L porch south+west: shed roof on posts, solid apron (photo)
# independent judge fix: L porch flush at east/north ends (was slab tips
# floating ~0.9 m beyond footprint), stouter posts, lower apron
b.box('roof',-0.45,-7.55,2.82,3.0,9.7,1.9)
b.box('roof',-5.35,-0.55,2.82,3.0,1.9,13.5)
b.box('trim',-0.45,-8.35,0.1,0.85,9.7,0.18); b.box('trim',-6.15,-0.55,0.1,0.85,0.18,13.5)
for x in (-4.9,-2.45,0,2.45,4.35): b.box('trim',x,-8.3,0.85,2.95,0.28,0.28)
for y in (-6.7,-3.35,0,3.35,5.9): b.box('trim',-6.1,y,0.85,2.95,0.28,0.28)
# gable dormers N+S (covered windows: pale panels)
dormer(b,0,-3.9,4.15,w=2.1,d=1.6,h=1.3,yaw=0)  # render1 fix: dormer gable blank/reversed
dormer(b,0,5.9,4.15,w=2.1,d=1.6,h=1.3,yaw=3.14159)
b.chimney(-1.6,2.6,h=RIDGE+1.15)  # tall brick chimney, photo left of dormer
out=ROOT/'models/montana/gallatin/models-by-gers'/f'{GERS}.gltf'
finish(b,out)

# --- county-package candidate (2026-12-29 redo, 81000346 Rea School): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/d9619cbd-7a66-454b-9ff0-b47ddf9f0391.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/d9619cbd-7a66-454b-9ff0-b47ddf9f0391.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
