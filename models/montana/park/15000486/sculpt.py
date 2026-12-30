#!/usr/bin/env python3
"""MANUAL bespoke: Gardiner Jail (15000486), 1903, rusticated sandstone.
Read nomination Section 7 (Photos PDF is NPS not-digitized placeholder,
22151 bytes, identical hash to other placeholders -- sculpted from text only,
labeled). Evidence: one-story, 19 ft N-S x 27 ft E-W, locally quarried
rusticated rock-faced sandstone, second course above ground projects (water
table), stone course beneath roofline projects, full hip roof 16-in overhang
rolled roofing, windows sandstone sills/flat lintels no glazing steel bars
(flat horizontal, round vertical), N and S walls two windows each mirrored
(3x3 ft square high right-of-center, 2.5x5 ft tall left-of-center), west wall
solid, east wall door offset left of center + 2.5x5 ft window, heavy steel
door painted red, stone flat arch, semicircular barred opening at eye level.
Interior Pauly cell block not modeled (interior).
FOOTPRINT: Overture 8.9x6.1 m vs text 8.23x5.79 m -- close, slight ML
oversize; text dimensions sculpted centered in footprint frame. Long axis
WNW-ESE (-15 deg); east (front) wall is short ESE end per text, not longest
edge. Ceiling 10.5 ft => eave 3.35 m; hip top 4.75 m (Overture ML
2.68/4.01 too low for 10.5-ft ceiling, flagged).
Local: u toward east end (-15 deg), v toward north wall.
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
 {'gersId':'a1fdcee8-6bdb-43ac-a526-7d1b37209c32','version':2,
  'outline':[[-110.7058114,45.0318115],[-110.7059212,45.0318326],[-110.7059418,45.0317791],[-110.705832,45.031758],[-110.7058114,45.0318115]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "15000486", "a1fdcee8-6bdb-43ac-a526-7d1b37209c32"
A = math.radians(-15.0)
EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
HU, HV, EAVE, TOP = 4.11, 2.90, 3.35, 4.75   # 27ft x 19ft

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (0.0, 0.0)
    faces = {"north": S(-HU,HV,HU,HV), "east": S(HU,HV,HU,-HV),
             "south": S(HU,-HV,-HU,-HV), "west": S(-HU,-HV,-HU,HV)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0.42, 0.62, "wall", 0.14)    # projecting water-table course
        B.strip(seg[0], seg[1], 2.98, 3.20, "wall", 0.15)    # projecting course under roofline
        B.strip(seg[0], seg[1], 0, 0.20, "roof", 0.05)       # plinth shadow
    # full hip roof, 0.41 m overhang, ridge along u
    o = 0.41
    c = [T(-HU-o,-HV-o), T(HU+o,-HV-o), T(HU+o,HV+o), T(-HU-o,HV+o)]
    r0, r1 = T(-2.1, 0), T(2.1, 0)
    g.quad("roof", P(c[0],EAVE), P(c[1],EAVE), P(r1,TOP), P(r0,TOP), u=4, v=2)
    g.quad("roof", P(c[2],EAVE), P(c[3],EAVE), P(r0,TOP), P(r1,TOP), u=4, v=2)
    g.triangle("roof", P(c[1],EAVE), P(c[2],EAVE), P(r1,TOP))
    g.triangle("roof", P(c[3],EAVE), P(c[0],EAVE), P(r0,TOP))
    # rolled-roofing seams on north/south slopes
    for sgn in (-1, 1):
        for u in (-3.2,-1.6,0,1.6,3.2):
            a = T(u, sgn*(HV+o)); bb = T(u*0.55, 0)
            g.quad("wall", P(a,EAVE+0.01), P(T(u+0.05, sgn*(HV+o)),EAVE+0.01),
                   P(T(u*0.55+0.05,0),TOP-0.02), P(bb,TOP-0.02))
    def barred(seg, t, w, h0, h1):
        # dark unglazed opening, sandstone sill+flat lintel, steel bars
        B.rect(seg[0], seg[1], t, w, h0, h1, mat="roof", trim=False, mullions=0)
        B.rect(seg[0], seg[1], t, w+0.30, h1+0.02, h1+0.22, mat="trim", trim=False, mullions=0)
        B.rect(seg[0], seg[1], t, w+0.30, h0-0.16, h0-0.02, mat="trim", trim=False, mullions=0)
        n, L = B.outward(seg[0], seg[1])
        nb = max(2, int(w/0.22))
        for i in range(nb):                     # round vertical bars
            tt = t + ((i+0.5)/nb-0.5)*w/L
            B.rect(seg[0], seg[1], tt, 0.045, h0, h1, mat="trim", trim=False, mullions=0)
        for fh in (0.33, 0.66):                 # flat horizontal bars
            hh = h0 + (h1-h0)*fh
            B.rect(seg[0], seg[1], t, w, hh-0.035, hh+0.035, mat="trim", trim=False, mullions=0)
    # north & south mirrored: tall 2.5x5ft one side, square 3x3ft high other
    for name in ("north", "south"):
        seg = faces[name]
        # segment direction differs; use u positions via t on each segment
        if name == "north":   # seg u -HU -> +HU
            barred(seg, (1.9+HU)/(2*HU), 0.76, 1.05, 2.57)
            barred(seg, (-1.9+HU)/(2*HU), 0.91, 1.95, 2.86)
        else:                 # seg u +HU -> -HU, mirrored placement
            barred(seg, (HU-1.9)/(2*HU), 0.76, 1.05, 2.57)
            barred(seg, (HU+1.9)/(2*HU), 0.91, 1.95, 2.86)
    # east front: red steel door offset left (north) of center, flat arch,
    # semicircular barred eye opening, tall window south of door
    seg = faces["east"]       # v +HV -> -HV
    def tv(v): return (HV-v)/(2*HV)
    B.door(seg[0], seg[1], tv(0.95), w=0.95, h0=0.08, h1=2.25, transom=False)
    # repaint door leaf red (accent is dark red-brown) + flat stone arch head
    B.rect(seg[0], seg[1], tv(0.95), 0.95, 0.08, 2.25, mat="accent", trim=False, mullions=0)
    B.rect(seg[0], seg[1], tv(0.95), 1.35, 2.30, 2.58, mat="trim", trim=False, mullions=0)
    for dv in (-0.45,-0.15,0.15,0.45):          # arch voussoir joints
        B.rect(seg[0], seg[1], tv(0.95+dv), 0.05, 2.30, 2.58, mat="wall", trim=False, mullions=0)
    # solid steel leaf over door() glazed panel, then barred eye opening
    B.poly(seg[0], seg[1], tv(0.95), 0.95, [(-.5,0.08),(.5,0.08),(.5,2.25),(-.5,2.25)], "accent", 0.095)
    B.disc(seg[0], seg[1], tv(0.95), 0.42, 1.72, mat="roof", off=0.11, ring=True)  # barred eye opening
    for dv in (-0.12, 0, 0.12):
        B.rect(seg[0], seg[1], tv(0.95+dv), 0.04, 1.54, 1.90, mat="trim", trim=False, mullions=0)
    B.rect(seg[0], seg[1], tv(0.55), 0.10, 1.02, 1.14, mat="trim", trim=False, mullions=0)  # lock plate
    barred(seg, tv(-1.55), 0.76, 1.05, 2.57)
    B.steps(seg[0], seg[1], tv(0.95), w=1.4, top=0.16, n=1)
    # west wall solid: only stone coursing (texture) -- no openings, per text
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Gardiner Jail", GERS, B,
        [0.79,0.67,0.50,1], [0.30,0.28,0.26,1], [0.48,0.13,0.10,1], EAVE, TOP,
        "Manual bespoke from nomination Section 7 ONLY: Photos PDF is NPS not-digitized placeholder. 19x27ft rusticated sandstone, projecting water-table + roofline courses, full hip rolled roof 16in overhang, barred unglazed windows (N/S mirrored tall+square, E tall), solid west wall, red steel east door offset left with stone flat arch + semicircular barred eye opening. Footprint 8.9x6.1m close to text 8.23x5.79m; eave 3.35m from 10.5ft ceiling (Overture ML 2.68/4.01 rejected, flagged). No generator, no photo textures.",
        texture="stone")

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
        _repo / "models/montana/by-gers/a1fdcee8-6bdb-43ac-a526-7d1b37209c32/model.gltf",
        _here.parent / "models-by-gers/a1fdcee8-6bdb-43ac-a526-7d1b37209c32.gltf",
        _repo / "public/models/montana/15000486.gltf",
        _here / "model.gltf",
        _here / "15000486.gltf",
        _here / "a1fdcee8-6bdb-43ac-a526-7d1b37209c32.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 15000486 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 15000486 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
