#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 85003235 Izaak Walton Inn, Essex -- MANUAL bespoke.
# Evidence read/viewed 2026-12-28: Section 7 + photos (railroad/west facade
# with two shed dormers, town/east facade, gable end half-timbering).
# 1939 2.5-story Craftsman wood-frame hotel, bevel siding first floor,
# mock half-timber + rough stucco upper, large overhanging clipped gable
# dark sheet-metal roof, large shed dormers, knee braces, two entrances
# shed porches with gable pediments, massive exterior chimney east facade,
# interior chimney west roof, regular 6/1 sash, fire escapes both ends.
# Match: nearest b5a98058 LOGE Glacier, 290 Izaak Walton Inn Rd inside,
# 534.5m2, 3 floors h7.04, assumptive. Long axis N-S in footprint.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b5a98058-f105-4f04-972f-6d07de800cc7','version':3,
  'outline':[[-113.6118157,48.2788397],[-113.6119613,48.2788518],[-113.6119842,48.2787297],[-113.6120103,48.2787319],[-113.6120205,48.2786771],[-113.6120376,48.2786786],[-113.6120678,48.2785181],[-113.6119168,48.2785056],[-113.6119138,48.2785215],[-113.6118784,48.2785185],[-113.6118646,48.2785921],[-113.611784,48.2785854],[-113.6117753,48.2786314],[-113.611767,48.2786759],[-113.6118452,48.2786824],[-113.6118157,48.2788397]]},
]
footprints.use(FOOTPRINTS, name='Izaak Walton Inn')
from _oregon_tranche1_helpers import gable_prism, hip_prism
from _big_horn_helpers import band, panels, win, shed_dormer
REF = '85003235'; GERS = 'b5a98058-f105-4f04-972f-6d07de800cc7'
b = B(REF, wall=(0.82, 0.78, 0.68), roof=(0.32, 0.26, 0.22),
      trim=(0.30, 0.22, 0.16), accent=(0.45, 0.36, 0.27))
b.colors['glass'] = (0.20, 0.26, 0.28); b.colors['stone'] = (0.55, 0.52, 0.48)
b.colors['door'] = (0.28, 0.19, 0.12); b.colors['siding'] = (0.48, 0.40, 0.31)
EAVE, RIDGE = 6.85, 10.7
b.walls(EAVE, mat='wall')
band(b, 0, 0.5, 'stone', 0.08)                        # poured concrete foundation
band(b, 0.5, 3.25, 'siding', 0.06)                    # bevel siding first floor
band(b, 3.25, 3.45, 'trim', 0.10)                     # belt course
# half-timber verticals on long facades (upper story), proud dark strips
# INDEP JUDGE render4: half-timber verticals were reversed-slope (hidden south /
# floating north); place them ON the actual stepped long facades + diagonals (photos 1/3/5 dense grid)
for i in range(14):
    y = -15.5 + i * 2.6
    xw = -12.0 + (y + 15.8) * 0.115 if y < 2 else -8.55 + (y - 2) * 0.16   # west wall x(y)
    xe = 9.9 - max(0, y - 1.6) * 0.42 if y > -8 else 3.2 + (y + 15.8) * 0.72  # east wall x(y) approx
    if -16 < y < 19: b.box('trim', xw - 0.08, y, 3.45, EAVE, 0.26, 0.26)
    if -15 < y < 2.5: b.box('trim', xe + 0.08, y, 3.45, EAVE, 0.26, 0.26)
for i in range(7):  # diagonal braces between verticals, upper story
    y = -13.5 + i * 4.6
    xw = -12.0 + (y + 15.8) * 0.115 if y < 2 else -8.55 + (y - 2) * 0.16
    b.box('trim', xw - 0.10, y, 4.0, 6.4, 0.18, 0.18, yaw=0.0)
