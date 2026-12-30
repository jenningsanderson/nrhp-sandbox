#!/usr/bin/env python3
"""MANUAL bespoke: Methodist Church of Alberton (96001604), c.1912.
Read Section 7 + Photos pp.1,3 (captions 2,4 name only).
Evidence: one-story gable-fronted, simple rectangular symmetrical plan,
central entrance in gable front, square tower above front northeast corner,
entrance sheltered by gable overdoor with posts and solid railing on concrete
stoop, side entry vestibule to west accessing basement, beveled clapboard,
regularly-spaced double-hung windows with orange translucent glass,
cinderblock foundation with 6-light casement windows, moderate gable roof
corrugated metal, projecting eaves with knee bracing to front and exposed
rafter ends, square belfry sided wood shingles with louvered vents capped
pyramidal roof, one-story shed with vertical wood walls at rear, awning over
basement steps on west facade.
Photos pp.1,3 (camera NE looking SW): white clapboard front gable with large
dark cross, knee braces under both front eave slopes, tall narrow window
each side of door, gabled overdoor porch, belfry behind front gable offset
to the NW side (dark shingled lower stage, white louvered upper, pyramidal
cap), NW side wall four tall windows over slatted lean-to strip at grade.
Local u: SE->NW along front (0..8.87), v: inward SW (0..14.15).
Heights: eave 4.3 (ML 4.16), ridge 7.4, belfry cap 10.4 by photo proportion
(manifest total 8.38 rejected for tower, flagged).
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
 {'gersId':'6046420e-d4bb-45be-8b9f-af18988deec9','version':2,
  'outline':[[-114.4745104,47.0024575],[-114.4746181,47.0024888],[-114.4746919,47.0023708],[-114.4745842,47.0023395],[-114.4745104,47.0024575]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "96001604", "6046420e-d4bb-45be-8b9f-af18988deec9"
ORIGIN = (6.89, 4.79); EU = (-0.9224, 0.3861); EV = (-0.3861, -0.9224)
W, D = 8.87, 14.15
EAVE, RIDGE, CAP = 4.3, 7.4, 10.4
YAW = math.atan2(-EU[1], EU[0])

def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0],
                     ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"front": S(0, 0, W, 0), "nw": S(W, 0, W, D),
             "rear": S(W, D, 0, D), "se": S(0, D, 0, 0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.75, "trim", 0.06)       # cinderblock foundation
    # roof: moderate gable, ridge along v, projecting eaves
    ru = W / 2
    B.roof_quad("roof", (T(W + 0.55, -0.6), EAVE - 0.1), (T(W + 0.55, D + 0.55), EAVE - 0.1),
                (T(ru, D + 0.55), RIDGE), (T(ru, -0.6), RIDGE))
    B.roof_quad("roof", (T(-0.55, D + 0.55), EAVE - 0.1), (T(-0.55, -0.6), EAVE - 0.1),
                (T(ru, -0.6), RIDGE), (T(ru, D + 0.55), RIDGE))
    for v in (0, D):
        g.triangle("wall", P(T(0, v), EAVE), P(T(W, v), EAVE), P(T(ru, v), RIDGE))
    # knee braces under front eave slopes + exposed rafter ends on sides
    for f in (0.12, 0.38, 0.62, 0.88):
        u = W * f; h = EAVE + (RIDGE - EAVE) * (1 - abs(f - 0.5) * 2) - 0.55
        p = T(u, -0.38); g.box("trim", [p[0], h, -p[1]], [0.13, 0.85, 0.13], yaw=YAW)
    for u in (-0.4, W + 0.4):
        for i in range(12):
            v = 0.8 + i * 1.15; p = T(u, v)
            g.box("trim", [p[0], EAVE - 0.28, -p[1]], [0.55, 0.13, 0.09], yaw=YAW)
    # large dark cross in front gable (photo landmark)
    seg = faces["front"]
    B.rect(seg[0], seg[1], 0.5, 0.26, 4.75, 7.05, mat="accent", trim=False, mullions=0)
    B.rect(seg[0], seg[1], 0.5, 1.55, 6.22, 6.48, mat="accent", trim=False, mullions=0)
    # front door, windows, gabled overdoor porch
    B.door(seg[0], seg[1], 0.5, w=1.15, h0=0.75, h1=2.95, transom=False)
    for u in (1.55, W - 1.55):
        B.rect(seg[0], seg[1], u / W, 0.85, 1.55, 3.35, mullions=0)   # orange glass
    # porch: stoop, posts, solid railing, gable roof
    a, bb, c, d = T(ru - 1.35, -1.55), T(ru + 1.35, -1.55), T(ru + 1.35, 0), T(ru - 1.35, 0)
    g.quad("trim", P(a, 0.72), P(bb, 0.72), P(c, 0.72), P(d, 0.72), u=2, v=1, normal=[0, 1, 0])
    for u in (ru - 1.2, ru + 1.2):
        p = T(u, -1.35); g.box("trim", [p[0], 1.95, -p[1]], [0.14, 2.45, 0.14], yaw=YAW)
        seg2 = S(u, -1.45, u, -0.05); B.wall(seg2[0], seg2[1], 1.65, "wall", 0.72, 0)
    g.triangle("wall", P(T(ru - 1.5, -1.55), 3.18), P(T(ru + 1.5, -1.55), 3.18),
               P(T(ru, -1.55), 3.95))
    B.roof_quad("roof", (T(ru - 1.65, -1.75), 3.18), (T(ru, -1.75), 4.0),
                (T(ru, 0.15), 4.0), (T(ru - 1.65, 0.15), 3.18))
    B.roof_quad("roof", (T(ru, -1.75), 4.0), (T(ru + 1.65, -1.75), 3.18),
                (T(ru + 1.65, 0.15), 3.18), (T(ru, 0.15), 4.0))
    B.steps(seg[0], seg[1], 0.5, w=1.9, top=0.72, n=4)
    # --- belfry offset NW behind front gable: shingle stage, louver stage, pyramid
    cu, cv, half = W - 1.85, 2.35, 1.05
    def tower_stage(h0, h1, mat, hh=half):
        for seg2 in [S(cu - hh, cv - hh, cu + hh, cv - hh), S(cu + hh, cv - hh, cu + hh, cv + hh),
                     S(cu + hh, cv + hh, cu - hh, cv + hh), S(cu - hh, cv + hh, cu - hh, cv - hh)]:
            B.wall(seg2[0], seg2[1], h1, mat, h0, 0)
    tower_stage(5.0, 7.85, "roof")                            # dark wood-shingle stage
    tower_stage(7.85, 9.25, "wall", half - 0.06)              # white louver stage
    seg = S(cu - half + 0.06, cv - half + 0.06, cu + half - 0.06, cv - half + 0.06)
    for i in range(5):                                        # louver slats front
        B.rect(seg[0], seg[1], 0.5, 0.95, 8.15 + i * 0.2, 8.27 + i * 0.2,
               mat="accent", trim=False, mullions=0)
    seg = S(cu + half - 0.06, cv - half + 0.06, cu + half - 0.06, cv + half - 0.06)
    for i in range(5):                                        # louver slats NW side
        B.rect(seg[0], seg[1], 0.5, 0.95, 8.15 + i * 0.2, 8.27 + i * 0.2,
               mat="accent", trim=False, mullions=0)
    # eaves slab + pyramidal cap
    p = T(cu, cv); g.box("trim", [p[0], 9.32, -p[1]], [2.55, 0.16, 2.55], yaw=YAW)
    corners = [T(cu - 1.22, cv - 1.22), T(cu + 1.22, cv - 1.22),
               T(cu + 1.22, cv + 1.22), T(cu - 1.22, cv + 1.22)]
    for i in range(4):
        g.triangle("roof", P(corners[i], 9.4), P(corners[(i + 1) % 4], 9.4), P(T(cu, cv), CAP))
    # --- side windows: 4 tall each long side, basement casements
    nw = faces["nw"]                                          # v 0..D
    for v in (3.4, 6.3, 9.2, 12.1):
        B.rect(nw[0], nw[1], v / D, 0.85, 1.55, 3.35, mullions=0)
        B.rect(nw[0], nw[1], v / D, 0.8, 0.18, 0.62, mullions=2)
    se = faces["se"]                                          # v D..0
    for v in (3.4, 6.3, 9.2, 12.1):
        B.rect(se[0], se[1], (D - v) / D, 0.85, 1.55, 3.35, mullions=0)
        B.rect(se[0], se[1], (D - v) / D, 0.8, 0.18, 0.62, mullions=2)
    # slatted lean-to strip along NW side at grade (photo) + side vestibule/awning
    seg = S(W + 0.85, 2.6, W + 0.85, 12.6); B.wall(seg[0], seg[1], 1.55, "wall", 0.1, 0)
    for i in range(18):
        v = 2.9 + i * 0.53; p = T(W + 0.92, v)
        g.box("trim", [p[0], 0.82, -p[1]], [0.09, 1.45, 0.09], yaw=YAW)
    B.roof_quad("roof", (T(W - 0.1, 2.4), 1.95), (T(W - 0.1, 12.8), 1.95),
                (T(W + 1.05, 12.8), 1.55), (T(W + 1.05, 2.4), 1.55))
    seg = S(W + 0.95, 0.7, W + 0.95, 2.5); B.wall(seg[0], seg[1], 2.5, "wall", 0, 0)
    B.door(seg[0], seg[1], 0.5, w=0.9, h0=0.1, h1=2.15, transom=False)
    B.roof_quad("roof", (T(W - 0.1, 0.5), 2.85), (T(W - 0.1, 2.7), 2.85),
                (T(W + 1.2, 2.7), 2.5), (T(W + 1.2, 0.5), 2.5))   # awning
    # rear shed: vertical-board, lower, shed roof + rear windows/door
    seg = S(W - 0.6, D + 1.15, 0.6, D + 1.15); B.wall(seg[0], seg[1], 2.7, "wall", 0, 0)
    for u in (0.6, W - 0.6):
        seg2 = S(u, D, u, D + 1.15); B.wall(seg2[0], seg2[1], 2.7, "wall", 0, 0)
    B.roof_quad("roof", (T(-0.0, D - 0.2), 3.25), (T(W, D - 0.2), 3.25),
                (T(W, D + 1.4), 2.7), (T(0, D + 1.4), 2.7))
    B.door(seg[0], seg[1], 0.5, w=0.95, h0=0.1, h1=2.2, transom=False)
    for t in (0.2, 0.8):
        B.rect(seg[0], seg[1], t, 0.8, 1.3, 2.4, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Methodist Church of Alberton", GERS, B,
                [0.93, 0.92, 0.88, 1], [0.52, 0.54, 0.55, 1], [0.45, 0.26, 0.10, 1],
                EAVE, CAP,
                "Manual bespoke from S7+Photos pp.1,3 viewed. White beveled-clapboard "
                "gable-front church, large dark cross in gable, knee-braced projecting eaves, "
                "gabled overdoor porch, orange-glass windows, offset square belfry (shingle "
                "stage, louvered upper, pyramidal cap), NW lean-to strip, rear shed. Eave 4.3 "
                "ridge 7.4 belfry cap 10.4 by photo (manifest total 8.38 rejected, flagged). "
                "No generator, no photo textures.",
                texture="clapboard")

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
        _repo / "models/montana/by-gers/6046420e-d4bb-45be-8b9f-af18988deec9/model.gltf",
        _here.parent / "models-by-gers/6046420e-d4bb-45be-8b9f-af18988deec9.gltf",
        _repo / "public/models/montana/96001604.gltf",
        _here / "model.gltf",
        _here / "96001604.gltf",
        _here / "6046420e-d4bb-45be-8b9f-af18988deec9.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 96001604 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 96001604 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
