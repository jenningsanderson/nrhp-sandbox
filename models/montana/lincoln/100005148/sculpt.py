#!/usr/bin/env python3
"""MANUAL bespoke: The Heritage Museum (100005148), 34067 US 2, Libby.
NPS Text/Photos PDFs returned 1965-byte PNG placeholder (not digitized,
2020 listing) - labeled gap. Evidence: Historic Montana sign text
(12-sided log building, 130-ft-diameter first floor, 30-ft-diameter
cupola, hand-peeled/notched larch+lodgepole, Neotraditional Rustic,
shell complete 1976) + nomination facade photo (viewed: low log walls,
very wide low-pitched 12-facet metal roof, central log cupola with own
low conical metal roof, almost no windows) + front photo (viewed: wooden
double entrance doors, second wooden door right, log ends at corners,
reddish-brown standing-seam roof). Facade WEST per caption 'looking east
at facade'. Footprint: OSM 12-gon 41.8m bbox matches 130ft=39.6m + roof
overhang - used as-is, walls on polygon. Heights by photo proportion +
person scale: wall eave 4.0, main roof to cupola base 8.1, cupola wall
to 10.7, cupola roof apex 12.9 (iter1 cupola too squat, raised). Overture ML 5.43 rejected as roof-surface
average, flagged. Other site buildings (cookhouse/pavilion/hall) NOT modeled.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'a6834987-98e1-4b86-a312-c828b4a483ce','version':2,
  'outline':[[-115.5432266,48.3723485],[-115.543375,48.3723357],[-115.5434949,48.3722729],[-115.5435427,48.3721865],[-115.5435234,48.3720865],[-115.5434278,48.3720069],[-115.5432916,48.3719691],[-115.5431524,48.3719853],[-115.5430345,48.3720447],[-115.5429776,48.3721331],[-115.5429959,48.372231],[-115.5430904,48.37231],[-115.5432266,48.3723485]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100005148", "a6834987-98e1-4b86-a312-c828b4a483ce"
EAVE, CUP_BASE, CUP_EAVE, APEX = 4.0, 8.1, 10.7, 12.9

def ring(cx, cy, r, n=12, phase=0.0):
    return [[cx + r * math.cos(phase + 2 * math.pi * i / n),
             cy + r * math.sin(phase + 2 * math.pi * i / n)] for i in range(n)]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
    # log walls on the 12 footprint faces + horizontal log courses
    for i in range(len(pts)):
        a, bb = pts[i], pts[(i + 1) % len(pts)]
        B.wall(a, bb, EAVE, "wall")
        B.strip(a, bb, 0, 0.3, "accent", 0.04)
        y = 0.62
        while y < EAVE - 0.2:
            B.strip(a, bb, y, y + 0.09, "accent", 0.03)
            y += 0.52
        # protruding log ends at each corner
        B.column(a[0], a[1], 0, EAVE, r=0.17, mat="wall", square=True)
    # main roof: 12 facets from overhung eave ring to cupola base ring
    def scaled(d):
        out = []
        for p in pts:
            vx, vy = p[0] - cx, p[1] - cy; L = math.hypot(vx, vy) or 1
            out.append([p[0] + vx / L * d, p[1] + vy / L * d])
        return out
    eave_ring = scaled(1.15)
    # cupola phase aligned to footprint vertices
    phase = math.atan2(pts[0][1] - cy, pts[0][0] - cx)
    cup = ring(cx, cy, 4.57, 12, phase)          # 30 ft diameter = 9.14m
    for i in range(12):
        a, bb = eave_ring[i], eave_ring[(i + 1) % 12]
        c, d = cup[(i + 1) % 12], cup[i]
        B.roof_quad("roof", (a, EAVE), (bb, EAVE), (c, CUP_BASE), (d, CUP_BASE))
        # eave fascia + exposed log rafter tails
        B.strip(a, bb, EAVE - 0.22, EAVE + 0.02, "accent", 0.03)
    # cupola: log drum (12 faces), log courses, corner log ends
    for i in range(12):
        a, bb = cup[i], cup[(i + 1) % 12]
        B.wall(a, bb, CUP_EAVE, "wall", CUP_BASE - 0.25, 0)
        for y in (8.35, 8.95, 9.55):
            B.strip(a, bb, y, y + 0.09, "accent", 0.03)
        B.column(a[0], a[1], CUP_BASE - 0.2, CUP_EAVE, r=0.15, mat="wall", square=True)
    # cupola roof: overhung 12-facet cone to apex
    cup_eave = ring(cx, cy, 5.55, 12, phase)
    for i in range(12):
        a, bb = cup_eave[i], cup_eave[(i + 1) % 12]
        g.triangle("roof", P(a, CUP_EAVE), P(bb, CUP_EAVE), P([cx, cy], APEX))
    g.cylinder("accent", [cx, APEX - 0.15, -cy], 0.16, 0.5, segments=8)
    # entrance: west faces (caption looking east). Westmost vertex pts[3];
    # doors on its two flanking faces, main double door on SW face.
    # find faces with outward normal pointing west-ish
    west = []
    for i in range(len(pts)):
        a, bb = pts[i], pts[(i + 1) % len(pts)]
        mx, my = (a[0] + bb[0]) / 2 - cx, (a[1] + bb[1]) / 2 - cy
        west.append((mx, i, a, bb))
    west.sort()
    for rank, (mx, i, a, bb) in enumerate(west[:2]):
        if rank == 0:
            B.rect(a, bb, 0.5, 1.9, 0.12, 2.85, mat="wall", mullions=1)
            B.steps(a, bb, 0.5, w=2.6, top=0.35, n=2)
        else:
            B.rect(a, bb, 0.5, 1.25, 0.12, 2.7, mat="wall", mullions=0)
    # sparse small windows on remaining faces (museum walls mostly blank in photos)
    for mx, i, a, bb in west[2:]:
        if i % 3 == 0:
            B.rect(a, bb, 0.5, 0.95, 1.7, 2.75, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Heritage Museum, The", GERS, B,
        [0.52, 0.36, 0.22, 1], [0.55, 0.32, 0.26, 1], [0.30, 0.20, 0.13, 1],
        EAVE, APEX + 0.3,
        "Manual bespoke. NPS PDFs not digitized (placeholder); Historic Montana sign text (12-sided, 130ft dia, 30ft cupola) + nomination/front photos viewed. Log walls on OSM 12-gon footprint, 12-facet low metal roof, log cupola drum + conical roof, west wooden double doors, sparse windows. Eave 4.0/cupola base 8.1/apex 12.9 by photo proportion (Overture ML 5.43 rejected, flagged). No generator, no photo textures.",
        texture="clapboard")
