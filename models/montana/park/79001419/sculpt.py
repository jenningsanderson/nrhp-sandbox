#!/usr/bin/env python3
"""MANUAL bespoke: Trowbridge Dairy house (79001419), 207 S M St, Livingston.
Read description + Photos p.1 house side elevation looking south (caption
p.2), p.3 barns looking southeast (caption p.4). Evidence: property four
structures; house on west facing South M Street, 1-story wood frame, three
rectangular gable-roofed sections diminishing in size/height toward back,
white clapboard boxed corners, stained glass panel over front window
sheltered by centered shed porch on four turned posts; outbuildings east:
two small 2-story barns + long low shed, drop siding/horizontal boards,
shingled gables, southern barn two dormers. Photo p.1 (looking south):
largest section right/west, middle gable exposed centre, smallest left/east,
shed porch recessed on north side between front/middle sections w/ door+
tall windows, two brick chimneys, shingle roofs, tall narrow windows on
north wall (2 on front section), fence/garden foreground.
Model = matched house only; barns/shed east NOT in footprint, flagged.
Footprint rectangle 16.2x9.1m: no section offsets - model sections aligned
to SE wall, north walls stepping south (diminishing width) creating porch
recess; footprintMismatch flagged. Overture height 2.63 / total 4.82 in
manifest vs photo ridge ~5.6 front - flagged, photo proportion used.
Local: u front(SW short edge pts0-1) -> back(NE) along SE edge pts1->2,
v SE wall -> NW wall. Front facade = SW short edge (S M St frontage).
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
 {'gersId':'70df7e7f-5b1a-4262-a4de-dcb1feaae771','version':2,
  'outline':[[-110.546016,45.667058],[-110.545949,45.66699],[-110.545777,45.667071],[-110.545844,45.66714],[-110.546016,45.667058]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79001419", "70df7e7f-5b1a-4262-a4de-dcb1feaae771"

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    O = pts[1]  # SE-front corner
    U = [pts[2][0]-O[0], pts[2][1]-O[1]]; LU = math.hypot(*U); U = [c/LU for c in U]  # to back NE
    V = [pts[0][0]-O[0], pts[0][1]-O[1]]; LV = math.hypot(*V); V = [c/LV for c in V]  # to NW
    def T(u, v): return [O[0]+u*U[0]+v*V[0], O[1]+u*U[1]+v*V[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    # sections: (u0,u1,width,eave,ridge) front largest -> back smallest
    secs = [(0.0, 6.6, LV, 3.35, 5.55), (6.6, 11.4, 7.5, 3.05, 4.85), (11.4, LU, 6.1, 2.75, 4.15)]
    for idx, (u0, u1, w, eave, ridge) in enumerate(secs):
        # walls: SE side, NW side, front/back gable walls (exposed step walls)
        for seg in [S(u0, 0, u1, 0), S(u1, w, u0, w), S(u0, w, u0, 0), S(u1, 0, u1, w)]:
            B.wall(seg[0], seg[1], eave, "wall")
            B.strip(seg[0], seg[1], 0, 0.32, "trim", 0.05)  # foundation/skirt
        # gable triangles front+back (ridge along u at v=w/2)
        for u in (u0, u1):
            g.triangle("wall", P(T(u, 0), eave), P(T(u, w), eave), P(T(u, w/2), ridge))
        # shingle roof slopes w/ overhang
        ov = 0.32
        B.roof_quad("roof", (T(u0-ov, -ov), eave-0.08), (T(u1+ov, -ov), eave-0.08),
                    (T(u1+ov, w/2), ridge), (T(u0-ov, w/2), ridge))
        B.roof_quad("roof", (T(u1+ov, w+ov), eave-0.08), (T(u0-ov, w+ov), eave-0.08),
                    (T(u0-ov, w/2), ridge), (T(u1+ov, w/2), ridge))
        # boxed corner boards
        for (cu, cv) in [(u0, 0), (u0, w), (u1, 0), (u1, w)]:
            c = T(cu, cv); yaw = math.atan2(-U[1], U[0])
            g.box("trim", [c[0], eave/2, -c[1]], [0.16, eave, 0.16], yaw=yaw)
    # front (SW) gable facade: centred door + window, stained-glass panel above window
    front = S(0, LV, 0, 0)
    B.door(front[0], front[1], 0.50, w=1.05, h0=0.32, h1=2.45, transom=False)
    B.rect(front[0], front[1], 0.22, 1.05, 0.95, 2.45, mullions=0)
    B.rect(front[0], front[1], 0.78, 1.05, 0.95, 2.45, mullions=0)
    B.rect(front[0], front[1], 0.50, 0.75, 3.75, 4.45, mat="accent", mullions=1)  # gable window
    B.steps(front[0], front[1], 0.50, w=1.7, top=0.32, n=2)
    # north (NW) side as photographed: front section 2 tall windows
    nw0 = S(6.6, LV, 0, LV)
    for t in (0.28, 0.62):
        B.rect(nw0[0], nw0[1], t, 0.80, 0.80, 2.68, mullions=0)
        B.rect(nw0[0], nw0[1], t, 0.95, 1.72, 1.80, mat="trim", trim=False, mullions=0)
    # shed porch in recess north of middle section, against front section east
    # gable step wall: porch roof from u=6.6 wall sloping north, 4 turned posts
    # porch deck along middle section north wall u 6.8..11.2, v 7.5..9.0
    deck_c = T(9.0, 8.25); yaw = math.atan2(-U[1], U[0])
    g.box("trim", [deck_c[0], 0.16, -deck_c[1]], [4.6, 0.32, 1.6], yaw=yaw)
    # shed roof slab sloping down northward
    B.roof_quad("roof", (T(6.7, 9.15), 2.62), (T(11.3, 9.15), 2.62),
                (T(11.3, 7.35), 3.12), (T(6.7, 7.35), 3.12))
    for u in (6.95, 8.35, 9.75, 11.05):  # four turned posts (slim columns w/ collars)
        p = T(u, 8.95); B.column(p[0], p[1], 0.32, 2.62, r=0.095, mat="trim")
        g.box("trim", [p[0], 1.45, -p[1]], [0.22, 0.12, 0.22], yaw=yaw)
    # door + tall windows under porch on middle north wall; stained glass over front window
    nw1 = S(11.4, 7.5, 6.6, 7.5)
    B.door(nw1[0], nw1[1], 0.30, w=1.0, h0=0.32, h1=2.42, transom=False)
    B.rect(nw1[0], nw1[1], 0.62, 1.15, 0.95, 2.50, mullions=0)
    B.rect(nw1[0], nw1[1], 0.62, 1.15, 2.52, 2.86, mat="accent", trim=True, mullions=2)  # stained glass panel
    B.rect(nw1[0], nw1[1], 0.88, 0.85, 0.95, 2.50, mullions=0)
    # middle + rear north windows, rear gable window
    nw2 = S(LU, 6.1, 11.4, 6.1)
    for t in (0.30, 0.70):
        B.rect(nw2[0], nw2[1], t, 0.90, 0.90, 2.30, mullions=0)
    back = S(LU, 0, LU, 6.1)
    B.rect(back[0], back[1], 0.50, 0.95, 0.90, 2.30, mullions=0)
    B.door(back[0], back[1], 0.20, w=0.95, h0=0.10, h1=2.20, transom=False)
    # SE side windows (unseen, inferred regular) + doors
    for (u0, u1, w, eave, ridge) in secs:
        se = S(u0, 0, u1, 0)
        for t in (0.30, 0.70):
            B.rect(se[0], se[1], t, 0.95, 0.95, min(2.50, eave-0.55), mullions=0)
    # two brick chimneys on front + middle ridges (photo)
    for (u, w, ridge) in [(2.2, LV, 5.55), (8.6, 7.5, 4.85)]:
        c = T(u, w/2)
        g.box("roof", [c[0], ridge+0.35, -c[1]], [0.62, 1.7, 0.62], yaw=yaw)  # brick chimney (roof-brown)
        g.box("trim", [c[0], ridge+1.22, -c[1]], [0.78, 0.14, 0.78], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Trowbridge Dairy", GERS, B,
        [1.0, 0.99, 0.95, 1], [0.50, 0.45, 0.40, 1], [0.20, 0.24, 0.28, 1], 3.35, 6.85,
        "Manual bespoke from description+Photos p.1 house side looking south, p.3 barns. House only: three diminishing gable sections white clapboard, shingle roofs, shed porch 4 turned posts in north recess, stained-glass panel, 2 brick chimneys (ridge 5.55m front, chimney top 6.85m; Overture 2.63/4.82 rejected by photo proportion, flagged). Barns/shed east not in footprint, not modeled. Footprint rectangle lacks section offsets, flagged. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/70df7e7f-5b1a-4262-a4de-dcb1feaae771/model.gltf",
        _here.parent / "models-by-gers/70df7e7f-5b1a-4262-a4de-dcb1feaae771.gltf",
        _repo / "public/models/montana/79001419.gltf",
        _here / "model.gltf",
        _here / "79001419.gltf",
        _here / "70df7e7f-5b1a-4262-a4de-dcb1feaae771.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001419 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001419 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
