#!/usr/bin/env python3
"""MANUAL bespoke: Northern Pacific Railroad Depot, Missoula (85000644), 1901.
Read Section 7 + Photos PDF pp.1,3,5,7,9 (captions 2,4,6,8,10).
Evidence: long rectangular brick, 3-story center flanked E/W by 1-story
wings; center 6 bays, wings 4 bays each, bays divided by rusticated brick
pilasters w/ sandstone bases; outer four center pilasters carry terra-cotta
urn enclosing NP yin-yang (painted black); flat brick-arch windows, 1/1
double-hung 2nd/3rd; hipped red terra-cotta tile roof on center ending at
galvanized cornice; wings flat built-up roof, high brick parapet capped
terra-cotta tile; wood/metal canopy across front AND back; ends similar to
front; metal fire escape on west end (photo p.9, MISSOULA sign).
Footprint (Overture/OSM): 65.1 x 14.4 m rotated rectangle, long axis NW-SE;
front (south) long face, track (north) long face. 14 bays => 4.65 m/bay,
center 27.9 m, wings 18.6 m each (matches photo p.1 proportions).
Heights by photo proportion: wing parapet 5.2, canopy 3.6, center eave
10.6, hip ridge 12.4. Manifest 9.6 m (overture-floors 3x3.2) is below the
center eave in photos; flagged as height override, not footprint problem.
Local: u NW(+)/SE(-) along long axis, v NE(+) track / SW(-) front.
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
 {'gersId':'344ae000-427e-4ba9-9c09-388bfa8a6d73','version':2,
  'outline':[[-113.9917371,46.8752147],[-113.9914316,46.8750568],[-113.9913173,46.8751601],[-113.9920017,46.8755138],[-113.992116,46.8754105],[-113.9917371,46.8752147]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "85000644", "344ae000-427e-4ba9-9c09-388bfa8a6d73"
# long axis NW, cross axis NE (from footprint corners B,C,D,E)
EU = (-0.801, 0.601); EV = (0.601, 0.801)
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, V = 32.55, 7.2          # half length / half depth
CU = 13.95                 # center half-length (6 bays), wings 4 bays each
WING_H, EAVE, RIDGE, CANOPY = 5.2, 10.6, 12.4, 3.6
BAY = 2*U/14

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    def box(mat, u, v, w, d, h0, h1):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    def slab(mat, u0, v0, u1, v1, h):
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad(mat, P(a, h), P(bb, h), P(c, h), P(d, h), u=8, v=2, normal=[0, 1, 0])
    # --- massing: wings full footprint ends, center block rises between ---
    for sgn in (-1, 1):  # wings
        u0, u1 = (CU, U) if sgn > 0 else (-U, -CU)
        for seg in [S(u0, -V, u1, -V), S(u1, -V, u1, V), S(u1, V, u0, V)]:
            B.wall(seg[0], seg[1], WING_H, "wall")
            B.strip(seg[0], seg[1], 0, 0.6, "trim", 0.06)          # sandstone base
            B.strip(seg[0], seg[1], WING_H-0.35, WING_H, "trim", 0.10)  # terra-cotta parapet cap
        slab("accent", u0, -V+0.3, u1, V-0.3, WING_H-0.45)           # flat built-up roof
    for seg in [S(-CU, -V, CU, -V), S(CU, -V, CU, V), S(CU, V, -CU, V), S(-CU, V, -CU, -V)]:
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.6, "trim", 0.06)
        B.strip(seg[0], seg[1], EAVE-0.45, EAVE, "trim", 0.16)     # galvanized cornice
        B.strip(seg[0], seg[1], 3.95, 4.2, "trim", 0.07)           # floor bands
        B.strip(seg[0], seg[1], 7.55, 7.8, "trim", 0.07)
    # hipped red tile roof over center (ridge along u)
    ov, inset = 0.45, 5.2
    for vv, s in ((-V-ov, -1), (V+ov, 1)):
        B.roof_quad("roof", (T(-CU-ov, vv), EAVE), (T(CU+ov, vv), EAVE),
                    (T(CU+ov-inset, 0), RIDGE), (T(-CU-ov+inset, 0), RIDGE))
    for uu, s in ((-CU-ov, -1), (CU+ov, 1)):
        g.triangle("roof", P(T(uu, -V-ov), EAVE), P(T(uu, V+ov), EAVE), P(T(uu-s*inset, 0), RIDGE))
    box("roof", 0, 0, 2*(CU+ov-inset), 0.35, RIDGE-0.12, RIDGE+0.05)  # ridge cap
    # --- pilasters at every bay division, both long faces; urns on outer 4 center ---
    for vface in (-V, V):
        seg = S(-U, vface, U, vface)
        for i in range(15):
            u = -U + i*BAY; t = i/14
            top = EAVE-0.45 if abs(u) <= CU+0.01 else WING_H-0.35
            B.rect(seg[0], seg[1], t, 0.85, 0.6, top, mat="wall", trim=False, mullions=0)
            B.rect(seg[0], seg[1], t, 1.0, 0, 0.6, mat="trim", trim=False, mullions=0)  # sandstone base
            if abs(abs(u)-CU) < 0.01 or abs(abs(u)-(CU-BAY)) < 0.01:
                # terra-cotta urn + black yin-yang disc on outer four center pilasters
                B.disc(seg[0], seg[1], t, 0.72, 8.95, mat="accent", off=0.16, ring=True)
                box("trim", u, vface + (0.18 if vface > 0 else -0.18), 0.55, 0.3, 9.35, 9.75)
    # --- fenestration, long faces ---
    for vface in (-V, V):
        seg = S(-U, vface, U, vface)
        for i in range(14):
            u = -U + (i+0.5)*BAY; t = (u+U)/(2*U); center = abs(u) < CU
            if center:
                if i in (6, 7):  # central paired doors under canopy
                    B.door(seg[0], seg[1], t, w=1.7, h0=0.15, h1=3.1, double=True, transom=True)
                else:
                    B.rect(seg[0], seg[1], t, 2.3, 1.0, 3.25, mullions=2)
                for du in (-0.62, 0.62):  # paired 1/1 windows 2nd, smaller 3rd
                    tt = (u+du+U)/(2*U)
                    B.rect(seg[0], seg[1], tt, 0.92, 4.65, 6.95, mullions=0)
                    B.rect(seg[0], seg[1], tt, 0.85, 8.35, 9.85, mullions=0)
            else:  # wing bays: large segmental-arch openings (photo p.3)
                B.arch(seg[0], seg[1], t, 2.7, 0.75, 3.9)
    # --- end facades similar to front; west end fire escape + sign (p.9) ---
    for uface, west in ((-U, False), (U, True)):
        seg = S(uface, -V, uface, V)
        for vv in (-3.6, 3.6):
            B.arch(seg[0], seg[1], (vv+V)/(2*V), 2.4, 0.75, 3.9)
        B.rect(seg[0], seg[1], 0.5, 3.4, 4.35, 4.85, mat="trim", trim=False, mullions=0)  # sign band
        for vv in (-5.4, 0, 5.4):
            B.rect(seg[0], seg[1], (vv+V)/(2*V), 0.8, 0.6, WING_H-0.35, mat="wall", trim=False, mullions=0)
    # fire escape on west (u=+U) end: platforms + diagonal stair, accent iron
    box("accent", U+0.55, -2.2, 1.1, 5.6, 4.95, 5.09)
    box("accent", U+1.05, -2.2, 0.07, 5.6, 5.9, 6.0)
    for i in range(10):
        box("accent", U+0.55, 0.4-i*0.55, 0.95, 0.55, 4.7-i*0.47, 4.82-i*0.47)
    # --- canopy across front and back, full length, on slender posts ---
    for s in (-1, 1):
        v0, v1 = s*V, s*(V+2.5)
        slab("accent", -U+0.4, min(v0, v1), U-0.4, max(v0, v1), CANOPY)
        seg = S(-U+0.4, v1, U-0.4, v1)
        B.strip(seg[0], seg[1], CANOPY-0.42, CANOPY+0.05, "trim", 0.02)  # fascia
        for i in range(15):
            u = -U + i*BAY
            c = T(u, s*(V+2.25)); B.column(c[0], c[1], 0, CANOPY-0.1, r=0.09, mat="accent")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Northern Pacific Railroad Depot", GERS, B,
        [0.52, 0.33, 0.26, 1], [0.62, 0.30, 0.20, 1], [0.15, 0.17, 0.20, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. 3-story 6-bay center, "
        "1-story 4-bay wings, rusticated pilasters, urn/yin-yang discs, hipped red "
        "terra-cotta tile center roof (eave 10.6m, ridge 12.4m by photo proportion; "
        "manifest 9.6m overture-floors rejected as below eave), flat wing roofs w/ "
        "parapet cap 5.2m, full-length canopy front+back, west fire escape. "
        "Footprint 65.1x14.4m Overture/OSM used as-is. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/344ae000-427e-4ba9-9c09-388bfa8a6d73/model.gltf",
        _here.parent / "models-by-gers/344ae000-427e-4ba9-9c09-388bfa8a6d73.gltf",
        _repo / "public/models/montana/85000644.gltf",
        _here / "model.gltf",
        _here / "85000644.gltf",
        _here / "344ae000-427e-4ba9-9c09-388bfa8a6d73.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 85000644 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 85000644 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
