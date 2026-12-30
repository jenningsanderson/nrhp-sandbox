#!/usr/bin/env python3
"""MANUAL bespoke: Livingston Memorial Hospital (100002309), 1955,
Cushing & Terrell, 504 S. 13th St. TEXT-ONLY: Photos PDF fetch returned
NPS 'Unknown Asset' PNG placeholder; S7 read in full (per-wing elevations,
window-band counts/widths, photo log). No building photo seen.
Evidence: one-story multi-wing flat-roof hollow masonry, buff face brick
vertical scoring, soldier course above concrete foundation, limestone-
framed horizontal window bands 5'5" tall with RED brick infill between
deeply recessed windows surrounding much of original, deep overhanging
eave projecting 2'6", light yellow-beige fascia/trim, chestnut curtain-wall
main entrance 18x8ft in NE end of administrative wing, first floor elevated
~3ft, walls 13-15ft. Five wings round central core: administrative
41x79ft NE, surgical 48x84ft NW (detached downward-sloping roof over NW
operating-room end, symmetrical NW end), pediatric 44x80ft SE, maternity
44x110ft + nursing 44x129ft SW rear wings round courtyard; c.1987 ER
Addition north corner (buff brick, flat roof NO eave, slightly taller,
soldier/rowlock stringcourse, NW canopy on square brick columns over ramp
to recessed curtain-wall entrance, red-brick band without windows, NE
service bays) and Rooms Addition courtyard (25x45ft, symmetrical SW
elevation bisected by 14x6ft mechanical projection with louver, window
bands flanking, overhanging eave).
FOOTPRINT: Overture 21-pt polygon fits text wing dimensions closely in
rotated grid (u=NE 64deg, v=SE); decomposed into wing boxes below.
Principal facade = NE admin end (curtain-wall entrance, S.13th/Crawford).
Heights: eave 5.35 (walls 13-15ft + elevated floor), fascia/roof 5.78
(Overture), ER 5.95 (slightly taller per text). Material palette limit:
'roof' color = red-brick band infill, roof slabs use dark accent as membrane - flagged.
Local: u NE, v SE. Wing boxes (u0,u1,v0,v1) from footprint uv analysis.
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
 {'gersId':'1253d52d-36fb-4554-bb75-b67b6b28dbf4','version':2,
  'outline':[[-110.5693692,45.6495883],[-110.5693874,45.6495945],[-110.5694421,45.649517],[-110.5694883,45.649533],[-110.5695171,45.6494922],[-110.5695939,45.6495187],[-110.5696769,45.6494012],[-110.5694927,45.6493376],[-110.5696787,45.6490742],[-110.5694994,45.6490123],[-110.5693666,45.6492004],[-110.569234,45.6491546],[-110.5694107,45.6489044],[-110.5692318,45.6488426],[-110.5690088,45.6491584],[-110.568793,45.6490839],[-110.5687094,45.6492023],[-110.5689328,45.6492794],[-110.5691432,45.649352],[-110.5690094,45.6495414],[-110.5693253,45.6496505],[-110.5693692,45.6495883]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100002309", "1253d52d-36fb-4554-bb75-b67b6b28dbf4"
A = math.radians(64); EU = (math.cos(A), math.sin(A)); EV = (math.sin(A), -math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
EAVE, ROOF = 5.35, 5.78
# name, u0,u1,v0,v1, height, eave_overhang
WINGS = [
    ("maternity", -33.4, -0.9, -19.8, -4.2, EAVE, 0.76),
    ("nursing",   -41.2, -2.2,   7.3, 22.8, EAVE, 0.76),
    ("rooms",     -10.2,  2.3,  -4.2,  7.3, EAVE, 0.76),
    ("pedcore",    -2.2, 12.4,   4.2, 41.8, EAVE, 0.76),
    ("admin",      12.4, 35.9,  -8.0,  4.4, EAVE, 0.76),
    ("surgical",   -0.9, 13.6, -35.5, -8.0, EAVE, 0.76),
    ("er",         13.6, 35.9, -23.0, -8.0, 5.95, 0.0),
    ("erstep",     13.6, 18.7, -28.8, -23.0, 5.95, 0.0),
]
W = {w[0]: w for w in WINGS}

def seg_of(name, side):
    _, u0, u1, v0, v1, h, ov = W[name]
    return {"NE": (T(u1, v0), T(u1, v1)), "SW": (T(u0, v1), T(u0, v0)),
            "SE": (T(u1, v1), T(u0, v1)), "NW": (T(u0, v0), T(u1, v0))}[side]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    for name, u0, u1, v0, v1, h, ov in WINGS:
        B.c = T((u0+u1)/2, (v0+v1)/2)
        for side in ("NE", "SE", "SW", "NW"):
            seg = seg_of(name, side)
            B.wall(seg[0], seg[1], h, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.85, "trim", 0.05)       # concrete foundation
            B.strip(seg[0], seg[1], 0.85, 1.02, "wall", 0.09)    # soldier course
        if name == "er" or name == "erstep":
            for side in ("NE", "SE", "SW", "NW"):
                seg = seg_of(name, side)
                B.strip(seg[0], seg[1], 4.55, 4.85, "wall", 0.10)  # stringcourse
                B.strip(seg[0], seg[1], 5.68, 5.95, "wall", 0.08)  # soldier roofline
            g.quad("accent", P(T(u0, v0), 5.95), P(T(u1, v0), 5.95),
                   P(T(u1, v1), 5.95), P(T(u0, v1), 5.95), u=8, v=4, normal=[0, 1, 0])
        else:
            # deep overhanging eave: fascia strips + light membrane slab
            eu0, eu1, ev0, ev1 = u0-ov, u1+ov, v0-ov, v1+ov
            for a_, b_ in [(T(eu0, ev0), T(eu1, ev0)), (T(eu1, ev0), T(eu1, ev1)),
                           (T(eu1, ev1), T(eu0, ev1)), (T(eu0, ev1), T(eu0, ev0))]:
                B.wall(a_, b_, ROOF, "trim", EAVE-0.05, 0)
            g.quad("accent", P(T(eu0, ev0), ROOF), P(T(eu1, ev0), ROOF),
                   P(T(eu1, ev1), ROOF), P(T(eu0, ev1), ROOF), u=8, v=4, normal=[0, 1, 0])
    # detached downward-sloping roof over surgical NW end (operating rooms)
    g.quad("accent", P(T(-1.35, -36.0), 5.05), P(T(14.05, -36.0), 5.05),
           P(T(14.05, -23.0), 5.72), P(T(-1.35, -23.0), 5.72), u=6, v=4)

    def band(name, side, t0, t1, nwin, frame="trim"):
        """Limestone-framed window band, red-brick infill, dark recessed windows."""
        _, u0, u1, v0, v1, h, ov = W[name]; B.c = T((u0+u1)/2, (v0+v1)/2)
        seg = seg_of(name, side)
        L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
        tc, length = (t0+t1)/2, (t1-t0)*L
        B.poly(seg[0], seg[1], tc, length, [(-.5, 3.28), (.5, 3.28), (.5, 5.02), (-.5, 5.02)], frame, 0.06)
        B.poly(seg[0], seg[1], tc, length-0.24, [(-.5, 3.40), (.5, 3.40), (.5, 4.90), (-.5, 4.90)], "roof", 0.085)
        for i in range(nwin):
            t = t0 + (i+0.5)*(t1-t0)/nwin
            wdt = min(2.3, length/nwin*0.72)
            B.rect(seg[0], seg[1], t, wdt, 3.52, 4.78, mullions=1)
    # window bands per S7 counts (approx placement along each elevation)
    band("admin", "SE", 0.30, 0.92, 5)          # 40ft band, 5 openings
    band("pedcore", "NE", 0.06, 0.94, 11)       # 105ft band, 11 openings
    band("pedcore", "SE", 0.08, 0.92, 6)        # SE end + turn
    band("pedcore", "NW", 0.55, 0.97, 5)        # rear SW elevation of pediatric (NW face of box end)
    band("maternity", "NW", 0.08, 0.92, 8)      # 84ft, 8 openings
    band("maternity", "SE", 0.10, 0.90, 8)      # courtyard, 8 openings
    band("nursing", "NW", 0.08, 0.92, 9)        # courtyard, 9 openings
    band("nursing", "SE", 0.06, 0.90, 12)       # 12 openings
    band("surgical", "SW", 0.10, 0.85, 6)
    band("surgical", "NE", 0.45, 0.95, 4)       # partly obscured by ER
    band("rooms", "SW", 0.06, 0.40, 2, frame="roof")
    band("rooms", "SW", 0.60, 0.94, 2, frame="roof")
    # ER red-brick band without windows (rowlock frame) on NW elevation
    _, u0, u1, v0, v1, h, ov = W["er"]; B.c = T((u0+u1)/2, (v0+v1)/2)
    seg = seg_of("er", "NW")
    B.poly(seg[0], seg[1], 0.62, 15.0, [(-.5, 3.35), (.5, 3.35), (.5, 4.95), (-.5, 4.95)], "wall", 0.06)
    B.poly(seg[0], seg[1], 0.62, 14.7, [(-.5, 3.47), (.5, 3.47), (.5, 4.83), (-.5, 4.83)], "roof", 0.085)
    # curtain-wall main entrance, NE admin end, NW side: 18ft wide, 6 columns
    _, u0, u1, v0, v1, h, ov = W["admin"]; B.c = T((u0+u1)/2, (v0+v1)/2)
    seg = seg_of("admin", "NE")   # t: v0(NW)->v1(SE)
    B.rect(seg[0], seg[1], 0.30, 5.5, 0.85, 3.35, mullions=5)
    B.door(seg[0], seg[1], 0.30, w=1.8, h0=0.85, h1=2.95, double=True, transom=False)
    B.steps(seg[0], seg[1], 0.30, w=3.2, top=0.85, n=4)
    B.rect(seg[0], seg[1], 0.82, 1.4, 1.6, 3.1, mullions=0)   # isolated window SE end
    # ER NW entrance: recessed curtain wall + canopy on square brick columns + ramp
    _, u0, u1, v0, v1, h, ov = W["er"]; B.c = T((u0+u1)/2, (v0+v1)/2)
    seg = seg_of("er", "NW")      # t: u0(SW)->u1(NE); entrance at SW end
    B.rect(seg[0], seg[1], 0.13, 4.6, 0.85, 3.6, mullions=3)
    B.door(seg[0], seg[1], 0.13, w=1.9, h0=0.85, h1=3.0, double=True, transom=True)
    # canopy slab projecting NW (-v) over ramp, brick columns
    cu0, cu1, cv = u0+0.4, u0+7.6, v0-4.6
    g.quad("trim", P(T(cu0, cv), 4.35), P(T(cu1, cv), 4.35),
           P(T(cu1, v0), 4.35), P(T(cu0, v0), 4.35), u=4, v=2, normal=[0, 1, 0])
    for a_, b_ in [(T(cu0, cv), T(cu1, cv)), (T(cu1, cv), T(cu1, v0)), (T(cu0, v0), T(cu0, cv))]:
        B.wall(a_, b_, 4.35, "trim", 4.02, 0)
    yaw = math.atan2(-EU[1], EU[0])
    for uu in (cu0+0.5, cu1-0.5):
        c = T(uu, cv+0.5); g.box("wall", [c[0], 2.0, -c[1]], [0.55, 4.0, 0.55], yaw=yaw)
    # concrete ramp (sloped quad) + steps to ER entrance
    g.quad("trim", P(T(cu0+0.6, cv-1.2), 0.05), P(T(cu1-0.6, cv-1.2), 0.05),
           P(T(cu1-0.6, v0), 0.85), P(T(cu0+0.6, v0), 0.85), u=3, v=3)
    # ER NE service bays: recessed dark bays + overhead door
    seg = seg_of("er", "NE")
    B.rect(seg[0], seg[1], 0.32, 4.2, 0.3, 3.4, mat="accent", trim=False, mullions=0)
    B.rect(seg[0], seg[1], 0.72, 3.4, 0.3, 3.2, mat="accent", trim=True, mullions=1)
    # Rooms Addition mechanical projection + louver on SW courtyard face
    _, u0, u1, v0, v1, h, ov = W["rooms"]; B.c = T((u0+u1)/2, (v0+v1)/2)
    seg = seg_of("rooms", "SW")
    B.rect(seg[0], seg[1], 0.5, 4.3, 0, 5.35, mat="wall", trim=False, mullions=0)
    B.rect(seg[0], seg[1], 0.5, 1.8, 2.6, 4.4, mat="accent", trim=True, mullions=3)
    # wing-end entrances / stair projections (maternity SW, nursing SE setback,
    # pediatric SE setback, surgical NW symmetrical pair)
    def end_door(name, side, t, w=1.2):
        _, a0, a1, b0, b1, hh, o = W[name]; B.c = T((a0+a1)/2, (b0+b1)/2)
        s = seg_of(name, side)
        B.door(s[0], s[1], t, w=w, h0=0.85, h1=3.0, transom=True)
        B.steps(s[0], s[1], t, w=2.0, top=0.85, n=4)
    end_door("maternity", "SW", 0.35); end_door("maternity", "SW", 0.68)
    end_door("nursing", "SE", 0.93); end_door("pedcore", "SE", 0.93)
    end_door("admin", "SE", 0.08); end_door("nursing", "SW", 0.5, w=2.2)  # plywood-covered opening
    # surgical NW end: symmetrical pair of large former glass-block openings
    _, u0, u1, v0, v1, h, ov = W["surgical"]; B.c = T((u0+u1)/2, (v0+v1)/2)
    seg = seg_of("surgical", "NW")
    for t in (0.28, 0.72):
        B.rect(seg[0], seg[1], t, 2.6, 2.2, 4.6, mullions=2)
    B.door(seg[0], seg[1], 0.5, w=1.2, h0=0.85, h1=3.0, transom=False)
    # rooftop HVAC boxes (text mentions HVAC/exhaust near admin SE)
    for uu, vv in [(22, -2), (4, 26), (-20, -12), (-24, 15)]:
        c = T(uu, vv); g.box("trim", [c[0], ROOF+0.45, -c[1]], [2.2, 0.9, 1.6], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Livingston Memorial Hospital", GERS, B,
      [0.74, 0.62, 0.44, 1], [0.52, 0.26, 0.20, 1], [0.30, 0.34, 0.38, 1], EAVE, 5.95,
      "Manual bespoke TEXT-ONLY (Photos PDF NPS Unknown Asset placeholder). 1955 "
      "five-wing buff-brick hospital + c.1987 ER/Rooms additions on Overture footprint "
      "wing boxes; limestone window bands with red-brick infill (roof material color), "
      "deep 0.76m eaves, curtain-wall NE main entrance, ER canopy/ramp, surgical "
      "sloping end roof. Eave 5.35/roof 5.78 Overture/ER 5.95. No generator, "
      "no photo textures.", texture="brick")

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
        _repo / "models/montana/by-gers/1253d52d-36fb-4554-bb75-b67b6b28dbf4/model.gltf",
        _here.parent / "models-by-gers/1253d52d-36fb-4554-bb75-b67b6b28dbf4.gltf",
        _repo / "public/models/montana/100002309.gltf",
        _here / "model.gltf",
        _here / "100002309.gltf",
        _here / "1253d52d-36fb-4554-bb75-b67b6b28dbf4.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 100002309 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 100002309 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
