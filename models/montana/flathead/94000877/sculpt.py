#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 94000877 Continental Oil Company Filling Station, 35 First Ave, Kalispell
# -- MANUAL bespoke. Evidence read/viewed 2026-12-28: Section 7 + photos
# (south front gable, side elevation steep roof + chimney, corner view
# cross-gable + diagonal siding). Ca.1932 Tudor Revival domestic filling
# station, brick veneer, steep wood-shingle gable slightly flared eaves,
# cross-gable front, narrow gable windows, 6/12-light + picture windows,
# south diagonal siding over two garage bays, south entry half-timbering
# + CONOCO outline, west board door iron strap hinges.
# Match: reassigned 16912760 (exact 35 1st Avenue East inside, 111.3m2);
# nearest two are oversize merged commercial blocks, rejected.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'16912760-fe3b-4e74-847e-8563b27576fc','version':2,
  'outline':[[-114.3117543,48.1983277],[-114.3117269,48.198254],[-114.3115565,48.1982823],[-114.311583,48.198357],[-114.3117543,48.1983277]]},
]
footprints.use(FOOTPRINTS, name='Continental Oil Company Filling Station')
from _oregon_tranche1_helpers import gable_prism
from _big_horn_helpers import band, win
REF = '94000877'; GERS = '16912760-fe3b-4e74-847e-8563b27576fc'
b = B(REF, wall=(0.58, 0.38, 0.29), roof=(0.34, 0.27, 0.21),
      trim=(0.72, 0.62, 0.50), accent=(0.48, 0.36, 0.24))
b.colors['glass'] = (0.20, 0.26, 0.28); b.colors['stone'] = (0.56, 0.53, 0.49)
b.colors['door'] = (0.30, 0.20, 0.13)
YAW = 0.235                      # footprint long-axis tilt, rad (~13.5 deg)
CX, CY = b.cx, b.cy
def L(u, v):
    """local (along long axis, across) -> plan xy, origin footprint centre"""
    return (CX + u * math.cos(YAW) - v * math.sin(YAW),
            CY + u * math.sin(YAW) + v * math.cos(YAW))
EAVE, RIDGE = 3.05, 6.75
b.walls(EAVE, mat='wall')
band(b, 0, 0.35, 'stone', 0.07)                       # concrete foundation
# main steep gable along long axis + flared eave skirt
gable_prism(b, CX, CY, 12.9, 8.35, EAVE, RIDGE, axis='x', over=0.5, gable_mat='wall', yaw=YAW)
gable_prism(b, CX, CY, 13.15, 8.9, EAVE - 0.28, EAVE + 0.55, axis='x', over=0.35, gable_mat='wall', yaw=YAW)
# front cross-gable projecting south, west-centre (photo front face)
fx, fy = L(-2.6, -3.9)  # INDEP JUDGE render4: cross-gable projects further south, was swallowed by main roof
b.box('wall', fx, fy, 0, EAVE, 6.9, 4.2, yaw=YAW)
gable_prism(b, fx, fy, 6.9, 6.4, EAVE, 7.05, axis='y', over=0.4, gable_mat='wall', yaw=YAW)  # INDEP JUDGE steep front gable = photo1 dominant face
# front face (south, v=-4.85): door, picture window, two narrow windows, attic slit
for (u, w, h0, h1, mat) in [(-4.9, 0.75, 0.95, 2.35, 'glass'), (-3.6, 0.75, 0.95, 2.35, 'glass'),
                            (-1.9, 1.0, 0.05, 2.35, 'door'), (-0.2, 1.55, 0.85, 2.35, 'glass')]:
    x, y = L(u, -6.05)  # INDEP JUDGE on projected cross-gable front face
    win(b, x, y, h0, h1, w=w, yaw=YAW, mat=mat)
x, y = L(-2.6, -7.15); win(b, x, y, 4.3, 5.6, w=0.42, yaw=YAW)   # INDEP JUDGE attic slit high in steep gable (photo1)
# CONOCO letter outline band above entry (letters not modeled)
x, y = L(-2.6, -6.18); b.box('trim', x, y, 2.62, 2.88, 4.6, 0.16, yaw=YAW)  # INDEP JUDGE CONOCO band on front face
# half-timber panel below picture window
x, y = L(-0.2, -6.08); b.box('accent', x, y, 0.18, 0.78, 1.55, 0.12, yaw=YAW)
# south-east diagonal siding over two garage bays
x, y = L(3.9, -4.28); b.box('accent', x, y, 0, 2.75, 4.9, 0.16, yaw=YAW)
# INDEP JUDGE chevron attempt removed: rendered diamond lattice, photo is single-direction diagonal boards per bay
for i in range(7):  # JUDGE true elevation diagonals (custom quads, plan-yaw read as stripes)
    u0 = 1.75 + i * 0.68
    pts = [L(u0, -4.42), L(u0 + 0.34, -4.42), L(u0 + 1.15, -4.42), L(u0 + 0.81, -4.42)]
    b.quad('trim', [pts[0][0], 0.15, -pts[0][1]], [pts[1][0], 0.15, -pts[1][1]],
           [pts[2][0], 2.6, -pts[2][1]], [pts[3][0], 2.6, -pts[3][1]])
# east gable end: second entry + narrow attic window
x, y = L(6.55, -1.2); win(b, x, y, 0.05, 2.3, w=0.95, yaw=YAW + math.pi / 2, mat='door')
x, y = L(6.55, 0.6); win(b, x, y, 0.95, 2.3, w=0.85, yaw=YAW + math.pi / 2)
x, y = L(6.5, 0); win(b, x, y, 4.2, 5.3, w=0.4, yaw=YAW + math.pi / 2)
# west door, vertical boards + strap hinges (west gable end)
x, y = L(-6.55, 0.4); win(b, x, y, 0.05, 2.3, w=1.0, yaw=YAW + math.pi / 2, mat='door')
x, y = L(-6.62, 0.4); b.box('stone', x, y, 1.55, 1.72, 0.12, 0.95, yaw=YAW)
x, y = L(-6.5, -1.6); win(b, x, y, 0.95, 2.3, w=0.8, yaw=YAW + math.pi / 2)
# north long wall windows (inferred rhythm, labelled)
for u in (-4.2, -1.4, 1.4, 4.2):
    x, y = L(u, 4.28); win(b, x, y, 0.95, 2.35, w=0.9, yaw=YAW)
# brick chimney near ridge, east-centre (photos)
x, y = L(2.2, 0.4)
b.box('wall', x, y, 5.2, 7.55, 0.95, 0.95, yaw=YAW)
b.box('stone', x, y, 7.55, 7.78, 1.15, 1.15, yaw=YAW)
finish(b, ROOT / f'models/montana/flathead/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 94000877 Continental Oil Company Filling Station): this bespoke
# script's legacy finish writes models/montana/flathead/models-by-gers/16912760-fe3b-4e74-847e-8563b27576fc.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/flathead/models-by-gers/16912760-fe3b-4e74-847e-8563b27576fc.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
