#!/usr/bin/env python3
"""Chelsea Family Hotel (78002750), Seattle — individual manual sculpt.
Evidence read/seen: S7: 4-story frame English Renaissance, U-plan 95x112ft courtyard 21x66ft, projecting bays, strapwork cornice, stucco parapet fretwork, tiled loggia; Photo from west viewed: stucco block, bay windows, parapet.
Footprint: Overture 2026-12-16.0 GERS 95c0b54a-2c25-4102-92c0-30bf21c1391f, plan 35.3x28.4 m, fill 0.86, azimuth 29.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 14.5 m, total 16.0 m. 4 stories; Overture h10.8 low (slope), eave 14.5.
Gaps: U-plan via footprint polygon; fretwork parapet simplified to trim parapet."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'95c0b54a-2c25-4102-92c0-30bf21c1391f','version':2,
  'outline':[[-122.3653796,47.6278797],[-122.3657066,47.6280075],[-122.3659426,47.6277313],[-122.3658025,47.6276765],[-122.365662,47.6278409],[-122.3655898,47.6278127],[-122.3657264,47.6276528],[-122.3656117,47.627608],[-122.3653796,47.6278797]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '78002750', '95c0b54a-2c25-4102-92c0-30bf21c1391f', 'Chelsea Family Hotel'
WALL, ROOF, ACCENT = (0.85, 0.8, 0.68, 1), (0.55, 0.3, 0.22, 1), (0.16, 0.22, 0.28, 1)
EAVE, TOTAL = 14.5, 16.0

def build():
    f = Frame(GERS, 29.9)  # u along principal facade azimuth, v depth
    # main mass: walls on the actual Overture footprint ring (plan metres, vertex-mean origin)
    ring = [[22.36, 11.44], [-2.17, 25.57], [-19.88, -4.96], [-9.37, -11.02], [1.17, 7.15], [6.59, 4.04], [-3.66, -13.64], [4.95, -18.59]]
    for i in range(len(ring)):
        a, b = ring[i], ring[(i + 1) % len(ring)]
        if abs(b[0]-a[0]) + abs(b[1]-a[1]) > 0.4:
            f.B.wall(a, b, 14.5, "wall", 0.0, 0.0)
    # flat roof cap: constrained triangulation of footprint polygon
    from shapely.geometry import Polygon as _Poly
    from shapely import constrained_delaunay_triangles as _cdt
    _poly = _Poly(ring)
    for _t in _cdt(_poly).geoms:
        _c = list(_t.exterior.coords)[:3]
        if _poly.covers(_t.centroid):
            f.B.g.triangle("roof", ml.P(_c[0], 14.5), ml.P(_c[1], 14.5), ml.P(_c[2], 14.5))
    for i in range(len(ring)):  # parapet
        a, b = ring[i], ring[(i + 1) % len(ring)]
        f.B.strip(a, b, 14.5, 14.95, "trim", 0.03)
    # openings: explicit bays on long footprint edges (front/side rhythm from evidence)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.057, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.057, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.057, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.057, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.205, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.205, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.205, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.205, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.352, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.352, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.352, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.352, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.5, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.5, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.5, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.5, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.648, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.648, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.648, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.648, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.795, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.795, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.795, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.795, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.943, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.943, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.943, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([22.36, 11.44], [-2.17, 25.57], 0.943, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.044, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.044, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.044, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.044, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.158, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.158, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.158, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.158, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.272, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.272, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.272, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.272, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.386, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.386, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.386, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.386, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.5, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.5, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.5, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.5, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.614, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.614, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.614, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.614, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.728, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.728, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.728, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.728, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.842, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.842, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.842, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.842, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.956, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.956, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.956, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-2.17, 25.57], [-19.88, -4.96], 0.956, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-19.88, -4.96], [-9.37, -11.02], 0.133, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-19.88, -4.96], [-9.37, -11.02], 0.133, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-19.88, -4.96], [-9.37, -11.02], 0.133, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-19.88, -4.96], [-9.37, -11.02], 0.133, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-19.88, -4.96], [-9.37, -11.02], 0.5, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-19.88, -4.96], [-9.37, -11.02], 0.5, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-19.88, -4.96], [-9.37, -11.02], 0.5, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-19.88, -4.96], [-9.37, -11.02], 0.5, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-19.88, -4.96], [-9.37, -11.02], 0.867, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-19.88, -4.96], [-9.37, -11.02], 0.867, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-19.88, -4.96], [-9.37, -11.02], 0.867, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-19.88, -4.96], [-9.37, -11.02], 0.867, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.08, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.08, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.08, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.08, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.29, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.29, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.29, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.29, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.5, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.5, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.5, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.5, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.71, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.71, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.71, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.71, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.92, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.92, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.92, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-9.37, -11.02], [1.17, 7.15], 0.92, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.08, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.08, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.08, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.08, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.29, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.29, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.29, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.29, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.5, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.5, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.5, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.5, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.71, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.71, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.71, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.71, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.92, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.92, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.92, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([6.59, 4.04], [-3.66, -13.64], 0.92, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-3.66, -13.64], [4.95, -18.59], 0.2, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-3.66, -13.64], [4.95, -18.59], 0.2, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-3.66, -13.64], [4.95, -18.59], 0.2, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-3.66, -13.64], [4.95, -18.59], 0.2, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([-3.66, -13.64], [4.95, -18.59], 0.8, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([-3.66, -13.64], [4.95, -18.59], 0.8, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([-3.66, -13.64], [4.95, -18.59], 0.8, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([-3.66, -13.64], [4.95, -18.59], 0.8, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.044, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.044, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.044, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.044, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.158, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.158, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.158, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.158, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.272, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.272, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.272, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.272, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.386, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.386, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.386, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.386, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.5, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.5, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.5, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.5, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.614, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.614, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.614, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.614, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.728, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.728, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.728, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.728, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.842, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.842, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.842, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.842, 1.6, 11.76, 13.76, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.956, 1.6, 0.9, 2.9, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.956, 1.6, 4.52, 6.52, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.956, 1.6, 8.14, 10.14, mullions=2)
    f.B.rect([4.95, -18.59], [22.36, 11.44], 0.956, 1.6, 11.76, 13.76, mullions=2)
    f.B.door([-2.17, 25.57], [-19.88, -4.96], 0.5, w=1.8, h0=0.0, h1=2.6, double=True)
    f.B.steps([-2.17, 25.57], [-19.88, -4.96], 0.5, w=2.4, top=0.45, n=3)
    # feature: bay_window [0, 11.0] (evidence)
    f.walls_rect(2.33, 4.53, -14.53, -13.68, 11.0)  # projecting bay
    f.hip_roof(2.33, 4.53, -14.53, -13.68, 11.0, 11.8, 0.7, over=0.15)
    f.rect([2.33, -14.53], [4.53, -14.53], 0.5, 1.3, 1.0, 10.5, mullions=2)
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stucco')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '4 stories; Overture h10.8 low (slope), eave 14.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'U-plan via footprint polygon; fretwork parapet simplified to trim parapet.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
