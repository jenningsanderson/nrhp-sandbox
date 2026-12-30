#!/usr/bin/env python3
"""MANUAL bespoke: Wilma Theatre (79001407), Missoula, 104 S. Higgins Ave, 1921.
Read nomination Section 7 + Photos p.1 (front elevation, Higgins Ave bridge
foreground) and p.3 (west elevation) viewed; pp.5+ are theatre interior.
Evidence: 8 stories + mezzanine + basement, fireproof, Chicago style,
67ft wide x 189ft long brown brick; first 65ft of side elevation designed
as unit with principal facade; front (south) elevation 3 parts: central
4 windows divided by raised pilasters flanked by paired windows each end;
west elevation 4 parts, central paired windows w/ pilasters; 8th floor set
off by banded cornice, pilasters accented terra-cotta panels grecian urn;
double cornice w/ brackets floral pendants/fleur-de-lis, incandescent row;
rear theatre brick pilasters, coffered panels along roofline, penthouse
over stage; cantilevered concrete walkway length of west elevation;
1951 marquee (photo blade sign, modeled without lettering).
Photo p.1: 8 window rows front (pair|4|pair), 8th floor terra-cotta
panels between windows, deep bracketed double cornice, blade sign at
front corner, lower theatre block behind left. Photo p.3: west tower
face pair|pair|pair|pair-ish, band above 2nd floor, blank coffered
theatre wall, stage penthouse taller at far (north) end, fire escape,
walkway on posts over ground storefronts/parking.
Local frame u SE->NW along long axis, v SW->NE across. Footprint polygon
~61m long x ~25m wide vs text 57.6x20.4m: FLAG width ~4.5m wider than
nomination (walkway/marquee/side additions in OSM outline); sculpted to
footprint outline, tower u0-26, theatre u26-60. Height Overture 31.4m
kept (8 stories+mezzanine): parapet/cornice base 30.0, cornice top 31.4.
Principal facade SE front (Higgins/bridge), west elevation SW side.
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
 {'gersId':'f0f685c8-b0fd-48c7-97c9-c0c6e6e49ee9','version':1,
  'outline':[[-113.9960061,46.8697603],[-113.9962944,46.8699069],[-113.9964022,46.869799],[-113.9964762,46.8697254],[-113.9958551,46.8693969],[-113.9957309,46.8696187],[-113.9960061,46.8697603]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79001407", "f0f685c8-b0fd-48c7-97c9-c0c6e6e49ee9"
EU = (-0.7930416650028959, 0.6091673970013783)    # SE->NW
EV = (0.6091673970013783, 0.7930416650028959)     # SW->NE
ORIGIN = (17.77, -29.01)                          # SW-front footprint corner
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PARAPET, TOTAL = 30.0, 31.4
TOWER_U = 26.0
# floor window centres: ground/mezzanine + floors 2-8
ROWS = [6.9, 10.35, 13.8, 17.25, 20.7, 24.15, 27.9]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    def ubox(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [w, h1 - h0, d], yaw=yaw)
    # ---------- 8-story tower u 0..26, v 0..25 (front edge slants u 0->7.4)
    B.c = T(13, 12.5)
    front = S(0, 0, 7.4, 25.2)          # SE principal facade
    west = S(0, 0, TOWER_U, 0)          # SW / west elevation
    east = S(7.4, 25.2, 33.6, 24.85)    # NE side (to footprint step)
    back = S(TOWER_U, 0, TOWER_U, 25.0)  # NW wall above theatre roof
    for seg in (front, west, back):
        B.wall(seg[0], seg[1], PARAPET, "wall", 0, 0)
    B.wall(east[0], T(26.0, 25.0), PARAPET, "wall", 0, 0)      # east tower wall
    B.wall(T(26.0, 25.0), east[1], 15.8, "wall", 0, 0)          # east theatre wall to step
    # flat roof slab
    a, bb, c, d = T(0.3, 0.3), T(7.4, 24.9), T(TOWER_U, 24.7), T(TOWER_U, 0.3)
    g.quad("roof", P(a, 29.7), P(bb, 29.7), P(c, 29.7), P(d, 29.7), u=6, v=6, normal=[0, 1, 0])
    # bands: above ground/mezzanine (photo p.3), 8th-floor banded cornice
    for seg in (front, west, east, back):
        B.strip(seg[0], seg[1], 5.15, 5.55, "trim", 0.16)
        B.strip(seg[0], seg[1], 25.9, 26.35, "trim", 0.20)
        B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.10)
    # double cornice w/ brackets, all tower faces
    for seg in (front, west, back):
        B.strip(seg[0], seg[1], 29.15, 29.6, "trim", 0.34)
        B.strip(seg[0], seg[1], 30.35, 30.75, "trim", 0.52)
        B.strip(seg[0], seg[1], 30.75, TOTAL, "roof", 0.62)   # tiled cap
        n, L = B.outward(seg[0], seg[1])
        nb = int(L / 1.15)
        for i in range(nb):
            B.rect(seg[0], seg[1], (i + 0.5) / nb, 0.34, 29.6, 30.35,
                   mat="trim", trim=False, mullions=0)          # brackets
    # east cornice only over tower portion (first ~19m of east seg)
    eseg = S(7.4, 25.2, 26.0, 25.0)
    for h0, h1, off, mat in [(29.15, 29.6, 0.34, "trim"), (30.35, 30.75, 0.52, "trim"),
                             (30.75, TOTAL, 0.62, "roof")]:
        B.strip(eseg[0], eseg[1], h0, h1, mat, off)
    # windows: front pair | 4 singles pilaster-divided | pair (text+photo)
    front_ts = [0.10, 0.175, 0.345, 0.46, 0.575, 0.69, 0.845, 0.92]
    for hc in ROWS:
        for t in front_ts:
            B.rect(front[0], front[1], t, 1.15, hc - 1.05, hc + 1.05, mullions=0)
    # raised pilasters between groups + terra-cotta urn panels at 8th floor
    for t in (0.26, 0.40, 0.515, 0.63, 0.765):
        B.rect(front[0], front[1], t, 0.55, 5.55, 29.15, mat="wall", trim=False, mullions=0)
        B.rect(front[0], front[1], t, 0.62, 26.7, 28.9, mat="trim", trim=False, mullions=0)
    for t in (0.035, 0.97):  # corner pilasters
        B.rect(front[0], front[1], t, 0.8, 5.55, 29.15, mat="wall", trim=False, mullions=0)
    # west tower face: 4 paired groups (photo p.3)
    west_ts = [0.10, 0.17, 0.36, 0.43, 0.62, 0.69, 0.86, 0.93]
    for hc in ROWS:
        for t in west_ts:
            B.rect(west[0], west[1], t, 1.1, hc - 1.05, hc + 1.05, mullions=0)
    for t in (0.265, 0.525, 0.775):
        B.rect(west[0], west[1], t, 0.55, 5.55, 29.15, mat="wall", trim=False, mullions=0)
        B.rect(west[0], west[1], t, 0.62, 26.7, 28.9, mat="trim", trim=False, mullions=0)
    # east tower face: regular paired bays (unseen, inferred from west)
    for hc in ROWS:
        for t in (0.12, 0.20, 0.42, 0.50, 0.72, 0.80):
            B.rect(eseg[0], eseg[1], t, 1.1, hc - 1.05, hc + 1.05, mullions=0)
    # back wall windows above theatre roof (inferred few)
    for hc in ROWS[3:]:
        for t in (0.25, 0.5, 0.75):
            B.rect(back[0], back[1], t, 1.1, hc - 1.05, hc + 1.05, mullions=0)
    # ground floor: storefronts front + west, theatre entrance + marquee
    for t in (0.16, 0.38, 0.62, 0.84):
        B.rect(front[0], front[1], t, 3.4, 0.7, 4.4, mullions=2)
    for t in (0.18, 0.45, 0.72):
        B.rect(west[0], west[1], t, 3.6, 0.7, 4.4, mullions=2)
    B.door(front[0], front[1], 0.5, w=2.6, h0=0.2, h1=3.6, double=True, transom=True)
    # marquee slab projecting from front centre + blade sign (no lettering)
    mc = T(3.7, 12.6)
    # front outward normal in plan ~ -EU rotated: use ubox offset toward SE (-u)
    ubox(2.1, 12.6, 3.4, 7.2, 4.55, 5.15, mat="accent")
    ubox(2.1, 12.6, 3.6, 7.5, 5.15, 5.32, mat="trim")
    # blade sign at front SW corner, vertical panel perpendicular to front
    ubox(-0.4, 2.2, 2.9, 0.35, 5.8, 11.8, mat="trim")
    ubox(-0.4, 2.2, 3.2, 0.18, 11.8, 12.15, mat="trim")
    ubox(-0.4, 2.2, 3.2, 0.18, 5.45, 5.8, mat="trim")
    # ---------- lower theatre block u 26..60
    B.c = T(43, 12)
    th_west = S(TOWER_U, 0, 59.6, 0)
    th_nw = S(59.6, 0, 60.1, 9.9)
    th_nw2 = S(60.1, 9.9, 60.86, 24.33)
    th_east = S(60.86, 24.33, 33.6, 24.85)
    TH = 15.8
    for seg in (th_west, th_nw, th_nw2, th_east):
        B.wall(seg[0], seg[1], TH, "wall", 0, 0)
        B.strip(seg[0], seg[1], TH - 0.9, TH - 0.25, "trim", 0.18)  # coffered roofline band
        B.strip(seg[0], seg[1], 5.15, 5.5, "trim", 0.14)
    # theatre flat roof
    a, bb, c, d = T(TOWER_U, 0.3), T(59.4, 0.3), T(60.5, 24.0), T(33.8, 24.5)
    g.quad("roof", P(a, TH - 0.25), P(bb, TH - 0.25), P(c, TH - 0.25), P(d, TH - 0.25),
           u=8, v=6, normal=[0, 1, 0])
    # blank coffered panels + pilasters, west theatre wall (photo p.3)
    for i in range(7):
        t = (i + 0.5) / 7
        B.rect(th_west[0], th_west[1], t, 3.1, 7.2, 13.9, mat="wall", trim=True, mullions=0)
        if i:
            B.rect(th_west[0], th_west[1], i / 7, 0.6, 5.5, TH - 0.9,
                   mat="wall", trim=False, mullions=0)
    for i in range(5):  # east theatre panels (inferred)
        B.rect(th_east[0], th_east[1], (i + 0.5) / 5, 3.2, 7.2, 13.9,
               mat="wall", trim=True, mullions=0)
    # ground doors/windows west theatre + storefronts
    for t in (0.15, 0.4, 0.65, 0.88):
        B.rect(th_west[0], th_west[1], t, 2.6, 0.7, 4.3, mullions=1)
    B.door(th_west[0], th_west[1], 0.52, w=1.4, h0=0.2, h1=3.2, double=True, transom=False)
    # stage penthouse over far (NW) end, taller blank block (photo p.3 left)
    B.c = T(53, 12)
    ph = [S(47, 1.5, 47, 22.5), S(47, 22.5, 59.8, 22.5), S(59.8, 22.5, 59.8, 1.5),
          S(59.8, 1.5, 47, 1.5)]
    for seg in ph:
        B.wall(seg[0], seg[1], 20.6, "wall", TH - 0.4, 0)
        B.strip(seg[0], seg[1], 19.9, 20.6, "trim", 0.22)
    a, bb, c, d = T(47.3, 1.8), T(59.5, 1.8), T(59.5, 22.2), T(47.3, 22.2)
    g.quad("roof", P(a, 20.55), P(bb, 20.55), P(c, 20.55), P(d, 20.55), u=5, v=5, normal=[0, 1, 0])
    for t in (0.3, 0.55, 0.8):  # coffered panels penthouse west
        B.rect(ph[3][0], ph[3][1], t, 2.6, 16.4, 19.5, mat="wall", trim=True, mullions=0)
    # cantilevered concrete walkway along west elevation (tower+theatre)
    ubox(30, -1.15, 62, 2.3, 4.85, 5.15, mat="trim")
    for i in range(14):  # posts + railing
        u = 1.5 + i * 4.4
        ubox(u, -2.15, 0.22, 0.22, 0, 4.85, mat="trim")
        ubox(u, -2.2, 0.09, 0.09, 5.15, 6.1, mat="accent")
    ubox(30, -2.2, 62, 0.09, 6.02, 6.12, mat="accent")
    # fire escape west theatre wall (photo p.3): 2 platforms + stairs
    for lvl, u0 in ((10.6, 36), (13.9, 40)):
        ubox(u0, -0.85, 5.2, 1.5, lvl, lvl + 0.14, mat="accent")
        ubox(u0, -1.55, 5.2, 0.08, lvl + 0.95, lvl + 1.05, mat="accent")
        for k in range(7):  # stair flight down toward tower
            ubox(u0 - 2.9 - k * 0.55, -0.85, 0.6, 1.3,
                 lvl - 0.45 * (k + 1), lvl - 0.45 * (k + 1) + 0.12, mat="accent")
    ubox(31.5, -0.85, 4.6, 1.5, 7.3, 7.44, mat="accent")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Wilma Theatre", GERS, B,
        [0.56, 0.39, 0.29, 1], [0.36, 0.34, 0.32, 1], [0.16, 0.20, 0.24, 1],
        PARAPET, TOTAL,
        "Manual bespoke from S7 + Photos pp.1,3 viewed (interior pp.5+). 8-story brown-brick "
        "Chicago-style tower: front pair|4 pilaster-divided|pair windows, 8th-floor band + "
        "terra-cotta urn panels, bracketed double cornice 31.4m (Overture height kept), marquee + "
        "blade sign without lettering; lower theatre block coffered blank panels, stage penthouse "
        "20.6m, west cantilevered walkway + fire escape. FOOTPRINT FLAG: polygon ~61x25m vs text "
        "189x67ft (57.6x20.4m), ~4.5m wider than nomination; sculpted to footprint outline. "
        "No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/f0f685c8-b0fd-48c7-97c9-c0c6e6e49ee9/model.gltf",
        _here.parent / "models-by-gers/f0f685c8-b0fd-48c7-97c9-c0c6e6e49ee9.gltf",
        _repo / "public/models/montana/79001407.gltf",
        _here / "model.gltf",
        _here / "79001407.gltf",
        _here / "f0f685c8-b0fd-48c7-97c9-c0c6e6e49ee9.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001407 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001407 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
