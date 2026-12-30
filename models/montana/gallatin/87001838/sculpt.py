#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87001838 Spieth Houses (204 N. Bozeman 1903 + 209 E. Lamme 1908) --
# MANUAL bespoke, two GERS models from this one script (contributing=2).
# Evidence: nomination text read + Photos p.1 viewed (looking N from Lamme;
# 204 left/west, 209 right/east). Both 1.5-storey frame, shiplap, gable roof
# asphalt shingles, boxed overhanging eaves, fish-scale shingle gable ends,
# central brick chimney, 1/1 sash, Doric-column porches.
# 204: rectangular plan, shed-roof wrap porch, diagonal canted corner entrance
# with gable overdoor, one-bay asymmetrical facade. 209: smaller, cross-axial
# plan, coursed stone foundation, half-hex bays south+west wings, cottage
# window leaded transom centre south bay, porch wraps SW corner entrance,
# rear west porch. Match (latest Overture 2026-12-16.0): exact address points
# inside footprints -- 204 in f7702b83 (120.7 m2, lidar h8.2), 209 in
# 40136ad0 (185.4 m2, h7.2; larger footprint than text "smaller", includes
# porch/bays, flagged). Nearest 14031ada 30 m2 shed + merged 4cd5f8e1
# (219 E Lamme) rejected. Assumptive flagged (NRHP point N of both).
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _gallatin_churn_builder import B, finish, ROOT, PLANS
import footprints
FOOTPRINTS=[
 {'gersId':'f7702b83-6619-4cbe-a67f-952fb06aed82','version':1,
  'outline':[[-111.0341365,45.6815864],[-111.0340298,45.681587],[-111.0340313,45.6817177],[-111.034138,45.6817171],[-111.0341365,45.6815864]]},
 {'gersId':'40136ad0-4089-4cf5-bb0a-b08f0426b95f','version':1,
  'outline':[[-111.0339165,45.6816023],[-111.0337719,45.6816023],[-111.0337719,45.6817505],[-111.0339165,45.6817505],[-111.0339165,45.6816023]]},
]
footprints.use(FOOTPRINTS)
from _oregon_tranche1_helpers import panels, band, gable_prism, prism
def house(key, wall, roofc):
    b=B(key, wall=wall, roof=roofc, trim=(0.93,0.90,0.82), accent=(0.16,0.20,0.24))
    b.colors['brick']=(0.55,0.32,0.24); b.colors['stone']=(0.58,0.55,0.50)
    b.colors['shingle']=(0.78,0.72,0.60)
    return b
def porch(b, sx, sy, front_cx=0, front_w=None):
    # shed porch across south front + west return, Doric posts, balustrade
    fw=front_w or sx+1.2
    b.box('roof',front_cx,-sy/2-0.95,2.85,3.08,fw,2.1)
    b.box('roof',-sx/2-0.95,0,2.85,3.08,2.1,sy*0.62)
    b.box('trim',front_cx,-sy/2-1.85,0.35,0.95,fw,0.14)
    for x in (front_cx-fw/2+0.3,front_cx-fw/4,front_cx,front_cx+fw/4,front_cx+fw/2-0.3):
        b.box('trim',x,-sy/2-1.8,0.9,2.85,0.24,0.24)
    for y in (-sy/2,-sy/4,0): b.box('trim',-sx/2-1.8,y,0.9,2.85,0.2,0.2)
# ---- 204 N. Bozeman ----
b=house('87001838-204',(0.86,0.82,0.72),(0.36,0.32,0.28))
EAVE,RIDGE=4.3,7.9
b.walls(EAVE,mat='wall'); band(b,0,0.5,'stone',0.07); band(b,4.05,4.3,'trim',0.09)
gable_prism(b,0,0,8.3,14.5,EAVE,RIDGE,axis='y',over=0.4,gable_mat='shingle')
panels(b,0,2,1.05,2.7,w=0.95)                 # south front windows
b.box('glass',0,-7.32,5.1,6.5,1.15,0.14)  # judge fix: gable window was a slit (axes swapped)      # gable pair (photo)
panels(b,1,3,1.05,2.7,w=0.95); panels(b,3,3,1.05,2.7,w=0.95,doors={0})
panels(b,2,2,1.05,2.7,w=0.95)
porch(b,8.3,14.5)
# canted diagonal corner entrance SW with gable overdoor
# independent judge fix: canted door seated on raised porch (was slab hanging
# below apron outside SW corner), small roof-colour gable overdoor
b.box('door',-3.95,-7.05,0.4,2.6,1.05,0.18,yaw=0.785)
b.box('roof',-4.15,-7.3,2.6,2.9,1.55,0.45,yaw=0.785)
b.chimney(0,1.2,h=RIDGE+0.8)
finish(b,ROOT/'models/montana/gallatin/models-by-gers'/f"{PLANS['87001838-204'][1]}.gltf")
# ---- 209 E. Lamme ----
b=house('87001838-209',(0.88,0.84,0.74),(0.30,0.36,0.30))  # green shingles (text)
EAVE,RIDGE=4.3,7.5
b.walls(EAVE,mat='wall'); band(b,0,0.65,'stone',0.08); band(b,4.05,4.3,'trim',0.09)
gable_prism(b,0,0.6,11.2,15.0,EAVE,RIDGE,axis='y',over=0.4,gable_mat='shingle')
gable_prism(b,-1.2,-4.6,9.6,6.2,EAVE-0.2,RIDGE-0.9,axis='x',over=0.3,gable_mat='shingle')  # render1 fix: cross gable floated on slope
panels(b,0,3,1.05,2.7,w=0.95,doors={0})       # entrance west side of front
b.box('glass',1.8,-8.32,5.2,6.3,0.8,0.14)  # judge fix: gable window axes swapped
panels(b,1,3,1.05,2.7,w=0.95); panels(b,3,3,1.05,2.7,w=0.95,doors={2})
panels(b,2,2,1.05,2.7,w=0.95)
# independent judge fix: 209 porch wraps SW corner only (text), was full-front
# slab cutting through/hiding south bay + cottage window
porch(b,11.2,16.4,front_cx=-3.1,front_w=6.2)
# half-hex bays south + west, cottage window centre south bay
prism(b,2.6,-8.45,1.5,0.5,3.9,mat='wall',n=6,phase=0)  # flat south face
b.box('glass',2.6,-9.82,1.15,2.85,1.15,0.14); b.box('trim',2.6,-9.84,2.85,3.25,1.3,0.14)
prism(b,-5.9,-2.0,1.5,0.5,3.9,mat='wall',n=6,phase=0.52)  # flat west face
b.box('glass',-7.32,-2.0,1.15,2.85,0.14,1.15)
b.chimney(0,1.6,h=RIDGE+0.8)
finish(b,ROOT/'models/montana/gallatin/models-by-gers'/f"{PLANS['87001838-209'][1]}.gltf")

# --- county-package candidate (2026-12-29 redo, 87001838 Spieth Houses - 204 N. Bozeman): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/f7702b83-6619-4cbe-a67f-952fb06aed82.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/f7702b83-6619-4cbe-a67f-952fb06aed82.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
