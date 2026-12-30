#!/usr/bin/env python3
"""MANUAL bespoke model: Northeast Entrance Station (87001435),
Yellowstone NP, US 212 / Cooke City-Silver Gate entrance.

Sculpted from nomination DESCRIPTION + Item 7 continuation
(.cache-nrhp-text/87001435.txt) and Photos PDF pp.1 (east elevation),
3 (west), 5 (ranger residence), 7 (SE/log detail) viewed from cache,
captions pp.2,4,6,8. NOT the generic generator, no photo textures,
no NPS fetch.
Evidence: nomination is two log buildings of classic rustic design:
checking station spanning Montana Highway 212 (most visible) and
ranger station/residence a short distance north of road, screened,
dark brown. Checking station: three separate rooms, central office
flanked by small wings north and south connected by gable roof, two
road lanes pass through roof-covered spaces between central portion
and wings; concrete foundation with rubble masonry veneer (native
stone varied color/texture); lodgepole pine logs peeled, saddle-coped
corner joints, oakum rope chinking, alternating butts/tips, log ends
cut with bevel faces, gentle concave curve of log ends foundation to
eaves; log rafter ends projecting beyond eaves, axe-cut; intersecting
gable roofs wood shingles, double courses every fifth row, originally
forest-green creosote stain (1984 roof unstained); log walls creosote
stain, door/window trim forest green; gable ends vertical channeled
siding; NPS arrowhead added east gable; concrete bollards east/west;
brick chimney west wall, rubble masonry above roof; north/south walls
of central portion each dutch door (four lights above, diagonal board
below) with sliding paired six-light windows beside, for fee
collection; south wing fuel/search-rescue, north wing electrical.
Photos: central cross-gable east+west with arrowhead, long connecting
roof over drive-throughs to log wing rooms, small cross-gables at
wings, paired windows central faces, slit windows wings.
FOOTPRINT MISMATCH FLAGGED: Overture/OSM polygon (local theta=22deg,
road along local X, wings along local Y) covers checking station
only, as a solid stepped hexagon x-4.1..5.8,y-9.0..10.4 including
drive-through voids and with east projection only at south; ranger
residence (second nominated building, photo p.5) has no footprint
here and is NOT modeled (unrooted). Model carves drive-through voids
between central office and wing rooms inside the polygon, central
cross-gable proud east/west. Overture height 4.12m ~ eave; eave
3.6m, connecting ridge 5.3m, central ridge 5.9m by photo.
Log texture: clapboard course texture in dark brown (horizontal log
courses), corner log-end stacks suggest saddle-coped concave ends;
trim material is fixed cream in writer, so green trim is carried by
accent (dark green) doors/windows, cream used sparingly.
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'362e05b5-b5eb-4e28-998d-782ce305c792','version':2,
  'outline':[[-110.010416,45.004592],[-110.0105,45.004568],[-110.010408,45.004406],[-110.010292,45.004439],[-110.01032,45.004488],[-110.010353,45.004479],[-110.010416,45.004592]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "87001435", "362e05b5-b5eb-4e28-998d-782ce305c792"
THETA = math.radians(22)      # local +X = east (road), +Y = north wing
EAVE, RIDGE, CRIDGE = 3.6, 5.3, 5.9
# central office, wing rooms (drive-through voids between)
CX0, CX1, CY0, CY1 = -3.3, 3.5, -3.1, 3.1
NX0, NX1, NY0, NY1 = -3.5, 2.9, 6.3, 10.37     # north wing room
SX0, SX1, SY0, SY1 = -3.5, 3.4, -8.98, -6.3    # south wing room

def rotate(B):
    c, s = math.cos(THETA), math.sin(THETA)
    for bucket in B.g.materials.values():
        pos, nor = bucket["positions"], bucket["normals"]
        for i in range(0, len(pos), 3):
            px, py = pos[i], -pos[i + 2]
            pos[i], pos[i + 2] = px * c - py * s, -(px * s + py * c)
            px, py = nor[i], -nor[i + 2]
            nor[i], nor[i + 2] = px * c - py * s, -(px * s + py * c)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g

    def quad(mat, a, b, c, d):
        g.quad(mat, P(a[0], a[1]), P(b[0], b[1]), P(c[0], c[1]), P(d[0], d[1]), u=5, v=2)
    def log_block(x0, x1, y0, y1, h=EAVE):
        ctr = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y1], [x1, y1]), ([x1, y1], [x1, y0]),
                     ([x1, y0], [x0, y0]), ([x0, y0], [x0, y1])]:
            B.wall(a, b, h, "wall", 0.55, 0.0, ref=ctr)          # log walls
            B.strip(a, b, 0.0, 0.55, "roof", 0.10, ref=ctr)      # rubble foundation
        # corner log-end stacks: alternating protruding ends, concave
        # curve (ends pull in mid-height, flare at foundation/eave)
        for cx, cy in [(x0, y0), (x0, y1), (x1, y0), (x1, y1)]:
            for i in range(9):
                hh = 0.75 + i * 0.33
                inset = 0.16 * math.sin(math.pi * i / 8)   # concave profile
                sx = 1 if cx == x0 else -1
                sy = 1 if cy == y0 else -1
                if i % 2 == 0:   # log end pointing in x
                    B.box_at([cx - sx * (0.05 + inset * 0.4), cy],
                             [0.62, 0.27, 0.30], hh, "wall")
                else:            # log end pointing in y
                    B.box_at([cx, cy - sy * (0.05 + inset * 0.4)],
                             [0.30, 0.27, 0.62], hh, "wall")
        return ctr
    def green_win(a, b, t, w, h0, h1, ref, lights=6):
        B.rect(a, b, t, w + 0.16, h0 - 0.05, h1 + 0.05, "accent", 0.055, ref=ref)
        B.rect(a, b, t, w, h0, h1, "roof", 0.075, ref=ref)
        n, L = B.outward(a, b, ref)
        for k in (-1, 0, 1):
            B.rect(a, b, t + k * w / 3 / L, 0.06, h0, h1, "accent", 0.09, ref=ref)
        B.rect(a, b, t, w, (h0 + h1) / 2 - 0.03, (h0 + h1) / 2 + 0.03,
               "accent", 0.09, ref=ref)

    cctr = log_block(CX0, CX1, CY0, CY1)
    nctr = log_block(NX0, NX1, NY0, NY1)
    sctr = log_block(SX0, SX1, SY0, SY1)

    # connecting gable roof, ridge along Y over wings + drive-throughs
    rx = -0.2
    quad("roof", ([3.9, -9.5], EAVE), ([3.9, 10.9], EAVE),
         ([rx, 10.9], RIDGE), ([rx, -9.5], RIDGE))
    quad("roof", ([-4.3, 10.9], EAVE), ([-4.3, -9.5], EAVE),
         ([rx, -9.5], RIDGE), ([rx, 10.9], RIDGE))
    B.box_at([rx, 0.7], [0.42, 0.16, 20.6], RIDGE + 0.05, "roof")
    # shingle double-course bands on east slope (every fifth row cue)
    for k in range(4):
        t = 0.18 + k * 0.22
        x = 3.9 + (rx - 3.9) * t; h = EAVE + (RIDGE - EAVE) * t
        B.box_at([x, 0.7], [0.14, 0.09, 20.4], h + 0.05, "wall")
    # projecting axe-cut rafter ends along eaves
    for y in [i * 1.15 - 9.2 for i in range(18)]:
        B.box_at([4.05, y], [0.55, 0.16, 0.16], EAVE - 0.12, "wall")
        B.box_at([-4.45, y], [0.55, 0.16, 0.16], EAVE - 0.12, "wall")
    # log posts at drive-through corners
    for x, y in [(3.3, 3.4), (3.3, 6.0), (3.3, -3.4), (3.3, -6.0),
                 (-3.7, 3.4), (-3.7, 6.0), (-3.7, -3.4), (-3.7, -6.0)]:
        B.column([x, y], 0.17, 0.0, EAVE, "wall")
    # wing end gables (vertical channeled siding = accent) + small
    # cross-gable roofs at wing rooms facing east/west (photos)
    for y, sgn in [(NY1, 1), (SY0, -1)]:
        g.triangle("wall", P([-3.5, y], EAVE), P([3.2, y], EAVE), P([rx, y], RIDGE))
    for (x0, x1, y0, y1) in [(NX0, NX1, NY0, NY1), (SX0, SX1, SY0, SY1)]:
        cy = (y0 + y1) / 2
        quad("roof", ([x1 + 0.55, y0 + 0.4], EAVE + 0.25),
             ([x1 + 0.55, y1 - 0.4], EAVE + 0.25),
             ([x1 - 1.6, cy], EAVE + 1.25), ([x1 - 1.6, cy], EAVE + 1.25))
        g.triangle("wall", P([x1, y0 + 0.55], EAVE + 0.2),
                   P([x1, y1 - 0.55], EAVE + 0.2), P([x1, cy], EAVE + 1.2))

    # central cross-gable, ridge along X, proud east/west
    quad("roof", ([CX0 - 0.7, CY0 - 0.55], EAVE + 0.15),
         ([CX1 + 0.7, CY0 - 0.55], EAVE + 0.15),
         ([CX1 + 0.7, 0], CRIDGE), ([CX0 - 0.7, 0], CRIDGE))
    quad("roof", ([CX1 + 0.7, CY1 + 0.55], EAVE + 0.15),
         ([CX0 - 0.7, CY1 + 0.55], EAVE + 0.15),
         ([CX0 - 0.7, 0], CRIDGE), ([CX1 + 0.7, 0], CRIDGE))
    B.box_at([(CX0 + CX1) / 2, 0], [CX1 - CX0 + 1.5, 0.16, 0.42], CRIDGE + 0.05, "roof")
    for x in (CX0, CX1):     # gable ends, vertical siding
        g.triangle("wall", P([x, CY0], EAVE), P([x, CY1], EAVE), P([x, 0], CRIDGE - 0.15))
    # NPS arrowhead, east gable (shield disc + point)
    east = ([CX1, CY1], [CX1, CY0]); west = ([CX0, CY0], [CX0, CY1])
    B.disc(east[0], east[1], 0.5, 0.85, 4.75, "trim", 0.09, ref=cctr)
    B.poly_on_face(east[0], east[1], 0.5, 0.7,
                   [(-0.5, 4.75), (0.5, 4.75), (0, 4.05)], "trim", 0.09, ref=cctr)
    # central east/west faces: paired windows + door (photos)
    for a, b in (east, west):
        green_win(a, b, 0.28, 1.15, 1.35, 2.75, cctr)
        green_win(a, b, 0.72, 1.15, 1.35, 2.75, cctr)
        B.rect(a, b, 0.5, 1.0, 0.55, 2.75, "accent", 0.07, ref=cctr)
        B.rect(a, b, 0.5, 0.8, 1.95, 2.6, "roof", 0.09, ref=cctr)  # door lights
    # north/south central walls: dutch door + sliding paired 6-light
    for a, b in [([CX0, CY1], [CX1, CY1]), ([CX1, CY0], [CX0, CY0])]:
        B.rect(a, b, 0.38, 1.0, 0.55, 2.7, "accent", 0.07, ref=cctr)   # dutch door
        B.rect(a, b, 0.38, 0.8, 1.85, 2.55, "roof", 0.09, ref=cctr)    # 4 lights
        B.rect(a, b, 0.38, 1.0, 1.62, 1.72, "wall", 0.10, ref=cctr)    # dutch split
        green_win(a, b, 0.68, 1.5, 1.35, 2.7, cctr)
    # wing slit windows east/west + end windows
    for (x0, x1, y0, y1, ctr) in [(NX0, NX1, NY0, NY1, nctr),
                                  (SX0, SX1, SY0, SY1, sctr)]:
        green_win([x1, y1], [x1, y0], 0.5, 0.55, 1.6, 2.6, ctr)
        green_win([x0, y0], [x0, y1], 0.5, 0.55, 1.6, 2.6, ctr)
    green_win([NX0, NY1], [NX1, NY1], 0.5, 0.8, 1.5, 2.6, nctr)
    green_win([SX1, SY0], [SX0, SY0], 0.5, 0.8, 1.5, 2.6, sctr)
    # brick/rubble chimney on west wall of central portion
    B.box_at([CX0 - 0.35, 2.2], [0.8, 6.0, 0.9], 3.0, "roof")
    B.box_at([CX0 - 0.35, 2.2], [0.96, 0.22, 1.06], 6.05, "trim")
    # concrete bollards east/west of central + drive-throughs
    for x in (4.6, -4.9):
        for y in (-5.2, -1.8, 1.8, 5.2):
            B.column([x, y], 0.22, 0.0, 0.85, "roof")
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Northeast Entrance Station", GERS, B,
                [0.34, 0.23, 0.15, 1],    # creosote-stained logs, dark brown
                [0.48, 0.42, 0.36, 1],    # unstained wood shingles / rubble
                [0.13, 0.28, 0.20, 1],    # forest green trim / siding
                EAVE, 6.16,
                "Manual model from nomination DESCRIPTION/Item 7 + Photos "
                "PDF pp.1,3,5,7; eave 3.6m, central ridge 5.9m by photo "
                "(Overture 4.12m). FOOTPRINT MISMATCH: polygon covers "
                "checking station only (drive-through voids carved); "
                "ranger residence not in footprint, not modeled. No "
                "generic generator, no photo textures.",
                texture="clapboard")

if __name__ == "__main__":
    main()

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/362e05b5-b5eb-4e28-998d-782ce305c792/model.gltf",
        _here.parent / "models-by-gers/362e05b5-b5eb-4e28-998d-782ce305c792.gltf",
        _repo / "public/models/montana/87001435.gltf",
        _here / "model.gltf",
        _here / "87001435.gltf",
        _here / "362e05b5-b5eb-4e28-998d-782ce305c792.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 87001435 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 87001435 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
