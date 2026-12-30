#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87001828 Panton House, 801 S. Seventh (1893) -- MANUAL bespoke.
# Evidence: nomination text read + Photos p.1 viewed (looking SW, east front).
# Detached 2.5-storey L-plan brick-veneer house, open front porch with paneled
# supports + beveled-siding apron, two-bay asymmetrical facade, two offset
# front entrances (frame vestibule before north entrance), half-hexagonal
# two-storey bay protruding from southern ell, 1/1 sash, fixed cottage window
# on east facade, concrete foundation, cross-gable roof black-brown asphalt
# shingles, gable dormers, boxed eaves, one central brick chimney.
# Match (latest Overture 2026-12-16.0): NRHP point is ~1 km east of 801 S 7th
# Ave; all queue candidates rejected by contained addresses (131/129/133 E
# Alderson, 114 E College). Reassigned by exact road/number convergence to
# 366a865f, first house S of College on W side of S 7th Ave (803 S 7th address
# point inside footprint; 801 absent in Overture), 161 m2, front east.
# Assumptive flagged. ML height 4.93 rejected for 2.5 storeys: eave 6.0/ridge 9.2.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _gallatin_churn_builder import B, finish, ROOT, PLANS
import footprints
FOOTPRINTS=[
 {'gersId':'366a865f-f021-4336-8e02-650994fa75f9','version':2,
  'outline':[[-111.0469012,45.6711081],[-111.047077,45.6711101],[-111.0470794,45.6710043],[-111.0469037,45.6710023],[-111.0469012,45.6711081]]},
]
footprints.use(FOOTPRINTS)
from _oregon_tranche1_helpers import panels, band, gable_prism, dormer, prism
REF='87001828'; GERS=PLANS[REF][1]
b=B(REF, wall=(0.52,0.30,0.22), roof=(0.24,0.20,0.17), trim=(0.88,0.84,0.74), accent=(0.15,0.19,0.23))
b.colors['brick']=(0.52,0.30,0.22); b.colors['siding']=(0.82,0.78,0.68)
EAVE,RIDGE=6.0,9.2
b.walls(EAVE,mat='wall'); band(b,0,0.55,'trim',0.07); band(b,5.75,6.0,'trim',0.10)
# cross gable: main ridge E-W (front gable east, photo) + N-S cross wing
gable_prism(b,-0.4,0,13.6,11.7,EAVE,RIDGE,axis='x',over=0.35,gable_mat='wall')
gable_prism(b,2.6,-1.2,8.5,11.7,EAVE-0.25,RIDGE-0.7,axis='y',over=0.3,gable_mat='wall')
# east front (edge3): two offset entrances + cottage window; upper 1/1 sash
panels(b,3,3,0.05,2.6,w=1.05,doors={0,2})
panels(b,3,3,3.55,5.35,w=0.95)
b.box('glass',6.95,0.0,6.7,7.7,0.14,0.8)  # gable window
# open front porch across east facade: flat/shed roof, paneled supports, apron
b.box('roof',7.65,0,3.15,3.38,1.7,10.6)
b.box('siding',8.42,0,0.12,0.78,0.16,10.6)  # render1 fix: apron too tall  # beveled apron
for y in (-5.0,-2.5,0.0,2.5,5.0):
    b.box('trim',8.35,y,0.9,3.15,0.24,0.24)
# frame vestibule before north entrance
b.box('siding',7.45,3.7,0,2.75,1.15,1.5); b.box('roof',7.45,3.7,2.75,2.95,1.35,1.7)
# half-hexagonal two-storey bay on southern ell (south edge, east end)
# independent judge fix: phase=0 gives flat south bay face; windows flush on
# south/SW/SE faces (was point-south prism, windows floating as dark slits)
prism(b,4.6,-6.15,1.55,0.35,5.7,mat='wall',n=6,phase=0)
for zz in (1.25,3.85):
    b.box('glass',4.6,-7.55,zz,zz+1.55,1.05,0.14)
    b.box('glass',3.37,-6.88,zz,zz+1.55,0.75,0.14,yaw=-1.04)
    b.box('glass',5.83,-6.88,zz,zz+1.55,0.75,0.14,yaw=1.04)
# side/rear windows inferred from 1/1 sash description
panels(b,0,3,3.55,5.35,w=0.95); panels(b,0,3,1.05,2.75,w=0.95)
panels(b,2,1,3.55,5.35,w=0.95)  # judge fix: south panels collided with bay windows
panels(b,1,3,3.55,5.35,w=0.95); panels(b,1,2,1.05,2.75,w=0.95,doors={0})
dormer(b,-2.5,3.9,6.35,w=1.15,d=1.25,h=1.15,yaw=0)
dormer(b,-2.5,-3.9,6.35,w=1.15,d=1.25,h=1.15,yaw=3.14159)
b.chimney(-0.6,0,h=RIDGE+0.85)
out=ROOT/'models/montana/gallatin/models-by-gers'/f'{GERS}.gltf'
finish(b,out)

# --- county-package candidate (2026-12-29 redo, 87001828 Panton House): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/366a865f-f021-4336-8e02-650994fa75f9.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/366a865f-f021-4336-8e02-650994fa75f9.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
