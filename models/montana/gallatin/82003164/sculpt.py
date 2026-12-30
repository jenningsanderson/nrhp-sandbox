#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003164 Maudlow School -- MANUAL bespoke. Evidence: nomination inventory
# text read + Photos p.1 viewed (north gable front, east side). Two-storey
# detached rectangular frame two-room school, clapboard, gable roof; west wall
# 5 upper/7 lower windows, east wall 5 upper/3 lower+side door, north central
# door + small window above; photo: white clapboard, steep gable, sign
# "1909 SCHOOL DISTRICT 31 MAUDLOW" in north gable, two brick chimneys.
# Match (latest Overture 2026-12-16.0): reassigned f39e06c4 school/education,
# 2 floors, 117.6 m2, 57.2 m E of NRHP point. Nearest dcc65417 (25.6 m2 shed)
# and 20a88462 (29.7 m2, school-tagged but far too small for 2-room/2-storey)
# rejected on size. Assumptive flagged. Overture ML height 4.37 m rejected:
# two storeys + steep roof in photo => eave 6.2, ridge 9.0 by proportion.
import sys
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _gallatin_churn_builder import B, finish, ROOT, PLANS
import footprints
FOOTPRINTS=[
 {'gersId':'f39e06c4-7b41-4a11-b705-5c771b370461','version':2,
  'outline':[[-111.1714318,46.1076917],[-111.1715415,46.1076796],[-111.1715076,46.107559],[-111.1713956,46.1075736],[-111.1714318,46.1076917]]},
]
footprints.use(FOOTPRINTS)
from _oregon_tranche1_helpers import panels, band, gable_prism
REF='82003164'; GERS=PLANS[REF][1]
b=B(REF, wall=(0.92,0.90,0.84), roof=(0.30,0.27,0.24), trim=(0.96,0.95,0.90), accent=(0.16,0.20,0.24))
b.colors['brick']=(0.55,0.30,0.22); b.colors['sign']=(0.12,0.12,0.12)
EAVE,RIDGE=6.2,9.7  # render1 fix: roof too shallow vs photo
b.walls(EAVE,mat='wall'); band(b,0,0.45,'trim',0.06); band(b,3.05,3.22,'trim',0.05)
# gable ridge N-S (axis y), centred on footprint centroid, slight skew ignored
gable_prism(b,b.cx,b.cy,8.7,13.4,EAVE,RIDGE,axis='y',over=0.35,gable_mat='wall')
# north front (edge0): central door, small gable window, sign band
panels(b,0,1,0.05,2.5,w=1.15,doors={0})
# independent judge fix: painted sign centred in gable triangle (was black slab
# yawed off gable, tip floating outside roof slope); lettering as dark lines
b.box('trim',-0.4,6.82,7.15,7.95,3.0,0.14)
b.box('sign',-0.4,6.92,7.62,7.78,2.5,0.08); b.box('sign',-0.4,6.92,7.28,7.44,1.7,0.08)
b.box('glass',-0.4,6.82,8.25,8.8,0.55,0.14)    # small attic window above sign
# east wall (edge3): 5 upper, 3 lower + side door (text)
panels(b,3,5,4.15,5.85,w=0.85)
panels(b,3,4,1.05,2.75,w=0.85,doors={3})
# west wall (edge1): 5 upper, 7 lower (text; lower count crowded by design)
panels(b,1,5,4.15,5.85,w=0.85)
panels(b,1,7,1.05,2.75,w=0.72)
# south gable end (edge2): two windows each floor inferred (unseen)
panels(b,2,2,4.15,5.85,w=0.85); panels(b,2,2,1.05,2.75,w=0.85)
b.box('glass',b.cx,-6.75,8.0,8.5,0.55,0.12)
# two brick chimneys on ridge (photo)
b.chimney(0.4,4.6,h=RIDGE+0.9); b.chimney(0.9,-3.4,h=RIDGE+0.7)
out=ROOT/'models/montana/gallatin/models-by-gers'/f'{GERS}.gltf'
finish(b,out)

# --- county-package candidate (2026-12-29 redo, 82003164 Maudlow School): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/f39e06c4-7b41-4a11-b705-5c771b370461.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/f39e06c4-7b41-4a11-b705-5c771b370461.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
