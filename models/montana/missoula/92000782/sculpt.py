#!/usr/bin/env python3
"""MANUAL bespoke: Florence Hotel (92000782), 111 N Higgins Ave, Missoula, 1941.
Read S7 + Photos pp.1,3,5,7 (captions 2,4,6,8: looking NW at hotel+garage,
SW at Higgins facade/main entrance, west at main entrance, NE at garage+hotel).
Evidence: 7-story Art Moderne reinforced/architectural concrete, rectangular
main block + 1-story wing west along Front St + parking garage west (5 levels,
2 above ground, banding extended, 2 garage doors south); smooth concrete piers
dominate, terra-cotta tile spandrels/horizontal members, continuous horizontal
terra-cotta banding wrapping south+east separating retail from upper stories;
prominent square window bays in vertical tiers east/west/south; tier above
primary lobby entrance (east, centred) projecting glass-block balconies +
decorative cap above parapet; curved glass blocks SE+NE corners echoed on
balcony corners; north alley facade devoid of tile/glass block/window bays,
freight entrance; ground storefronts/entries east+south, terra-cotta piers
over polished black granite bases, carrara black glass under plate glass,
awning-box cornices, marquees over hotel entrances; vertical blade sign on
east facade (p.3, lettering omitted); flat roof parapet.
FOOTPRINT FLAG: Overture polygon ~75x63m covers main block + garage + wing
and ML-smoothed corners/neighbours; east edge (50.7m) and south edge (40m)
are the real street facades and are used as datum, main block modelled
44m (E facade) x 30m deep, garage/wing west along south, NW polygon area
left empty rather than fabricated.
Heights: parapet/eave/total 26.5m (Overture, 7 floors), ground 4.6m.
Local: u north along east (Higgins) facade from SE corner, v west inward.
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
 {'gersId':'110c5bf5-4c46-43e7-907d-96ccdd130393','version':1,
  'outline':[[-113.9958705,46.870427],[-113.9954128,46.870246],[-113.9951424,46.8706657],[-113.995616,46.8707825],[-113.9956546,46.8707435],[-113.9958295,46.8708255],[-113.9959161,46.8707508],[-113.9961323,46.8705643],[-113.9958705,46.870427]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "92000782", "110c5bf5-4c46-43e7-907d-96ccdd130393"
EU = (0.406, 0.914); EV = (-0.914, 0.406); ORIGIN = (14.2, -33.2)  # SE corner inset
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PARAPET, GROUND = 26.5, 4.6
FLOORS = [GROUND + i * 3.35 for i in range(6)]  # upper floor sill bases approx
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(22, 15))
    yaw = math.atan2(-EU[1], EU[0])
    def ubox(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [w, h1 - h0, d], yaw=yaw)
    U, V = 44.0, 30.0
    east = S(0, 0, U, 0); south = S(V, 0, 0, 0)  # placeholder replaced below
    south = (T(0, V), T(0, 0))                    # west->east along south face (u=0)
    # south face segment in (u=0, v) coords: use custom endpoints
    south = (T(0, V), T(0, 0))
    north = (T(U, 0), T(U, V)); west = (T(U, V), T(0, V))
    # NOTE south/north faces run along v; east/west along u.
    for seg in (east, south, north, west):
        B.wall(seg[0], seg[1], PARAPET, "wall")
        B.strip(seg[0], seg[1], PARAPET - 0.55, PARAPET, "trim", 0.14)   # parapet cap
        B.strip(seg[0], seg[1], 0, 0.65, "accent", 0.08)                 # black granite base
    # flat roof + penthouse
    a, bb, c, d = T(0.4, 0.4), T(U - 0.4, 0.4), T(U - 0.4, V - 0.4), T(0.4, V - 0.4)
    g.quad("roof", P(a, PARAPET - 0.25), P(bb, PARAPET - 0.25), P(c, PARAPET - 0.25), P(d, PARAPET - 0.25),
           u=8, v=6, normal=[0, 1, 0])
    ubox(30, 14, 12, 9, PARAPET - 0.2, PARAPET + 1.6, "wall")
    # continuous terra-cotta band above retail, wrapping east+south (striped)
    for seg in (east, south):
        for k in range(4):
            B.strip(seg[0], seg[1], GROUND - 0.15 + k * 0.34, GROUND + 0.12 + k * 0.34,
                    "trim" if k % 2 == 0 else "accent", 0.16)
    def tiers(seg, length, n, skip_centre=False):
        """Dark recessed window-bay tiers between wide smooth piers (photos):
        continuous accent strip + terra-cotta spandrel band per floor."""
        for i in range(n):
            t = (i + 0.5) / n
            if skip_centre and abs(t - 0.5) < 0.6 / n:
                continue
            B.poly(seg[0], seg[1], t, 1.55, [(-.5, GROUND + 1.25), (.5, GROUND + 1.25),
                   (.5, PARAPET - 0.6), (-.5, PARAPET - 0.6)], "accent", 0.07)
            for fl in FLOORS:
                B.poly(seg[0], seg[1], t, 1.55, [(-.5, fl + 1.18), (.5, fl + 1.18),
                       (.5, fl + 1.5), (-.5, fl + 1.5)], "trim", 0.1)
    tiers(east, U, 12, skip_centre=True)     # Higgins facade, balcony tier at centre
    tiers(south, V, 8)
    tiers(west, U, 10)
    # north alley facade: plain, small windows, freight entrance
    for i in range(8):
        for fl in FLOORS:
            B.poly(north[0], north[1], (i + 0.5) / 8, 1.1, [(-.5, fl + 1.7), (.5, fl + 1.7), (.5, fl + 3.0), (-.5, fl + 3.0)], "accent", 0.07)
    B.door(north[0], north[1], 0.5, w=2.6, h0=0.1, h1=3.6, transom=False)
    # curved glass-block corners SE (u=0,v=0) and NE (u=U,v=0): accent cylinders + rings
    for (u, v) in [(0, 0), (U, 0)]:
        c = T(u, v)
        g.cylinder("accent", [c[0], GROUND + 1.2, -c[1]], 1.05, PARAPET - GROUND - 1.75, segments=12)
        for fl in FLOORS:
            g.cylinder("trim", [c[0], fl + 1.22, -c[1]], 1.12, 0.3, segments=12)
        g.cylinder("trim", [c[0], PARAPET - 0.55, -c[1]], 1.18, 0.55, segments=12)
    # balcony tier above east main entrance (centre u=22): projecting glass-block balconies
    for fl in FLOORS:
        ubox(22, -0.55, 2.5, 1.1, fl + 1.35, fl + 2.35, "accent")
        ubox(22, -0.55, 2.7, 1.25, fl + 1.22, fl + 1.38, "trim")
        B.rect(east[0], east[1], 0.5, 1.7, fl + 2.4, fl + 3.2, mat="accent", trim=False, mullions=1)
    ubox(22, -0.35, 3.0, 0.9, PARAPET - 0.4, PARAPET + 1.5, "accent")   # decorative cap
    ubox(22, -0.35, 3.6, 1.0, PARAPET + 1.5, PARAPET + 1.95, "trim")
    # ground storefronts east: plate glass + black bases, entries; main entrance centre + marquee
    for i in range(12):
        t = (i + 0.5) / 12
        if abs(t - 0.5) < 0.05:
            continue
        B.poly(east[0], east[1], t, 2.5, [(-.5, 0.65), (.5, 0.65), (.5, 3.55), (-.5, 3.55)], "accent", 0.07)
        B.poly(east[0], east[1], t, 2.5, [(-.5, 3.62), (.5, 3.62), (.5, 4.15), (-.5, 4.15)], "trim", 0.09)
    B.door(east[0], east[1], 0.5, w=3.4, h0=0.1, h1=3.9, double=True, transom=True)
    ubox(22, -1.15, 6.5, 2.3, 4.05, 4.35, "accent")                     # marquee, no lettering
    # stepped chevron panel above marquee (p.5)
    for k in range(3):
        B.rect(east[0], east[1], 0.5, 5.6 - k * 1.3, GROUND + 0.35 + k * 0.42, GROUND + 0.72 + k * 0.42,
                mat="accent" if k % 2 == 0 else "trim", trim=False, mullions=0)
    # vertical blade sign north of entrance (blank)
    ubox(29.5, -0.85, 0.35, 1.5, 6.5, 19.5, "accent")
    # south ground: 2 lobby entries + retail entries, marquees, storefronts
    for i in range(8):
        t = (i + 0.5) / 8
        B.poly(south[0], south[1], t, 2.4, [(-.5, 0.65), (.5, 0.65), (.5, 3.55), (-.5, 3.55)], "accent", 0.07)
    for v in (9, 21):
        # door on south face: t measured west->east, v from east corner
        B.door(south[0], south[1], 1 - v / V, w=2.2, h0=0.1, h1=3.7, double=True, transom=False)
        c = T(-1.0, v); g.box("accent", [c[0], 4.2, -c[1]], [2.0, 0.3, 5.0], yaw=yaw)
    # 1-story wing + parking garage west along Front (south): v[V, V+20], u[0,13]
    gw = (T(0, V + 20), T(0, V))          # south face of garage/wing
    ge = (T(13, V + 20), T(13, V))
    gn = (T(13, V), T(13, V + 20))
    for seg, h in [(gw, 7.6), (ge, 7.6), (gn, 7.6)]:
        B.wall(seg[0], seg[1], h, "wall")
        B.strip(seg[0], seg[1], h - 0.4, h, "trim", 0.12)
    a, bb, c, d = T(0.3, V + 0.3), T(12.7, V + 0.3), T(12.7, V + 19.7), T(0.3, V + 19.7)
    g.quad("roof", P(a, 7.45), P(bb, 7.45), P(c, 7.45), P(d, 7.45), u=4, v=4, normal=[0, 1, 0])
    for k in range(4):  # banding extended onto garage
        B.strip(gw[0], gw[1], GROUND - 0.15 + k * 0.34, GROUND + 0.12 + k * 0.34,
                "trim" if k % 2 == 0 else "accent", 0.16)
    for t in (0.28, 0.72):  # two garage doors south + storefront/awning west part
        B.poly(gw[0], gw[1], t, 4.6, [(-.5, 0.15), (.5, 0.15), (.5, 3.9), (-.5, 3.9)], "accent", 0.07)
    for i in range(5):      # solid panel piers above garage (p.7)
        B.poly(gw[0], gw[1], (i + 0.5) / 5, 2.6, [(-.5, 5.9), (.5, 5.9), (.5, 7.45), (-.5, 7.45)], "wall", 0.07)
    ubox(6.5, V + 20.6, 13, 1.4, 3.95, 4.2, "accent")  # awning box cornice
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Florence Hotel", GERS, B,
      [0.84, 0.80, 0.72, 1], [0.36, 0.34, 0.32, 1], [0.13, 0.15, 0.17, 1], PARAPET, PARAPET + 1.95,
      "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. 7-story Art Moderne concrete, parapet 26.5m, smooth piers + square window tiers + terra-cotta spandrels, banding over retail, curved glass-block SE/NE corners, glass-block balcony tier + cap over Higgins entrance, marquees, blank blade sign, plain north alley facade, garage/1-story wing west. Footprint covers block+garage, NW area left empty (flagged). No generator, no photo textures, no lettering.",
      texture="ashlar")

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
        _repo / "models/montana/by-gers/110c5bf5-4c46-43e7-907d-96ccdd130393/model.gltf",
        _here.parent / "models-by-gers/110c5bf5-4c46-43e7-907d-96ccdd130393.gltf",
        _repo / "public/models/montana/92000782.gltf",
        _here / "model.gltf",
        _here / "92000782.gltf",
        _here / "110c5bf5-4c46-43e7-907d-96ccdd130393.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 92000782 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 92000782 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
