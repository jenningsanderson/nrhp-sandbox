#!/usr/bin/env python3
"""MANUAL bespoke: Alberton School (96001599), 1919, Ole Bakke, Collegiate
Classical Revival. Read S7 + Photos pp.1,3,5 (captions 2,4,6; p.1 looking
northwest, p.3 entrance, p.5 other corner).
Evidence: 2.5-story frame, red brick veneer, rectangular mass in three bays,
concrete-block foundation, daylight basement of poured concrete, large brick
chimney in north end, flat built-up roof; central bay slightly projects with
recessed front entrance; 6/6 double-hung windows banded in groups of 2-5;
stepped and gabled pediment with metal coping, gables emphasize bays;
diamond-pattern concrete blocks in frieze with spandrels, letters above entry
(no lettering modeled); 1957 concrete-block gymnasium at rear reads as
separate non-contributing structure. Photo p.1: front (SE) 3 bays - side bays
groups of 5 tall windows/floor, central bay group of 4 + entrance below;
NE end 3 groups/floor; diamond insets in frieze/spandrels; basement windows.
FOOTPRINT: polygon (63x35m in local uv) merges school with SW gym/connector
block. Historic school is NE block u 2.3..34.6 (32.3m front, SE face),
v -8.8..14.9 (23.7m deep) in footprint uv (u=68.8deg NE, v=NW); model that
block only, gym portion left empty (flagged). Front faces SE to Railroad St
(photo looking NW). Heights: Overture ML 6.19m rejected - daylight basement
+ 2 tall classroom floors + frieze/parapet by photo proportion = parapet
9.9m, central pediment 11.1m (flagged).
Local: u NE along front, v NW inward; origin at footprint centroid.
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
 {'gersId':'4da67d00-e04a-4201-8af0-bfac43f9bf81','version':2,
  'outline':[[-114.4815677,47.0050953],[-114.4818681,47.0045649],[-114.481433,47.0044503],[-114.4813151,47.0046585],[-114.4813842,47.0046767],[-114.481356,47.0047265],[-114.4814305,47.0047461],[-114.4812762,47.0050185],[-114.4815677,47.0050953]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "96001599", "4da67d00-e04a-4201-8af0-bfac43f9bf81"
_ang = math.radians(68.8)
EU = (math.cos(_ang), math.sin(_ang)); EV = (-EU[1], EU[0])  # u NE, v NW
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U0, U1, VF, VR = 2.3, 34.6, -8.8, 14.9     # school block from footprint uv
PARAPET = 9.9

def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T((U0+U1)/2, (VF+VR)/2); g = B.g
    faces = {"front": S(U0, VF, U1, VF), "ne": S(U1, VF, U1, VR),
             "rear": S(U1, VR, U0, VR), "sw": S(U0, VR, U0, VF)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], PARAPET, "wall")
        B.strip(seg[0], seg[1], 0, 1.25, "trim", 0.07)       # daylight basement band
        B.strip(seg[0], seg[1], 8.55, 8.85, "trim", 0.10)    # frieze band
        B.strip(seg[0], seg[1], 9.55, PARAPET, "trim", 0.16) # coping/cornice
    # flat built-up roof slab behind parapet
    a, bb, c, d = T(U0, VF), T(U1, VF), T(U1, VR), T(U0, VR)
    g.quad("roof", P(a, 9.45), P(bb, 9.45), P(c, 9.45), P(d, 9.45), u=8, v=6, normal=[0, 1, 0])
    # central projecting bay (slight) on front
    cu = (U0+U1)/2
    seg = S(cu-4.6, VF-0.55, cu+4.6, VF-0.55); B.wall(seg[0], seg[1], PARAPET, "wall")
    for u in (cu-4.6, cu+4.6):
        seg2 = S(u, VF-0.55, u, VF); B.wall(seg2[0], seg2[1], PARAPET, "wall")
    B.strip(seg[0], seg[1], 8.55, 8.85, "trim", 0.10)
    B.strip(seg[0], seg[1], 0, 1.25, "trim", 0.07)
    # stepped gabled pediments: centre tall, side bays lower (front)
    def pediment(uc, w, htop):
        for (ww, hh) in [(w, htop-0.55), (w*0.62, htop)]:
            segp = S(uc-ww/2, VF-0.62, uc+ww/2, VF-0.62)
            B.wall(segp[0], segp[1], hh, "wall", h0=PARAPET-0.05)
            B.strip(segp[0], segp[1], hh-0.22, hh, "trim", 0.10)
        g.triangle("wall", P(T(uc-w*0.31, VF-0.62), htop-0.02),
                   P(T(uc+w*0.31, VF-0.62), htop-0.02), P(T(uc, VF-0.62), htop+0.55))
        B.disc(S(uc-1, VF-0.62, uc+1, VF-0.62)[0], S(uc-1, VF-0.62, uc+1, VF-0.62)[1],
               0.5, 0.55, htop-0.85, mat="trim", off=0.09, seg=4)  # diamond inset
    pediment(cu, 9.2, 11.0)
    pediment(U0+5.4, 8.0, 10.55); pediment(U1-5.4, 8.0, 10.55)
    # diamond-pattern frieze blocks across front + ends
    for name in ("front", "ne", "sw"):
        segf = faces[name]; L = math.hypot(segf[1][0]-segf[0][0], segf[1][1]-segf[0][1])
        n = int(L/2.15)
        for i in range(n):
            B.disc(segf[0], segf[1], (i+0.5)/n, 0.5, 9.18, mat="trim", off=0.12, seg=4)
    f = faces["front"]
    def at(u): return (u-U0)/(U1-U0)
    def group(seg, uc, count, h0, h1, total_w=None, atf=None):
        # banded classroom windows: individual tall sashes close together
        w = 1.05; gap = 0.28; tot = count*w + (count-1)*gap
        for i in range(count):
            u = uc - tot/2 + w/2 + i*(w+gap)
            t = atf(u) if atf else u  # u already t if no atf
            B.rect(seg[0], seg[1], t, w, h0, h1, mullions=0)
    # front: side bays groups of 5, central bay group of 4 (upper) / 3+3 lower
    for uc in (U0+5.4, U1-5.4):
        group(f, uc, 5, 5.15, 8.25, atf=at)
        group(f, uc, 5, 1.75, 4.75, atf=at)
        group(f, uc, 4, 0.35, 1.05, atf=at)                    # basement
    cseg = S(cu-4.6, VF-0.55, cu+4.6, VF-0.55)
    def cat(u): return (u-(cu-4.6))/9.2
    group(cseg, cu, 4, 5.15, 8.25, atf=cat)
    for du in (-3.1, 3.1):
        B.rect(cseg[0], cseg[1], cat(cu+du), 1.05, 1.75, 4.75, mullions=0)
        B.rect(cseg[0], cseg[1], cat(cu+du), 1.05, 0.35, 1.05, mullions=0)
    # recessed entrance: dark recess panel, double door, sign band (no letters), steps
    B.rect(cseg[0], cseg[1], 0.5, 3.0, 0.55, 4.35, mat="accent", trim=False, mullions=0)
    B.rect(cseg[0], cseg[1], 0.5, 1.9, 0.55, 3.15, mat="accent", mullions=1)
    B.rect(cseg[0], cseg[1], 0.5, 1.9, 3.25, 3.85, mat="accent", mullions=2)
    B.rect(cseg[0], cseg[1], 0.5, 4.6, 4.45, 5.0, mat="trim", trim=False, mullions=0)
    B.steps(cseg[0], cseg[1], 0.5, w=3.2, top=0.55, n=3)
    # NE + SW ends: 3 groups of 2 per floor (photo p.1 NE end), basement pair
    for name in ("ne", "sw"):
        seg = faces[name]
        for t in (0.22, 0.5, 0.78):
            for h0, h1 in [(5.15, 8.25), (1.75, 4.75)]:
                for dt in (-0.045, 0.045):
                    B.rect(seg[0], seg[1], t+dt, 1.05, h0, h1, mullions=0)
            B.rect(seg[0], seg[1], t, 1.0, 0.35, 1.05, mullions=0)
    # rear: regular grouped windows, plain door (gym junction SW part inferred)
    r = faces["rear"]
    for uc in (U0+5.4, cu, U1-5.4):
        for i in range(4):
            u = uc - 2.0 + i*1.33
            t = (U1-u)/(U1-U0)
            B.rect(r[0], r[1], t, 1.05, 5.15, 8.25, mullions=0)
            B.rect(r[0], r[1], t, 1.05, 1.75, 4.75, mullions=0)
    # large brick chimney in north (NE) end
    c = T(U1-2.2, VR-4.5); yaw = math.atan2(-EU[1], EU[0])
    g.box("wall", [c[0], 10.7, -c[1]], [1.3, 2.6, 1.3], yaw=yaw)
    g.box("trim", [c[0], 11.95, -c[1]], [1.5, 0.22, 1.5], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Alberton School", GERS, B,
        [0.56, 0.30, 0.23, 1], [0.34, 0.33, 0.32, 1], [0.16, 0.20, 0.24, 1],
        PARAPET, 12.06,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Red brick 2.5-story "
        "Collegiate Classical Revival, flat roof, stepped/gabled pediments, "
        "diamond frieze blocks, banded 6/6 classroom windows (groups of 5/4), "
        "projecting central bay, recessed entrance, sign band no lettering, "
        "daylight basement, NE brick chimney. Parapet 9.9m/pediment 11.1m by "
        "photo proportion (Overture ML 6.19m rejected, flagged); chimney "
        "12.06m. Footprint merges 1957 gym/connector SW block - historic "
        "school block (32.3x23.7m, front SE) modeled only. No generator, "
        "no photo textures.",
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
        _repo / "models/montana/by-gers/4da67d00-e04a-4201-8af0-bfac43f9bf81/model.gltf",
        _here.parent / "models-by-gers/4da67d00-e04a-4201-8af0-bfac43f9bf81.gltf",
        _repo / "public/models/montana/96001599.gltf",
        _here / "model.gltf",
        _here / "96001599.gltf",
        _here / "4da67d00-e04a-4201-8af0-bfac43f9bf81.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 96001599 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 96001599 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
