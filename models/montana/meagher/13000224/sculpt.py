#!/usr/bin/env python3
"""MANUAL bespoke: Stockmen's Bank of Martinsdale (13000224), 1919.
TEXT ONLY: Photos PDF is NPS not-digitized placeholder (viewed p.1).
Read nomination S7 in full. Evidence: one-story brick/structural clay tile,
~60x30ft, longer side E-W along Grant Ave, NW corner Main+Grant; roof slopes
16ft east facade to 12ft rear, obscured by brick parapet; openings only east
(primary, Main St) + south (Grant); brown tapestry brick public facades vs
red brick north/rear; east once 3 symmetrical bays, squared pilasters,
recessed panels w/ stepped stretcher + dentils, entablature, cast concrete
frieze/cornice w/ block modillions, parapet pilasters re-emerge, STOCKMENS
BANK wood letters on architrave; only south east bay intact: 5x5ft stationary
pane + 3-light Union Jack transom, concrete sill, soldier lintel full panel
width; centre+north east reworked c.1960: wood beams/post continuous lintel,
centre solid door w/ original transom, north vertical-board garage door
(red, entrance/lintel blue at nomination); south 5 bays, westernmost entrance,
other 4 windows identical 5x5+Union Jack, chimney in 4th pilaster from east;
north/west solid red brick, north parapet steps down 3x east->rear.
Footprint Overture 17.7x8.4m vs text 18.3x9.1m: close, used as-is.
Local: u west->east along south edge pts2->3, v south->north. East facade
is short edge at u=17.7 (justified: Main St frontage, text), south long.
Heights text: east parapet 16ft=4.88m, rear 12ft=3.66m.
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
 {'gersId':'8b092cf6-3599-4402-885c-be4e18005821','version':1,
  'outline':[[-110.3149354,46.4586803],[-110.315165,46.4587002],[-110.3151787,46.458625],[-110.3149492,46.4586051],[-110.3149354,46.4586803]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "13000224", "8b092cf6-3599-4402-885c-be4e18005821"

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # local frame from footprint: origin pts[2] (SW), u to pts[3] (SE), v to pts[1] (NW-ish north)
    O = pts[2]; U = [pts[3][0]-O[0], pts[3][1]-O[1]]; LU = math.hypot(*U); U = [c/LU for c in U]
    V = [-U[1], U[0]]  # north-ish
    W = 8.4  # depth south->north (footprint short edge)
    def T(u, v): return [O[0]+u*U[0]+v*V[0], O[1]+u*U[1]+v*V[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    EAST_H, REAR_H = 4.88, 3.66
    # walls: east full height, west rear height, south/north stepped segments
    e = S(LU, 0, LU, W); B.wall(e[0], e[1], EAST_H, "wall")
    w = S(0, W, 0, 0); B.wall(w[0], w[1], REAR_H, "wall")
    # south wall in 5 bay segments, parapet stepping down westward 4.88->3.9
    seg_h = [3.95, 4.18, 4.42, 4.65, EAST_H]  # west->east
    for i in range(5):
        s = S(i*LU/5, 0, (i+1)*LU/5, 0); B.wall(s[0], s[1], seg_h[i], "wall")
    # north wall solid, parapet steps down three times east->rear (text)
    for i, h in enumerate([REAR_H, 4.05, 4.45, EAST_H]):  # west->east quarters
        s = S(i*LU/4, W, (i+1)*LU/4, W); B.wall(s[0], s[1], h, "wall")
    # sloping membrane roof east high -> west low, inset behind parapet
    a, bb, c, d = T(0.25, 0.25), T(LU-0.25, 0.25), T(LU-0.25, W-0.25), T(0.25, W-0.25)
    B.roof_quad("roof", (a, REAR_H-0.05), (bb, EAST_H-0.55), (c, EAST_H-0.55), (d, REAR_H-0.05))
    # entablature: architrave strip + concrete frieze/cornice (trim) + modillions, east & south
    def entablature(seg, htop):
        B.strip(seg[0], seg[1], htop-1.05, htop-0.78, "wall", 0.10)   # architrave
        B.strip(seg[0], seg[1], htop-0.72, htop-0.42, "trim", 0.16)   # concrete frieze
        B.strip(seg[0], seg[1], htop-0.42, htop-0.22, "trim", 0.24)   # cornice
        L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1]); n = max(4, int(L/0.55))
        for i in range(n):  # block modillions
            B.rect(seg[0], seg[1], (i+0.5)/n, 0.20, htop-0.72, htop-0.44, mat="trim", trim=False, mullions=0)
        B.strip(seg[0], seg[1], htop-0.22, htop, "wall", 0.08)        # parapet
    entablature(e, EAST_H)
    for i in range(5):
        entablature(S(i*LU/5, 0, (i+1)*LU/5, 0), seg_h[i])
    # STOCKMENS BANK wood letters on east architrave: 13 small trim blocks (abstracted, flagged)
    for i in range(13):
        B.poly(e[0], e[1], 0.14+0.72*i/12, 0.30, [(-.5,EAST_H-1.02),(.5,EAST_H-1.02),(.5,EAST_H-0.80),(-.5,EAST_H-0.80)], "trim", 0.16)
    # pilasters east (4, defining 3 bays) lower 3/4 + parapet re-emergence
    def pilaster(seg, t, htop):
        B.rect(seg[0], seg[1], t, 0.55, 0.0, htop-1.05, mat="wall", trim=False, mullions=0)
        B.rect(seg[0], seg[1], t, 0.55, htop-0.22, htop+0.02, mat="wall", trim=False, mullions=0)
    for t in (0.03, 0.365, 0.635, 0.97): pilaster(e, t, EAST_H)
    # recessed panel crowns east: stepped stretcher strips above openings
    for t in (0.20, 0.50, 0.80):
        for k in range(3):
            B.rect(e[0], e[1], t, 1.9-0.3*k, 3.18+0.14*k, 3.32+0.14*k, mat="wall", trim=False, mullions=0)
    # east south bay intact window 5x5ft=1.52m + Union Jack transom (3 lights, spokes)
    def bank_window(seg, t):
        B.rect(seg[0], seg[1], t, 1.52, 0.85, 2.37, mullions=0)          # stationary pane
        B.rect(seg[0], seg[1], t, 1.52, 2.45, 3.05, mullions=2)          # transom 3 lights
        # Union Jack spokes: diagonal-ish small trim bars in transom
        for dt in (-0.028, 0.0, 0.028):
            B.rect(seg[0], seg[1], t+dt, 0.07, 2.45, 3.05, mat="trim", trim=False, mullions=0)
        B.rect(seg[0], seg[1], t, 2.1, 0.68, 0.82, mat="trim", trim=False, mullions=0)  # concrete sill full panel
        B.rect(seg[0], seg[1], t, 2.1, 3.08, 3.24, mat="wall", trim=False, mullions=0)  # soldier lintel
    bank_window(e, 0.20)
    # east centre entrance (solid door + original transom) + north garage door, beam/post lintel
    B.door(e[0], e[1], 0.46, w=1.05, h0=0.05, h1=2.35, transom=True)
    B.rect(e[0], e[1], 0.80, 2.15, 0.05, 2.95, mat="accent", trim=True, mullions=5)  # vertical-board garage
    for hh in (0.75,1.45,2.15): B.rect(e[0],e[1],0.80,2.15,hh,hh+0.08,mat='trim',trim=False,mullions=0)
    B.rect(e[0], e[1], 0.635, 0.22, 0.0, 3.10, mat="trim", trim=False, mullions=0)   # wood post
    B.rect(e[0], e[1], 0.63, 3.6, 3.02, 3.30, mat="trim", trim=False, mullions=0)    # continuous beam lintel
    B.steps(e[0], e[1], 0.46, w=1.6, top=0.18, n=1)
    # south facade: 5 bays, pilasters, 4 windows east, entrance westernmost
    s_all = S(LU, 0, 0, 0)  # east->west so t increases westward; outward south
    # NOTE Builder outward uses centroid, direction only sets t origin
    for i in range(6):
        u = i*LU/5; h = seg_h[min(i, 4)] if i < 5 else EAST_H
        seg = S(max(0, u-0.01), 0, min(LU, u+0.01), 0)
        # pilaster as narrow wall strip on south face at bay division
        sseg = S(0, 0, LU, 0); pilaster(sseg, u/LU, seg_h[min(int(u/(LU/5)), 4)])
    for i in range(1, 5):  # window bays (eastern four), centre u
        u = (i+0.5)*LU/5; sseg = S(0, 0, LU, 0); bank_window(sseg, u/LU)
    # westernmost south entrance: smaller stationary light east + door west + Union Jack above
    sseg = S(0, 0, LU, 0)
    B.door(sseg[0], sseg[1], 0.055, w=1.0, h0=0.05, h1=2.30, transom=False)
    B.rect(sseg[0], sseg[1], 0.135, 0.85, 0.85, 2.30, mullions=0)
    B.rect(sseg[0], sseg[1], 0.095, 1.9, 2.42, 3.00, mullions=2)
    B.steps(sseg[0], sseg[1], 0.055, w=1.5, top=0.18, n=1)
    # chimney incorporated in 4th pilaster from east on south (u ~ LU-3*LU/5)
    cu = LU - 3*LU/5; c = T(cu, 0.35); yaw = math.atan2(-U[1], U[0])
    g.box("wall", [c[0], 2.9, -c[1]], [0.75, 3.4, 0.75], yaw=yaw)  # rises through parapet zone
    g.box("trim", [c[0], 4.62, -c[1]], [0.92, 0.16, 0.92], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Stockmen's Bank of Martinsdale", GERS, B,
        [0.48, 0.33, 0.24, 1], [0.35, 0.34, 0.33, 1], [0.16, 0.20, 0.24, 1], 4.88, 4.90,
        "Manual bespoke TEXT ONLY (Photos PDF NPS not-digitized placeholder viewed). 1919 one-story Neo-Classical brick bank, 60x30ft text vs 17.7x8.4m footprint used; east Main St facade 16ft parapet, rear 12ft, sloping membrane roof behind parapet, pilasters/recessed panels/entablature/concrete frieze+modillions, 5x5ft windows+Union Jack transoms, c.1960 centre door+north garage, south 5 bays w/ west entrance+chimney pilaster, solid north/west. Brown tapestry vs red rear not differentiated (single wall material). No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/8b092cf6-3599-4402-885c-be4e18005821/model.gltf",
        _here.parent / "models-by-gers/8b092cf6-3599-4402-885c-be4e18005821.gltf",
        _repo / "public/models/montana/13000224.gltf",
        _here / "model.gltf",
        _here / "13000224.gltf",
        _here / "8b092cf6-3599-4402-885c-be4e18005821.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 13000224 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 13000224 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
