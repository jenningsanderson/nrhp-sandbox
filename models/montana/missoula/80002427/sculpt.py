#!/usr/bin/env python3
"""MANUAL bespoke: Gibson, A. J., House (80002427), 402 S. 2nd St, Missoula.
Ca.1889 Queen Anne reworked 1913 by owner/architect A. J. Gibson into
1.5-story prairie bungalow. Read nomination S7 + Photos PDF p.1 front,
p.3 east side, p.5 west side, p.7 front (B/W); captions pp.2,4,6,8.
Evidence: wood frame, white beveled siding, fieldstone foundation, wood
shingle roof stained antique green. Gibson added front rooms, three gables,
new exterior river-cobble chimney, porch stretching complete front width.
Overhanging front gable four windows, western gable two windows, both
stuccoed with exposed structural members; eastern gable over polygonal bay
two large windows + smaller side windows; shed dormer with two windows next
to river-cobble chimney on eastern side. Porch base + four supporting columns
river cobble capped with cut stone slabs; part of front porch enclosed as a
room (photo: west/left part, big window); back (northwest) porch given
another story, enclosed as sunroom; polygonal bay on eastern face retained.
Photo front: steep stucco front gable with exposed rafter tails, grouped
4 windows, cobble balustrade + gate piers, door centre, cobble chimney right
(east) of gable. East photo: bay with tall windows, shed dormer 2 windows,
tall cobble chimney, enclosed porch. West photo: enclosed sunroom with band
of windows on stone base, small brick chimney at rear roof.
Footprint: ML rectangle 7.1x9.8m, provisional/low confidence - treated as
main block only; porch, east bay and NW sunroom extend beyond it to about
10.6m wide x 12.3m deep (photo proportion), flagged. Front = south inferred
from text (back porch NW corner, bay east face, dormer/chimney east).
Heights: Overture eave 4.67/total 7.75m broadly consistent; model eave
3.9m (front-gable eave), gable peak 7.75m, cobble chimney 8.3m.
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
 {'gersId':'47c20818-b591-4e51-9605-8ea409d86725','version':4,
  'outline':[[-114.0284875,46.859885],[-114.0283963,46.8598859],[-114.0283983,46.8599739],[-114.0284894,46.859973],[-114.0284875,46.859885]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "80002427", "47c20818-b591-4e51-9605-8ea409d86725"
EAVE, PEAK = 3.55, 7.3

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    X0, X1, Y0, Y1 = -3.55, 3.55, -4.9, 4.9   # main block = ML footprint
    faces = {"south": ([X0, Y0], [X1, Y0]), "east": ([X1, Y0], [X1, Y1]),
             "north": ([X1, Y1], [X0, Y1]), "west": ([X0, Y1], [X0, Y0])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.55, "accent", 0.07)   # fieldstone foundation
    # main roof: ridge N-S, antique-green shingles, wide overhang
    B.gable(X0, X1, Y0, Y1, EAVE, PEAK, axis="y", mat="roof", over=0.55, gable_mat="wall")
    # ---- front cross-gable block (added front rooms) ----
    FX0, FX1, FY0 = -2.7, 2.7, -5.9
    for seg in (([FX0, FY0], [FX1, FY0]), ([FX1, FY0], [FX1, -1.0]), ([FX0, -1.0], [FX0, FY0])):
        B.wall(seg[0], seg[1], 3.9, "wall")
    B.gable(FX0, FX1, FY0, 0.6, 3.9, 7.75, axis="y", mat="roof", over=0.5, gable_mat="wall")
    front = ([FX0, FY0], [FX1, FY0])
    # four grouped gable windows + exposed rafter tails under overhang
    for i, x in enumerate((-1.35, -0.45, 0.45, 1.35)):
        B.rect(front[0], front[1], (x - FX0) / (FX1 - FX0), 0.72, 4.75, 6.05, mullions=0)
    for i in range(9):
        x = FX0 - 0.3 + i * 0.72
        B.box("trim", x - 0.06, x + 0.06, FY0 - 0.62, FY0 - 0.05, 3.78, 3.94)
    # ground front wall behind porch: door centre-right, window right
    B.door(front[0], front[1], 0.58, w=1.05, h0=0.45, h1=2.85, transom=True)
    B.rect(front[0], front[1], 0.86, 1.15, 1.25, 2.75, mullions=1)
    # ---- east polygonal bay + east gable ----
    bay = [([X1, -1.7], [4.35, -1.15]), ([4.35, -1.15], [4.55, 0.0]),
           ([4.55, 0.0], [4.35, 1.15]), ([4.35, 1.15], [X1, 1.7])]
    for seg in bay:
        B.wall(seg[0], seg[1], 3.3, "wall")
        B.strip(seg[0], seg[1], 0, 0.55, "accent", 0.07)
    B.rect(bay[1][0], bay[1][1], 0.5, 0.95, 1.05, 2.85, mullions=0)
    B.rect(bay[2][0], bay[2][1], 0.5, 0.95, 1.05, 2.85, mullions=0)
    B.rect(bay[0][0], bay[0][1], 0.55, 0.8, 1.05, 2.85, mullions=0)
    B.rect(bay[3][0], bay[3][1], 0.45, 0.8, 1.05, 2.85, mullions=0)
    B.gable(0.4, 4.55, -1.85, 1.85, 3.8, 5.95, axis="x", mat="roof", over=0.45, gable_mat="wall")
    egable = ([4.55, -1.85], [4.55, 1.85])
    B.rect(egable[0], egable[1], 0.36, 0.85, 4.35, 5.55, mullions=0)
    B.rect(egable[0], egable[1], 0.64, 0.85, 4.35, 5.55, mullions=0)
    # ---- west gable (two windows) ----
    B.gable(-4.35, -0.4, -1.85, 1.85, 3.8, 5.95, axis="x", mat="roof", over=0.45, gable_mat="wall")
    wgable = ([-4.35, 1.85], [-4.35, -1.85])
    B.rect(wgable[0], wgable[1], 0.38, 0.8, 4.35, 5.5, mullions=0)
    B.rect(wgable[0], wgable[1], 0.62, 0.8, 4.35, 5.5, mullions=0)
    # west wall below gable (sunroom covers north part)
    B.rect(faces["west"][0], faces["west"][1], 0.72, 1.25, 1.2, 2.8, mullions=1)
    # ---- shed dormer east, next to cobble chimney ----
    DX0, DX1, DY0, DY1 = 2.0, 3.95, 2.1, 4.35
    for seg in (([DX1, DY0], [DX1, DY1]), ([DX0, DY1], [DX1, DY1]), ([DX1, DY0], [DX0, DY0])):
        B.wall(seg[0], seg[1], 5.55, "wall", 3.4, 0)
    B.roof_quad("roof", ([DX1 + 0.35, DY0 - 0.25], 5.62), ([DX1 + 0.35, DY1 + 0.25], 5.62),
                ([DX0 - 0.4, DY1 + 0.25], 6.55), ([DX0 - 0.4, DY0 - 0.25], 6.55))
    dorm = ([DX1, DY0], [DX1, DY1])
    B.rect(dorm[0], dorm[1], 0.32, 0.8, 4.15, 5.3, mullions=0)
    B.rect(dorm[0], dorm[1], 0.68, 0.8, 4.15, 5.3, mullions=0)
    # ---- river-cobble chimney, east of front gable ----
    B.box("accent", 3.35, 4.15, -3.5, -2.6, 0, 8.3)
    B.box("trim", 3.15, 4.3, -3.65, -2.45, 8.12, 8.34)
    # small rear brick chimney (west photo)
    B.box("accent", -1.7, -1.05, 3.6, 4.25, 5.6, 7.9)
    # ---- full-width front porch ----
    PX0, PX1, PY0, PY1 = -5.3, 5.3, -7.15, -4.85
    # low sloped porch roof + side returns
    B.roof_quad("roof", ([PX0 - 0.35, PY0 - 0.3], 3.02), ([PX1 + 0.35, PY0 - 0.3], 3.02),
                ([PX1 + 0.35, PY1], 3.72), ([PX0 - 0.35, PY1], 3.72))
    # cobble balustrade front (gap at centre steps) + cut-stone cap
    for xa, xb in [(PX0, -0.95), (1.75, PX1)]:
        B.box("accent", xa, xb, PY0, PY0 + 0.42, 0, 0.92)
        B.box("trim", xa - 0.05, xb + 0.05, PY0 - 0.05, PY0 + 0.47, 0.92, 1.04)
    for ya, yb, xx in [(PY0, PY1, PX0), (PY0, PY1, PX1)]:   # side balustrades
        B.box("accent", xx - 0.21, xx + 0.21, ya, yb, 0, 0.92)
    # four cobble columns with stone caps
    for x in (-5.05, -1.75, 1.95, 5.05):
        B.box("accent", x - 0.27, x + 0.27, PY0 + 0.0, PY0 + 0.55, 0, 3.05)
        B.box("trim", x - 0.36, x + 0.36, PY0 - 0.08, PY0 + 0.63, 2.92, 3.08)
    # enclosed west part of porch: white room, big front window
    enc_f = ([PX0, PY0 + 0.42], [-1.95, PY0 + 0.42])
    B.wall(enc_f[0], enc_f[1], 3.05, "wall", 0.92, 0)
    B.rect(enc_f[0], enc_f[1], 0.5, 2.15, 1.25, 2.7, mullions=1)
    enc_w = ([PX0, PY1], [PX0, PY0 + 0.42])
    B.wall(enc_w[0], enc_w[1], 3.05, "wall", 0.92, 0)
    B.rect(enc_w[0], enc_w[1], 0.5, 1.3, 1.25, 2.7, mullions=1)
    # steps + cobble gate piers
    B.steps(([PX0, PY0], [PX1, PY0]), ([PX0, PY0], [PX1, PY0])[1], 0.54, w=1.9, top=0.45, n=3) \
        if False else None
    for i in range(3):
        hh = 0.45 * (3 - i) / 3
        B.box("trim", -0.55, 1.35, PY0 - 0.35 - i * 0.34, PY0 - 0.02 - i * 0.34, 0, hh)
    for x in (-1.05, 1.85):
        B.box("accent", x - 0.3, x + 0.3, PY0 - 1.15, PY0 - 0.6, 0, 1.15)
        B.box("trim", x - 0.38, x + 0.38, PY0 - 1.23, PY0 - 0.52, 1.15, 1.28)
    # ---- NW back-porch sunroom, two stories enclosed ----
    SX0, SX1, SY0, SY1 = -5.05, -3.5, 2.6, 5.25
    for seg in (([SX0, SY1], [SX0, SY0]), ([SX1, SY1], [SX0, SY1]), ([SX0, SY0], [SX1, SY0])):
        B.wall(seg[0], seg[1], 5.5, "wall")
        B.strip(seg[0], seg[1], 0, 0.75, "accent", 0.07)
    B.box("roof", SX0 - 0.25, SX1 + 0.1, SY0 - 0.2, SY1 + 0.25, 5.5, 5.78)
    sun_w = ([SX0, SY1], [SX0, SY0])
    for t in (0.25, 0.55, 0.82):
        B.rect(sun_w[0], sun_w[1], t, 0.95, 1.15, 2.75, mullions=0)
        B.rect(sun_w[0], sun_w[1], t, 0.95, 3.7, 5.05, mullions=0)
    sun_n = ([SX1, SY1], [SX0, SY1])
    B.rect(sun_n[0], sun_n[1], 0.5, 1.1, 1.15, 2.75, mullions=1)
    B.rect(sun_n[0], sun_n[1], 0.5, 1.1, 3.7, 5.05, mullions=1)
    # ---- remaining windows: east (south of bay), north ----
    B.rect(faces["east"][0], faces["east"][1], 0.16, 1.15, 1.2, 2.8, mullions=1)
    B.rect(faces["east"][0], faces["east"][1], 0.9, 1.15, 1.2, 2.8, mullions=1)
    for t in (0.3, 0.7):
        B.rect(faces["north"][0], faces["north"][1], t, 1.2, 1.2, 2.8, mullions=1)
    B.door(faces["north"][0], faces["north"][1], 0.5, w=1.0, h0=0.4, h1=2.7, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Gibson, A. J., House", GERS, B,
        [0.97, 0.95, 0.90, 1], [0.24, 0.37, 0.29, 1], [0.34, 0.28, 0.23, 1],
        3.9, 8.34,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. 1.5-story prairie bungalow: white beveled siding, antique-green shingle roofs, steep stucco front gable w/ 4 grouped windows + rafter tails, east/west stucco gables, polygonal east bay, shed dormer by tall river-cobble chimney, full-width cobble porch (balustrade, 4 cobble columns, enclosed west room, gate piers), NW 2-story enclosed sunroom. ML footprint 7.1x9.8m treated as main block only, porch/bay/sunroom extend beyond (flagged); front south inferred from text. Eave 3.9m, peak 7.75m, chimney 8.34m. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/47c20818-b591-4e51-9605-8ea409d86725/model.gltf",
        _here.parent / "models-by-gers/47c20818-b591-4e51-9605-8ea409d86725.gltf",
        _repo / "public/models/montana/80002427.gltf",
        _here / "model.gltf",
        _here / "80002427.gltf",
        _here / "47c20818-b591-4e51-9605-8ea409d86725.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 80002427 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 80002427 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