# clipped gable: hip prism long ridge approximates jerkinhead ends
hip_prism(b, -1.6, 1.0, 15.5, 38.5, EAVE, RIDGE, over=0.85, ridge_frac=0.80)
# two large shed dormers, west (railroad) roof slope, photo 1
# INDEP JUDGE: photo dormers are LARGE shed dormers spanning ~1/3 facade each, 4 lights
shed_dormer(b, -7.3, 10.5, 'W', width=10.5, z0=7.0, z1=9.7, depth=3.2, mat='wall', nwin=4)
shed_dormer(b, -8.5, -8.5, 'W', width=10.5, z0=7.0, z1=9.7, depth=3.2, mat='wall', nwin=4)
# east dormer omitted in render4 view: slab floated over ridge from west azimuth; west pair is photo1 evidence
# entrances: west railroad + east town, shed porch + gable pediment
for (x, y, face) in [(-10.3, 0.5, 'W'), (8.6, -4.5, 'E')]:
    s = -1 if face == 'W' else 1
    b.box('accent', x, y, 0, 0.35, 2.2, 5.2)          # porch deck
    b.box('roof', x, y, 2.95, 3.2, 2.6, 5.8)          # shed porch roof
    for dy in (-2.5, 2.5):
        b.box('trim', x + s * 0.95, y + dy, 0, 2.95, 0.24, 0.24)
    gable_prism(b, x - s * 0.4, y, 1.6, 3.4, 3.2, 4.35, axis='x', over=0.25, gable_mat='wall')
    b.box('door', x - s * 1.15, y, 0.05, 2.45, 0.18, 1.15)
    b.box('stone', x + s * 1.5, y, 0, 0.3, 1.1, 2.0)  # steps
# regular 6/1 sash, both floors, long facades via footprint edges
panels(b, 14, 6, 1.05, 2.65, w=0.95)                  # east north long, 1st
panels(b, 14, 6, 4.05, 5.65, w=0.95)                  # east north long, 2nd
panels(b, 11, 2, 1.05, 2.65, w=0.95); panels(b, 11, 2, 4.05, 5.65, w=0.95)
panels(b, 12, 2, 1.05, 2.65, w=0.95); panels(b, 12, 2, 4.05, 5.65, w=0.95)
panels(b, 1, 4, 1.05, 2.65, w=0.95); panels(b, 1, 4, 4.05, 5.65, w=0.95)   # west north
panels(b, 5, 6, 1.05, 2.65, w=0.95); panels(b, 5, 6, 4.05, 5.65, w=0.95)   # west south
panels(b, 0, 3, 1.05, 2.65, w=0.95); panels(b, 0, 3, 4.05, 5.65, w=0.95)   # north gable end
panels(b, 6, 3, 1.05, 2.65, w=0.95); panels(b, 6, 3, 4.05, 5.65, w=0.95)   # south gable end
# massive exterior chimney east facade + interior chimney west roof
b.colors['brick']=(0.52,0.36,0.28)
b.box('brick', 8.9, 6.5, 0, 11.15, 1.05, 1.45)  # INDEP JUDGE slimmer: photo5 tall narrow stack, not tower
b.box('stone', 8.9, 6.5, 11.15, 11.38, 1.3, 1.7)
b.box('stone', -4.6, 12.5, 8.6, 11.5, 0.85, 0.85)
for zz in (4.55, 5.75):  # INDEP JUDGE rails segmented onto actual west wall line
    for yc in (-11, -3, 5, 13):
        xw = -12.0 + (yc + 15.8) * 0.115 if yc < 2 else -8.55 + (yc - 2) * 0.16
        b.box('trim', xw - 0.10, yc, zz, zz + 0.22, 0.2, 7.6, yaw=0.11 if yc < 2 else 0.16)
    b.box('trim', 9.55, -4.0, zz, zz + 0.22, 0.2, 12.0, yaw=-0.05)
# sign band between floors, west centre (IZAAK WALTON INN, no text modeled)
b.box('trim', -9.85, 0.5, 3.5, 3.95, 0.18, 9.0)
# knee braces under eaves, west + east
for i in range(7):
    y = -14 + i * 5.2
    b.box('trim', -9.9, y, 6.05, 6.85, 0.22, 0.22, yaw=0.6)
    b.box('trim', 7.4, y, 6.05, 6.85, 0.22, 0.22, yaw=-0.6)
# fire-escape platforms, north + south gable ends (simplified, labelled)
for (x, y) in [(1.0, 21.6), (-6.4, -17.9)]:
    b.box('trim', x, y, 3.3, 3.45, 3.4, 1.1)
    b.box('trim', x, y, 6.1, 6.25, 3.4, 1.1)
    for dx in (-1.55, 1.55):
        b.box('trim', x + dx, y, 0, 6.25, 0.16, 0.16)
finish(b, ROOT / f'models/montana/flathead/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 85003235 Izaak Walton Inn): this bespoke
# script's legacy finish writes models/montana/flathead/models-by-gers/b5a98058-f105-4f04-972f-6d07de800cc7.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/flathead/models-by-gers/b5a98058-f105-4f04-972f-6d07de800cc7.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
