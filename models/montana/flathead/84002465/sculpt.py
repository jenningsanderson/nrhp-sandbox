#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 84002465 Bull Head Lodge and Studio, Apgar -- MANUAL bespoke.
# Evidence read/viewed 2026-12-28: Section 7 + photos (lodge east elevation,
# studio east elevation, studio chimney west). Lodge 1916 one-story cedar log,
# mortar chinking, west log+frame clapboard addition, eight-light casements
# pairs/triplets, wood-shingle gable, skylight centre ca.1930, stucco brick
# chimney south side, front porch branch railings, stone/log piers.
# Match: nearest 7b9a53f6 cabin 20.7x11.1m, 489 Grist Rd inside, assumptive.
# Studio (contributing #2, separate footprint) NOT modeled.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7b9a53f6-0049-4412-bb6b-9751b74d19f8','version':1,
  'outline':[[-113.9970459,48.5330228],[-113.99704,48.532923],[-113.9967604,48.5329303],[-113.9967663,48.53303],[-113.9970459,48.5330228]]},
]
footprints.use(FOOTPRINTS, name='Bull Head Lodge and Studio')
from _oregon_tranche1_helpers import gable_prism
from _big_horn_helpers import band, panels, win
REF = '84002465'; GERS = '7b9a53f6-0049-4412-bb6b-9751b74d19f8'
b = B(REF, wall=(0.42, 0.30, 0.19), roof=(0.30, 0.24, 0.18),
      trim=(0.55, 0.42, 0.28), accent=(0.62, 0.55, 0.44))
b.colors['glass'] = (0.20, 0.26, 0.28); b.colors['stone'] = (0.52, 0.50, 0.46)
b.colors['door'] = (0.25, 0.17, 0.11); b.colors['chink'] = (0.72, 0.68, 0.60)
EAVE, RIDGE = 3.0, 7.25  # INDEP JUDGE render4: photo roof ~42deg, was shallow 26deg slab
b.walls(EAVE, mat='wall')
band(b, 0, 0.45, 'stone', 0.08)                       # stone/log pier foundation
for i in range(6):                                    # log courses + chinking lines
    band(b, 0.55 + i * 0.42, 0.62 + i * 0.42, 'chink', 0.045)
# west clapboard addition (photo left), proud overlay west 4.5m
b.box('accent', -6.1, -1.0, 0, EAVE, 4.6, 11.55)  # render2: proud of log bands
for i in range(5):
    b.box('trim', -6.1, -6.86, 0.6 + i * 0.5, 0.68 + i * 0.5, 4.6, 0.12)
gable_prism(b, b.cx, b.cy, 20.6, 11.0, EAVE, RIDGE, axis='x', over=0.55, gable_mat='wall')
# south front porch, branch railings, entry gable (photo centre-left)
b.box('stone', -0.6, -7.35, 0, 0.35, 4.6, 1.9)       # porch deck
for x in (-2.7, -0.6, 1.5):
    b.box('trim', x, -8.15, 0, 2.55, 0.22, 0.22)      # posts
b.box('trim', -0.6, -8.15, 0.95, 1.08, 4.6, 0.14)    # branch top rail
for x in (-2.2, -1.4, 0.1, 0.9):
    b.box('trim', x, -8.15, 0.35, 0.95, 0.12, 0.12, yaw=0.5)  # branch balusters
gable_prism(b, -0.6, -7.35, 4.9, 2.2, 2.55, 3.55, axis='y', over=0.3, gable_mat='wall')
b.box('accent', -6.1, -6.84, 0, EAVE, 4.6, 0.14)  # JUDGE clapboard south face over log bands
b.box('door', -1.65, -6.70, 0.05, 2.25, 1.05, 0.2)  # JUDGE door off centre post
b.box('trim', -0.6, -8.22, 0.45, 0.57, 4.6, 0.12)  # render2 lower branch rail
# south windows: big triplet east (photo right), pair in west addition, pair centre-east
# INDEP JUDGE: photo shows ONE wide multi-light casement group, not 3 door-height slits
win(b, 6.7, -6.55, 1.15, 2.45, w=3.4)
for x in (5.85, 6.7, 7.55):
    b.box('trim', x, -6.68, 1.15, 2.45, 0.12, 0.12)
for x in (-7.3, -5.4):
    win(b, x, -6.92, 1.05, 2.35, w=1.0)  # render2: on addition face
win(b, 2.6, -6.55, 1.05, 2.35, w=1.0)
# east gable end window + north pairs (inferred, labelled in REVIEW)
win(b, 12.55, -1.0, 1.05, 2.35, w=1.1, yaw=math.pi / 2)
win(b, 12.35, -1.0, 4.1, 5.1, w=0.7, yaw=math.pi / 2)  # INDEP JUDGE raised with steeper gable
panels(b, 3, 4, 1.05, 2.35, w=1.0)                   # north long wall
panels(b, 0, 2, 1.05, 2.35, w=1.0)                   # west end
# skylight centre south roof slope (ca.1930)
b.box('glass', 2.2, -3.6, 5.35, 5.52, 1.7, 1.5, yaw=0)  # INDEP JUDGE skylight on steeper slope
# stucco brick chimney, south side of ridge west-centre
b.box('accent', -3.2, -1.6, 3.4, 7.7, 0.8, 0.8)  # INDEP JUDGE chimney clears raised ridge (photo: small stack)
b.box('stone', -3.2, -1.6, 7.7, 7.88, 0.95, 0.95)
finish(b, ROOT / f'models/montana/flathead/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 84002465 Bull Head Lodge and Studio): this bespoke
# script's legacy finish writes models/montana/flathead/models-by-gers/7b9a53f6-0049-4412-bb6b-9751b74d19f8.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/flathead/models-by-gers/7b9a53f6-0049-4412-bb6b-9751b74d19f8.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
