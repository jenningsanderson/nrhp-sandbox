#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88001093 Schoenberger, Charlie, Homestead, Big Prairie -- MANUAL bespoke, HELD.
# Evidence read/viewed 2026-12-28: site form + site map + photos (ca.1918 NW
# view, SE view with east porch, distant east view with stable south).
# Residence 1916-17 two-story peeled log, cement chinking, square notch,
# 19x27ft, overhanging gable sheet-metal roof log purlins, symmetrical
# 8/1 first / 6/1 second sash, central south entrance gabled overdoor,
# east full-width screened porch split-log apron ca.1950, central stovepipe.
# Match: 5e5cbbce is residence site (site map north + 10722 address inside)
# but footprint 15.9x8.5m is ~2.7x core area -> HELD, evidence form sculpted
# at true 19x27ft size centred in footprint, excluded from manifest.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'5e5cbbce-373a-4a8e-9880-85e03e1e822c','version':1,
  'outline':[[-114.3244439,48.8087852],[-114.3244348,48.8087087],[-114.324223,48.8087148],[-114.3242317,48.808786],[-114.3244439,48.8087852]]},
]
footprints.use(FOOTPRINTS, name='Schoenberger, Charlie, Homestead')
from _oregon_tranche1_helpers import gable_prism
from _big_horn_helpers import win, screen_porch
REF = '88001093'; GERS = '5e5cbbce-373a-4a8e-9880-85e03e1e822c'
b = B(REF, wall=(0.45, 0.33, 0.21), roof=(0.62, 0.63, 0.62),
      trim=(0.58, 0.45, 0.30), accent=(0.70, 0.66, 0.58))
b.colors['glass'] = (0.20, 0.26, 0.28); b.colors['stone'] = (0.55, 0.53, 0.50)
b.colors['door'] = (0.27, 0.18, 0.11); b.colors['chink'] = (0.74, 0.70, 0.62)
CX, CY = b.cx, b.cy
W, D = 8.23, 5.79            # 27 x 19 ft, true size inside oversize footprint
EAVE, RIDGE = 5.35, 7.75
b.box('stone', CX, CY, 0, 0.4, W + 0.25, D + 0.25)    # concrete foundation 1950s
b.box('wall', CX, CY, 0, EAVE, W, D)                  # log core
for i in range(11):                                   # log courses/chinking S+N faces
    z = 0.55 + i * 0.44
    b.box('chink', CX, CY - D / 2 - 0.03, z, z + 0.07, W, 0.08)
    b.box('chink', CX, CY + D / 2 + 0.03, z, z + 0.07, W, 0.08)
for i in range(7):                                    # exposed 2nd-story log joist ends, south
    b.box('trim', CX - W / 2 + 0.6 + i * 1.16, CY - D / 2 - 0.14, 2.88, 3.06, 0.2, 0.32)
gable_prism(b, CX, CY, W, D, EAVE, RIDGE, axis='x', over=0.65, gable_mat='wall')
# log purlin ends under gable overhangs
for sx in (-1, 1):
    for yy in (-1.9, 0, 1.9):
        b.box('trim', CX + sx * (W / 2 + 0.45), CY + yy, EAVE + 0.55, EAVE + 0.78, 0.9, 0.24)
# east full-width screened porch, split-log apron
screen_porch(b, CX + W / 2 + 1.05, CY, 2.1, D - 0.3, h=2.75, face='E', door_frac=0.5)
b.box('roof', CX + W / 2 + 1.05, CY, 2.95, 3.10, 2.45, D - 0.1)
for i in range(7):  # render2 porch screen mullions, screen was solid dark
    b.box('trim', CX + W / 2 + 2.16, CY - D / 2 + 0.45 + i * 0.82, 0.85, 2.75, 0.22, 0.22)
# central south entrance, gabled overdoor, concrete stoop
b.box('door', CX, CY - D / 2 - 0.08, 0.05, 2.3, 1.0, 0.18)
gable_prism(b, CX, CY - D / 2 - 0.55, 1.9, 1.3, 2.55, 3.35, axis='y', over=0.25, gable_mat='wall')
for sx in (-0.8, 0.8):
    b.box('trim', CX + sx, CY - D / 2 - 1.05, 0, 2.55, 0.2, 0.2)
b.box('stone', CX, CY - D / 2 - 0.65, 0, 0.3, 1.7, 1.1)
# symmetrical windows: south 8/1 first, 6/1 second; north same; west gable pair
# INDEP JUDGE render4 (held form): windows were door-height slits; 8/1 + smaller 6/1 proportions
for dx in (-2.9, -1.45, 1.45, 2.9):
    win(b, CX + dx, CY - D / 2 - 0.06, 1.15, 2.4, w=0.8)
    win(b, CX + dx, CY + D / 2 + 0.06, 1.15, 2.4, w=0.8)
for dx in (-2.9, -1.45, 0, 1.45, 2.9):
    win(b, CX + dx, CY - D / 2 - 0.06, 3.75, 4.85, w=0.7)
    win(b, CX + dx, CY + D / 2 + 0.06, 3.75, 4.85, w=0.7)
for dy in (-1.45, 1.45):
    win(b, CX - W / 2 - 0.06, CY + dy, 0.95, 2.45, w=0.85, yaw=math.pi / 2)
    win(b, CX - W / 2 - 0.06, CY + dy, 3.55, 4.85, w=0.75, yaw=math.pi / 2)
win(b, CX - W / 2 - 0.06, CY, 5.7, 6.7, w=0.65, yaw=math.pi / 2)   # west gable attic
win(b, CX + W / 2 + 0.06, CY, 5.7, 6.7, w=0.65, yaw=math.pi / 2)  # JUDGE east gable window, was blank
for i in range(6):  # JUDGE east gable log/chink lines
    z = 3.2 + i * 0.44
    b.box('chink', CX + W / 2 + 0.03, CY, z, z + 0.07, 0.08, D - 1.2)
# central stovepipe
b.box('stone', CX, CY, RIDGE - 0.4, RIDGE + 1.15, 0.34, 0.34)
finish(b, ROOT / f'models/montana/flathead/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 88001093 Schoenberger, Charlie, Homestead): this bespoke
# script's legacy finish writes models/montana/flathead/models-by-gers/5e5cbbce-373a-4a8e-9880-85e03e1e822c.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/flathead/models-by-gers/5e5cbbce-373a-4a8e-9880-85e03e1e822c.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
