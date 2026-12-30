#!/usr/bin/env python3
"""MANUAL bespoke: Bonnell Gothic Arch Roofed Barn (04000978), 1922.
Read S7 (incl. continuation pp.1-2) + Photos pp.1,3,5.
Evidence (NRHP dimensions override Overture): 36ft N/S x 80ft E/W
(10.97 x 24.38m), white tongue-and-groove drop siding, concrete
foundation, 19 four-pane awning windows each side wall, each end wall
centered 8x10ft sliding door, two narrow vertical loft windows high on
both end walls, lower hay door above entrance, east end large
bottom-hinged door under extended ridge peak (hay hood), side walls
13.5ft (4.11m), ridge ~45ft from ground (13.72m), laminated arch radius
~36ft, roof architectural asphalt shingle, two large louvered cupolas
w/ gabled roofs on ridge, flared lower roof edge.
Photos: p.1 SE (east end + south row of windows), p.3 NW (west end +
north side), p.5 east end w/ X-braced gable top, hay door, sliding doors.
FOOTPRINT FLAG (MAJOR): Overture/Esri polygon is 12.1x8.0m - about half
the NRHP length. Model is the evidence form (24.38x10.97m) centered on
and oriented along the footprint long axis. Overture ML height
3.22m / manifest total 5.88m rejected vs NRHP 45ft ridge.
Local: u east along ridge, v north; profile sampled bespoke below.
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
 {'gersId':'81815a6e-ee0c-4cb1-8092-e2506ddacd9a','version':5,
  'outline':[[-110.498983,45.791843],[-110.498828,45.791853],[-110.498837,45.791924],[-110.498992,45.791914],[-110.498983,45.791843]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "04000978", "81815a6e-ee0c-4cb1-8092-e2506ddacd9a"
# footprint long axis unit (east) + north unit
UU = (0.996, 0.092); UV = (-0.092, 0.996)
def T(u, v): return [u * UU[0] + v * UV[0], u * UU[1] + v * UV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
L, HW, EAVE, RIDGE = 12.19, 5.49, 4.11, 13.72
# Gothic arch half-profile (halfwidth, height), eave flare -> pointed ridge
PROFILE = [(5.72, 3.82), (5.52, 4.35), (5.34, 5.55), (5.02, 6.95), (4.48, 8.45),
           (3.72, 9.95), (2.78, 11.30), (1.55, 12.55), (0.45, 13.38), (0.0, RIDGE)]
def build():
    pts, b = footprint(GERS)
    B = Builder([T(-L, -HW), T(L, -HW), T(L, HW), T(-L, HW)]); g = B.g
    sides = {"south": S(-L, -HW, L, -HW), "north": S(L, HW, -L, HW)}
    for seg in sides.values():
        B.wall(seg[0], seg[1], 0.45, "trim", 0, 0.05)       # concrete foundation
        B.wall(seg[0], seg[1], EAVE, "wall", 0.45, 0)       # white drop siding
    # arched roof surface, both slopes, slight overhang at ends
    full = [(-w, h) for w, h in reversed(PROFILE)] + [(w, h) for w, h in PROFILE[1:]]
    # full ordered north(-v?) -> use v=halfwidth sign: PROFILE w = |v|
    prof = [(-w, h) for w, h in PROFILE[::-1]] + [(w, h) for w, h in PROFILE[1:]]
    for (v0, h0), (v1, h1) in zip(prof, prof[1:]):
        g.quad("roof", P(T(-L - 0.18, v0), h0), P(T(L + 0.18, v0), h0),
               P(T(L + 0.18, v1), h1), P(T(-L - 0.18, v1), h1), u=8, v=1)
    # end walls: siding up to arch profile (fan), both ends
    for u_end in (L, -L):
        outline = [(-HW, 0), (HW, 0)] + [(w, h) for w, h in PROFILE] + \
                  [(-w, h) for w, h in reversed(PROFILE[1:])]
        # fan from centroid-ish point
        cen = T(u_end, 0)
        for (v0, h0), (v1, h1) in zip(outline, outline[1:] + outline[:1]):
            g.triangle("wall", P(cen, 5.2), P(T(u_end, v0), h0), P(T(u_end, v1), h1))
    ends = {"east": S(L, -HW, L, HW), "west": S(-L, HW, -L, -HW)}
    for name, seg in ends.items():
        # centered 8x10ft sliding door: two panels, X braces, track
        B.poly(seg[0], seg[1], 0.5, 2.62, [(-.5, 0), (.5, 0), (.5, 3.18), (-.5, 3.18)], "accent", 0.05)
        for tc in (0.5 - 1.22 / (2 * HW), 0.5 + 1.22 / (2 * HW)):
            B.poly(seg[0], seg[1], tc, 1.18, [(-.5, 0.06), (.5, 0.06), (.5, 3.05), (-.5, 3.05)], "wall", 0.075)
            # X brace diagonals (face-local outline, u in half-widths)
            for sgn in (1, -1):
                B.poly(seg[0], seg[1], tc, 1.18,
                       [(-.5, 0.25 if sgn > 0 else 2.85), (-.38, 0.25 if sgn > 0 else 2.85),
                        (.5, 2.85 if sgn > 0 else 0.25), (.38, 2.85 if sgn > 0 else 0.25)], "trim", 0.095)
        B.poly(seg[0], seg[1], 0.5, 3.6, [(-.5, 3.22), (.5, 3.22), (.5, 3.38), (-.5, 3.38)], "accent", 0.09)
        # hay door above entrance + two narrow loft windows
        B.rect(seg[0], seg[1], 0.5, 1.05, 5.15, 6.25, mat="accent", mullions=0)
        for dv in (-2.65, 2.65):
            t = 0.5 + dv / (2 * HW) if name == "east" else 0.5 - dv / (2 * HW)
            B.rect(seg[0], seg[1], t, 0.52, 8.55, 10.05, mullions=0)
        # X brace in gable top (photo p.5)
        for sgn in (1, -1):
            B.poly(seg[0], seg[1], 0.5, 2.5,
                   [(-.5, 10.6 if sgn > 0 else 13.0), (-.42, 10.6 if sgn > 0 else 13.0),
                    (.5, 13.0 if sgn > 0 else 10.6), (.42, 13.0 if sgn > 0 else 10.6)], "trim", 0.06)
    # east hay hood: extended peak projecting east at ridge
    hood = [T(L, -0.85), T(L + 1.15, 0), T(L, 0.85)]
    g.triangle("roof", P(hood[0], 12.55), P(hood[1], 13.55), P(T(L, 0), RIDGE + 0.05))
    g.triangle("roof", P(hood[1], 13.55), P(hood[2], 12.55), P(T(L, 0), RIDGE + 0.05))
    g.triangle("trim", P(hood[0], 12.55), P(hood[2], 12.55), P(hood[1], 13.55))
    # 19 four-pane awning windows each side
    for seg in sides.values():
        for i in range(19):
            t = (i + 0.5) / 19
            B.rect(seg[0], seg[1], t, 0.58, 2.18, 2.98, mullions=1)
    # two louvered cupolas w/ gabled roofs on ridge
    for u in (-6.1, 6.1):
        c = T(u, 0); yaw = math.atan2(-UU[1], UU[0])
        g.box("trim", [c[0], RIDGE + 0.28, -c[1]], [1.5, 0.55, 1.5], yaw=yaw)          # curb
        g.box("wall", [c[0], RIDGE + 0.95, -c[1]], [1.25, 0.85, 1.25], yaw=yaw)        # louver body
        for dv, du in ((0.66, 0), (-0.66, 0), (0, 0.66), (0, -0.66)):
            p = T(u + du, dv)
            g.box("accent", [p[0], RIDGE + 0.95, -p[1]], [0.95, 0.62, 0.08] if du == 0 else [0.08, 0.62, 0.95], yaw=yaw)
        # gable cap: two slopes along u
        for sgn in (1, -1):
            g.quad("roof", P(T(u - 0.85, sgn * 0.85), RIDGE + 1.38), P(T(u + 0.85, sgn * 0.85), RIDGE + 1.38),
                   P(T(u + 0.85, 0), RIDGE + 1.95), P(T(u - 0.85, 0), RIDGE + 1.95), u=1, v=1)
        for du in (-0.85, 0.85):
            g.triangle("trim", P(T(u + du, -0.85), RIDGE + 1.38), P(T(u + du, 0.85), RIDGE + 1.38),
                       P(T(u + du, 0), RIDGE + 1.95))
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Bonnell, Oliver and Lucy, Gothic Arch Roofed Barn", GERS, B,
      [0.92, 0.90, 0.85, 1], [0.24, 0.23, 0.22, 1], [0.20, 0.23, 0.26, 1], EAVE, RIDGE + 1.95,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. NRHP dims 24.38x10.97m, wall eave 4.11m (13.5ft), Gothic arch ridge 13.72m (45ft), flared eave, white drop siding, 19 awning windows/side, 8x10ft sliding end doors w/ X braces, hay doors, narrow loft windows, east hay hood, 2 louvered gabled cupolas (top 15.67m). Footprint 12.1x8.0m is ~half length (major mismatch flagged); ML height rejected. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/81815a6e-ee0c-4cb1-8092-e2506ddacd9a/model.gltf",
        _here.parent / "models-by-gers/81815a6e-ee0c-4cb1-8092-e2506ddacd9a.gltf",
        _repo / "public/models/montana/04000978.gltf",
        _here / "model.gltf",
        _here / "04000978.gltf",
        _here / "81815a6e-ee0c-4cb1-8092-e2506ddacd9a.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 04000978 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 04000978 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
