#!/usr/bin/env python3
"""MANUAL bespoke: Marsh and Powell Funeral Home (90000655), 224 W Spruce, Missoula, 1930.
Read S7 + Photos p.1 (front, caption 'NNE'), p.3 (SE side/rear, caption 'NW').
Evidence: rectangular 2-story polychromatic brick Neoclassical, quoined corners,
sheet-metal crown cornice over six-tier polychrome belt course + single header
belt, front upstairs windows polychrome flat arches/keystones/header sills,
6/1 & 3/1 sash, first floor three 3-part 'cottage' windows, central entry w/
transom + glass-block sidelights, monumental wood 2-story pavilion: pedimented
gable, dentilated molded crown cornice + architrave dentils, lapped siding
tympanum, wrought-iron balcony rail, large Doric columns on square concrete
plinths, sign on 2nd floor of pavilion. Rear section polychrome brick flat
roof metal cornice, raised belt west, recessed quoin-framed entry w/ gable
hood, east side large porte-cochere on 3 square brick posts sheltering 2
entries, rear double garage doors separated by brick columns. Photo p.3: SE
side 2-story main + 1-story rear wing, flat porte-cochere canopy, tall chimney.
Footprint: diagonal (Missoula grid) polygon, front = SW short edge ~15m,
depth NE ~35m with SE notch at porte-cochere. Local u SE along front, v NE.
Height: Overture 4.97m rejected (2 stories + pediment); cornice 7.7m,
pediment 10.3m by photo proportion, flagged.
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
 {'gersId':'d7e1f345-4f5e-4be4-a1d0-80e57da1c56f','version':2,
  'outline':[[-113.9950975,46.8752477],[-113.995272,46.8752993],[-113.9954569,46.8750071],[-113.9952756,46.8749535],[-113.9951908,46.8750876],[-113.9951309,46.8750699],[-113.9950843,46.8751435],[-113.995151,46.8751632],[-113.9950975,46.8752477]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "90000655", "d7e1f345-4f5e-4be4-a1d0-80e57da1c56f"
EU = (0.92, -0.39); EV = (0.39, 0.92); ORIGIN = (-7.7, -15.95)  # front centre
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
YAW = math.atan2(-EU[1], EU[0])
EAVE = 7.7
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(0, 15))  # footprint-vertex centroid is skewed by SE notch; use building centre for outward normals
    def block(u0, u1, v0, v1, h, roof_h=None):
        faces = {"front": S(u0, v0, u1, v0), "se": S(u1, v0, u1, v1),
                 "rear": S(u1, v1, u0, v1), "nw": S(u0, v1, u0, v0)}
        for seg in faces.values():
            B.wall(seg[0], seg[1], h, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.05)  # vertical-header base approx
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        rh = roof_h if roof_h is not None else h - 0.25
        g.quad("roof", P(a, rh), P(bb, rh), P(c, rh), P(d, rh), u=4, v=6, normal=[0, 1, 0])
        return faces
    def obox(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [w, h1 - h0, d], yaw=YAW)
    main = block(-7.5, 7.5, 0, 15.5, EAVE)
    rear = block(-7.0, 3.2, 15.5, 31.0, 4.35)   # 1-story rear wing, SE notch = porte-cochere court
    f = main["front"]
    def at(u): return (u + 7.5) / 15.0
    # belt courses + crown cornice w/ dentils, all main faces
    for name, seg in main.items():
        B.strip(seg[0], seg[1], 3.55, 3.85, "trim", 0.1)
        B.strip(seg[0], seg[1], 6.95, 7.3, "trim", 0.12)   # six-tier belt approx
        B.strip(seg[0], seg[1], 7.3, EAVE, "trim", 0.24)   # sheet-metal crown
        n = max(8, int(15 / 0.45))
        for i in range(n):
            B.rect(seg[0], seg[1], (i + 0.5) / n, 0.18, 7.02, 7.26, mat="wall", trim=False, mullions=0)
    for name, seg in rear.items():
        B.strip(seg[0], seg[1], 3.9, 4.35, "trim", 0.16)
    # quoined corners front: alternating light blocks
    for u in (-7.35, 7.35):
        for i in range(9):
            B.rect(f[0], f[1], at(u), 0.62, 0.6 + i * 0.78, 1.05 + i * 0.78,
                   mat="trim", trim=False, mullions=0)
    # front windows: upper 5 (3 behind portico + wing each side), ground cottage
    for u in (-6.0, -2.9, 0.0, 2.9, 6.0):
        B.rect(f[0], f[1], at(u), 1.15, 4.55, 6.55, mullions=1)
        B.rect(f[0], f[1], at(u), 0.24, 6.55, 6.9, mat="trim", trim=False, mullions=0)  # keystone
    for u in (-6.0, -2.9, 2.9, 6.0):  # cottage windows: big pane + 3-light top
        B.rect(f[0], f[1], at(u), 1.7, 0.95, 2.55, mullions=1)
        B.rect(f[0], f[1], at(u), 1.7, 2.62, 3.2, mullions=2)
        B.rect(f[0], f[1], at(u), 0.24, 3.2, 3.5, mat="trim", trim=False, mullions=0)
    B.door(f[0], f[1], at(0), w=1.25, h0=0.15, h1=2.75, transom=True)
    for u in (-1.05, 1.05):  # glass-block sidelights
        B.rect(f[0], f[1], at(u), 0.45, 0.4, 2.75, mat="trim", trim=False, mullions=0)
    B.steps(f[0], f[1], at(0), w=2.6, top=0.3, n=2)
    # monumental 2-story Doric pavilion projecting SW
    for u in (-4.6, -1.55, 1.55, 4.6):
        c = T(u, -3.1)
        B.column(c[0], c[1], 0.45, 7.55, r=0.34, mat="trim")
        obox(u, -3.1, 0.95, 0.95, 0, 0.45, "trim")       # square concrete plinth
        obox(u, -3.1, 0.92, 0.92, 7.35, 7.62, "trim")    # Doric capital approx
    obox(0, -3.1, 10.6, 0.7, 7.62, 8.15, "trim")         # architrave
    for i in range(24):  # architrave dentils
        seg = S(-5.3, -3.48, 5.3, -3.48)
        B.rect(seg[0], seg[1], (i + 0.5) / 24, 0.18, 7.68, 7.92, mat="wall", trim=False, mullions=0)
    # pediment: triangle front (lapped siding = trim) + sloped roof quads
    a, bb, apex = T(-5.3, -3.45), T(5.3, -3.45), T(0, -3.45)
    g.triangle("trim", P(a, 8.15), P(bb, 8.15), P(apex, 10.3))
    a2, bb2, apex2 = T(-5.3, -0.15), T(5.3, -0.15), T(0, -0.15)
    g.triangle("trim", P(bb2, 8.15), P(a2, 8.15), P(apex2, 10.3))
    B.roof_quad("roof", (a, 8.15), (apex, 10.3), (apex2, 10.3), (a2, 8.15))
    B.roof_quad("roof", (apex, 10.3), (bb, 8.15), (bb2, 8.15), (apex2, 10.3))
    obox(0, -3.5, 10.9, 0.35, 8.05, 8.28, "trim")        # pediment cornice ledge
    # balcony rail + sign panel within pavilion (photo p.1)
    obox(0, -2.9, 9.6, 0.12, 4.35, 4.48, "accent")
    for i in range(25):
        obox(-4.6 + i * 0.383, -2.9, 0.05, 0.05, 3.7, 4.35, "accent")
    obox(0, -2.75, 2.9, 0.12, 4.95, 5.95, "trim")        # funeral-home sign panel
    obox(0, -1.7, 9.4, 2.6, 3.55, 3.7, "trim")         # balcony floor band
    # SE side main (photo p.3): windows both floors
    se = main["se"]
    for v in (3.5, 7.5, 11.5):
        B.rect(se[0], se[1], v / 15.5, 1.15, 4.6, 6.5, mullions=1)
        B.rect(se[0], se[1], v / 15.5, 1.15, 1.1, 2.9, mullions=1)
    B.door(se[0], se[1], 13.8 / 15.5, w=1.1, h0=0.45, h1=2.7, transom=False)
    B.steps(se[0], se[1], 13.8 / 15.5, w=1.8, top=0.45, n=3)
    # NW side main: 1/1 windows + side entry w/ steps/rail (S7)
    nw = main["nw"]
    for v in (3.5, 7.5, 11.5):
        B.rect(nw[0], nw[1], 1 - v / 15.5, 1.1, 4.6, 6.5, mullions=0)
        B.rect(nw[0], nw[1], 1 - v / 15.5, 1.1, 1.1, 2.9, mullions=0)
    B.door(nw[0], nw[1], 1 - 13.8 / 15.5, w=1.1, h0=0.45, h1=2.7, transom=False)
    B.steps(nw[0], nw[1], 1 - 13.8 / 15.5, w=1.8, top=0.45, n=3)
    # rear wing SE face: porte-cochere canopy on 3 square brick posts, 2 entries
    rse = rear["se"]  # u=3.2, v 15.5..31
    obox(5.1, 23.5, 3.9, 11.5, 3.55, 3.85, "roof")
    obox(5.1, 23.5, 4.1, 11.7, 3.85, 4.12, "trim")
    for v in (18.6, 23.5, 28.4):
        c = T(6.75, v); B.column(c[0], c[1], 0, 3.55, r=0.3, mat="wall", square=True)
    for v in (20.5, 26.5):
        B.door(rse[0], rse[1], (v - 15.5) / 15.5, w=1.25, h0=0.1, h1=2.7, transom=True)
    for v in (17.5, 23.5, 29.5):
        B.rect(rse[0], rse[1], (v - 15.5) / 15.5, 1.2, 1.15, 2.85, mullions=1)
    # rear wing NW: recessed quoin entry + gable hood, windows
    rnw = rear["nw"]
    B.door(rnw[0], rnw[1], 0.5, w=1.25, h0=0.1, h1=2.7, transom=True)
    for du in (-0.85, 0.85):
        seg = S(-7.0, 23.25 + du, -7.0, 23.25 + du + 0.01)
    obox(-7.45, 23.25, 0.9, 2.3, 3.05, 3.22, "roof")     # door hood
    for v in (18.5, 28.0):
        B.rect(rnw[0], rnw[1], 1 - (v - 15.5) / 15.5, 1.15, 1.15, 2.85, mullions=0)
    # rear (NE) garage doors separated by brick columns
    rr = rear["rear"]
    for u in (-4.6, -0.2):
        t = (3.2 - u) / 10.2
        B.rect(rr[0], rr[1], t, 3.1, 0.1, 3.15, mat="accent", mullions=2)
        B.rect(rr[0], rr[1], t, 3.1, 2.25, 3.15, mat="trim", trim=False, mullions=2)
    B.rect(rr[0], rr[1], (3.2 + 2.4) / 10.2, 0.7, 0, 3.5, mat="wall", trim=False, mullions=0)
    # tall chimney on rear wing (photo p.3)
    obox(1.8, 27.5, 0.95, 0.95, 4.1, 8.6, "wall")
    obox(1.8, 27.5, 1.15, 1.15, 8.6, 8.85, "trim")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Marsh and Powell Funeral Home", GERS, B,
        [0.48, 0.30, 0.24, 1], [0.32, 0.31, 0.30, 1], [0.15, 0.19, 0.23, 1],
        EAVE, 10.3,
        "Manual bespoke from S7+Photos pp.1,3 viewed. Polychromatic brick Neoclassical, "
        "monumental 2-story Doric pavilion (4 columns, pediment, dentils, balcony, sign), "
        "quoins, belt/crown cornices, cottage windows, 1-story rear wing, porte-cochere on "
        "3 square brick posts, rear garage doors, tall chimney. Cornice 7.7m/pediment 10.3m "
        "by photo proportion; Overture 4.97m rejected, flagged. Diagonal footprint used, "
        "main+rear-wing split at SE notch interpreted. No generator, no photo textures.",
        texture="brick")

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
        _repo / "models/montana/by-gers/d7e1f345-4f5e-4be4-a1d0-80e57da1c56f/model.gltf",
        _here.parent / "models-by-gers/d7e1f345-4f5e-4be4-a1d0-80e57da1c56f.gltf",
        _repo / "public/models/montana/90000655.gltf",
        _here / "model.gltf",
        _here / "90000655.gltf",
        _here / "d7e1f345-4f5e-4be4-a1d0-80e57da1c56f.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000655 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000655 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
