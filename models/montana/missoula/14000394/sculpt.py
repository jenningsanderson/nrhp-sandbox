#!/usr/bin/env python3
"""MANUAL bespoke: Milwaukee Road Railroad Substation No.10 (14000394), Primrose, 1915.
Read S7 + Text-PDF Photos pp.57-72 (Photos PDF not-digitized placeholder).
Evidence: T-shaped Industrial red-brick (running bond, header every 6th course),
2.5-story north section attached to 2-story south section facing abandoned grade,
corbelled brick string course, 20in brick water table, brick pilasters dividing
bays all sides, header-brick continuous sill, warehouse multi-lite steel windows,
concrete foundation, flat asphalt roof behind parapets, terracotta tile parapet
cap, lightning arresters/dissipaters (horn gaps) on 2.5-story roof.
South section 53x17ft: upper 3 horizontal 30-lite windows, lower central+west
20-lite windows, 17x5ft pedimented gable-roofed brick vestibule projecting from
east bay (office/ticket/waiting), sandstone 'SUBSTATION No 10' panel in gable,
50-lite window below gable, door on vestibule east side w/ transom, 9-lite window
vestibule west, catenary conduit + I-beam bracket above vestibule window.
South-section E upper 2x30-lite, lower none, 14x8ft concrete foundation at ell
(grate); W upper mimics E, lower S window + N double-leaf wood door w/ 3-lite
transoms + man-door, metal roof ladder. North section: S upper 7x12-lite above
south roof; E/W central bay paired 12-lite upper + 72-lite ground (plywood);
N 5 bays, 3 paired 12-lite upper, 3 large ground openings part plywood-infilled.
FOOTPRINT FLAG: ML polygon 30.4x30.4m rotated blob vs T building ~16.2m wide x
~19m deep; oversized/merged. Model evidence T rotated -32deg (facade SSW to
grade, per polygon long edges + photo captions view NNW to facade), centred in
polygon. Heights: south parapet 8.6m, north parapet 11.4m (Overture ML height
11.42m matches taller section). Local u along facade ESE, v inward NNE.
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
 {'gersId':'36879ef6-397c-4001-85eb-f117c48b01a2','version':4,
  'outline':[[-114.1675839,46.9279986],[-114.1675471,46.9279831],[-114.1674774,46.9280598],[-114.1677699,46.9281837],[-114.167836,46.9281109],[-114.1677915,46.928092],[-114.1678768,46.9279981],[-114.1676656,46.9279087],[-114.1675839,46.9279986]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "14000394", "36879ef6-397c-4001-85eb-f117c48b01a2"
EU = (0.848, -0.530); EV = (0.530, 0.848)     # facade ESE, inward NNE
ORIGIN = (-EV[0]*7.5, -EV[1]*7.5)             # facade centre; building centre near polygon centroid
def T(u, v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
HS, HN = 8.6, 11.4

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # blocks: south bar u -8.1..8.1 v 0..5.2 h HS ; north block u -5.6..5.6 v 5.2..18.5 h HN
    blocks = [(-8.1, 8.1, 0, 5.2, HS), (-5.6, 5.6, 5.2, 18.5, HN)]
    for (u0, u1, v0, v1, h) in blocks:
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.08)          # concrete foundation
            B.strip(seg[0], seg[1], 0.55, 1.06, "wall", 0.14)       # 20in water table
            B.strip(seg[0], seg[1], h-1.15, h-0.85, "wall", 0.13)   # corbelled string course
            B.strip(seg[0], seg[1], h-0.22, h+0.02, "trim", 0.10)   # terracotta parapet cap
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad("accent", P(a, h-0.35), P(bb, h-0.35), P(c, h-0.35), P(d, h-0.35), u=4, v=3, normal=[0, 1, 0])
    def pilasters(seg, ts, h):
        for t in ts:
            B.rect(seg[0], seg[1], t, 0.75, 1.06, h-0.85, mat="wall", trim=False, mullions=0)
    def win(seg, t, w, h0, h1, mull=3):
        B.rect(seg[0], seg[1], t, w, h0, h1, mat="accent", trim=False, mullions=mull)
        B.poly(seg[0], seg[1], t, w+0.2, [(-.5, h0-0.16), (.5, h0-0.16), (.5, h0-0.02), (-.5, h0-0.02)], "wall", 0.09)
    # --- south facade
    f = S(-8.1, 0, 8.1, 0)
    pilasters(f, [0.02, 0.35, 0.68, 0.98], HS)
    for t in (0.185, 0.515, 0.845):                    # upper 3x 30-lite horizontal
        win(f, t, 3.4, 6.3, 7.45, mull=5)
    for t in (0.185, 0.515):                           # lower 20-lite W+central
        win(f, t, 3.2, 1.7, 4.9, mull=3)
    # north section south face above south roof: 7x 12-lite
    nf = S(-5.6, 5.2, 5.6, 5.2)
    for i in range(7):
        win(nf, (i+0.5)/7, 0.95, 9.3, 10.5, mull=1)
    # --- vestibule projecting from east bay: u 2.9..8.1 (17ft), v -1.6..0
    vu0, vu1, vv0 = 2.9, 8.1, -1.6
    for seg in [S(vu0, vv0, vu1, vv0), S(vu1, vv0, vu1, 0), S(vu0, 0, vu0, vv0)]:
        B.wall(seg[0], seg[1], 5.6, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.08)
        B.strip(seg[0], seg[1], 4.55, 4.85, "wall", 0.13)   # corbelled string course
    vf = S(vu0, vv0, vu1, vv0)
    win(vf, 0.5, 3.6, 1.5, 4.3, mull=4)                     # 50-lite window
    # pedimented gable roof over vestibule, ridge along v, tile parapet edges
    a, bb = T(vu0-0.25, vv0-0.25), T(vu1+0.25, vv0-0.25)
    ridge_f, ridge_b = T((vu0+vu1)/2, vv0-0.25), T((vu0+vu1)/2, 0.3)
    g.triangle("wall", P(a, 5.6), P(bb, 5.6), P(ridge_f, 6.75))   # gable end
    g.quad("accent", P(a, 5.6), P(ridge_f, 6.75), P(ridge_b, 6.75), P(T(vu0-0.25, 0.3), 5.6), u=2, v=2)
    g.quad("accent", P(ridge_f, 6.75), P(bb, 5.6), P(T(vu1+0.25, 0.3), 5.6), P(ridge_b, 6.75), u=2, v=2)
    B.poly(vf[0], vf[1], 0.5, 1.9, [(-.5, 5.75), (.5, 5.75), (.5, 6.2), (-.5, 6.2)], "trim", 0.10)  # SUBSTATION No 10 panel
    # vestibule east door + transom; west 9-lite window
    ve = S(vu1, vv0, vu1, 0)
    B.door(ve[0], ve[1], 0.5, w=1.0, h0=0.55, h1=3.1, transom=True)
    B.steps(ve[0], ve[1], 0.5, w=1.5, top=0.55, n=2)
    vw = S(vu0, 0, vu0, vv0)
    win(vw, 0.5, 0.95, 2.0, 3.6, mull=2)
    # catenary I-beam bracket above vestibule window (photo pp.63-65)
    yaw = math.atan2(-EU[1], EU[0])
    for du in (-1.7, 1.7):
        c = T(5.5+du, vv0-0.55)
        g.box("accent", [c[0], 5.15, -c[1]], [0.12, 0.12, 1.15], yaw=yaw)
        c2 = T(5.5+du, vv0-0.15)
        g.box("accent", [c2[0], 5.6, -c2[1]], [0.10, 1.0, 0.10], yaw=yaw)
    c = T(5.5, vv0-1.05); g.box("accent", [c[0], 5.15, -c[1]], [3.7, 0.14, 0.14], yaw=yaw)
    # --- south section east/west sides
    se = S(8.1, 0, 8.1, 5.2); sw = S(-8.1, 5.2, -8.1, 0)
    pilasters(se, [0.05, 0.5, 0.95], HS); pilasters(sw, [0.05, 0.5, 0.95], HS)
    for t in (0.27, 0.73):
        win(se, t, 1.7, 6.3, 7.45, mull=3)             # E upper 2x30-lite
        win(sw, t, 1.7, 6.3, 7.45, mull=3)             # W upper mimics E
    win(sw, 0.27, 1.9, 1.7, 4.9, mull=3)               # W lower S window (t from N end: 0.73 is S)
    # W double-leaf wood door N bay + man-door (photo p.70)
    B.door(sw[0], sw[1], 0.78, w=2.3, h0=0.15, h1=3.9, double=True, transom=True)
    # metal roof ladder beside W door pilaster
    for i in range(14):
        seg = S(-8.35, 1.15, -8.35, 1.75)
        B.poly(seg[0], seg[1], 0.5, 0.6, [(-.5, 0.6+i*0.55), (.5, 0.6+i*0.55), (.5, 0.68+i*0.55), (-.5, 0.68+i*0.55)], "accent", 0.05)
    # ell foundation + grate east side
    a, bb, c, d = T(5.7, 5.3), T(10.0, 5.3), T(10.0, 7.7), T(5.7, 7.7)
    g.quad("trim", P(a, 0.55), P(bb, 0.55), P(c, 0.55), P(d, 0.55), u=2, v=1, normal=[0, 1, 0])
    for seg in [S(5.7, 5.3, 10.0, 5.3), S(10.0, 5.3, 10.0, 7.7), S(10.0, 7.7, 5.7, 7.7)]:
        B.wall(seg[0], seg[1], 0.55, "trim", 0, 0)
    # --- north section east/west: paired upper + large ground (plywood)
    for seg in [S(5.6, 5.2, 5.6, 18.5), S(-5.6, 18.5, -5.6, 5.2)]:
        pilasters(seg, [0.04, 0.36, 0.64, 0.96], HN)
        for t in (0.44, 0.56):
            win(seg, t, 1.15, 8.6, 10.3, mull=1)       # paired 12-lite
        win(seg, 0.5, 3.1, 1.6, 5.6, mull=4)           # 72-lite ground
        for t in (0.2, 0.8):                           # small upper side lights (photo)
            win(seg, t, 0.8, 9.0, 10.2, mull=0)
    # --- north rear: 5 bays, 3 paired upper, 3 large ground
    nr = S(5.6, 18.5, -5.6, 18.5)
    pilasters(nr, [0.03, 0.23, 0.5, 0.77, 0.97], HN)
    for tc in (0.36, 0.5, 0.64):
        pass
    for t in (0.30, 0.42, 0.50, 0.58, 0.70):
        win(nr, t, 0.95, 8.6, 10.3, mull=1)
    for t in (0.36, 0.5, 0.64):
        win(nr, t, 1.9, 1.6, 5.4, mull=2)
        B.poly(nr[0], nr[1], t, 1.9, [(-.5, 1.6), (.5, 1.6), (.5, 2.9), (-.5, 2.9)], "trim", 0.10)  # plywood infill lower third
    # --- lightning arresters / horn gaps on north roof (photo pp.68-69)
    for (u, v) in [(-3.4, 16.8), (0, 17.4), (3.4, 16.8)]:
        c = T(u, v)
        B.column(c[0], c[1], HN-0.35, HN+1.7, r=0.055, mat="accent")
        g.cylinder("accent", [c[0], HN+1.7, -c[1]], 0.16, 0.5, segments=8)  # dissipater can
        for sgn in (-1, 1):                            # angled brace
            c2 = T(u+sgn*0.9, v-0.9)
            g.box("accent", [(c[0]+c2[0])/2, HN+0.65, -(c[1]+c2[1])/2], [1.45, 0.07, 0.07],
                  yaw=math.atan2(c2[1]-c[1], c2[0]-c[0]))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Milwaukee Road Railroad Substation No. 10", GERS, B,
        [0.72, 0.40, 0.26, 1], [0.30, 0.27, 0.25, 1], [0.17, 0.19, 0.21, 1], HS, HN+2.2,
        "Manual bespoke from S7 + Text-PDF Photos pp.57-72 viewed (Photos PDF not digitized). "
        "T-shaped red-brick substation: 2-story south bar 53x17ft w/ pedimented vestibule, SUBSTATION No 10 panel, "
        "catenary bracket; 2.5-story north block 11.4m parapet w/ lightning arresters; pilaster bays, multi-lite steel "
        "windows, terracotta parapet cap. ML footprint 30x30m blob oversized vs ~16x19m T; evidence form rotated -32deg "
        "centred in polygon. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/36879ef6-397c-4001-85eb-f117c48b01a2/model.gltf",
        _here.parent / "models-by-gers/36879ef6-397c-4001-85eb-f117c48b01a2.gltf",
        _repo / "public/models/montana/14000394.gltf",
        _here / "model.gltf",
        _here / "14000394.gltf",
        _here / "36879ef6-397c-4001-85eb-f117c48b01a2.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 14000394 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 14000394 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
