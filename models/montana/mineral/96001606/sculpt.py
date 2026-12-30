#!/usr/bin/env python3
"""MANUAL bespoke: Wilson House (96001606), Alberton, 114 Adams St, 1914.
Read nomination Section 7 + Photos p.1 viewed (p.2 caption is NPS BAD PAGE
placeholder). Evidence: 1.5-story Craftsman, square massing, gable roof
paralleling street, recessed corner porch SW corner w/ square corner post
+ solid apron, central hipped dormer (wide, paired 1/1 windows in dormer,
single 1/1 first floor), moderately pitched roof braced projecting eaves,
asphalt shingles, single interior brick chimney, wood-frame clapboard,
concrete foundation; noncontributing new 2-bay garage (photo left, detached,
NOT modeled) + satellite dish east (not modeled).
Photo p.1 (from SW): front (south) slope w/ wide hipped dormer right of
centre, porch recess left-centre w/ apron + steps + door/window in recess,
single window east front, west gable end w/ braced eaves + windows +
basement window, light clapboard.
FOOTPRINT FLAG: OSM polygon 10.8m E-W x 18.6m N-S with NE projection -
far deeper than 'square massing' nomination house; north portions are not
described (garage is detached west in photo). Model: main house on south
10.8x9.8m of footprint, lower rear ell + NE wing as plain later additions
filling footprint, flagged. Principal facade SOUTH (porch SW corner).
Heights: eave 3.7m / ridge 6.6m (manifest total 6.98 kept; Overture ML
4.72 is eave-ish reading). Dormer top ~6.3m.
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
 {'gersId':'067a5879-72c6-4f30-9614-d8a964930f6b','version':2,
  'outline':[[-114.4722475,47.0012974],[-114.4722459,47.0012069],[-114.4721058,47.001208],[-114.4721087,47.0013751],[-114.4721764,47.0013745],[-114.4721756,47.001331],[-114.4722051,47.0013308],[-114.4722045,47.0012977],[-114.4722475,47.0012974]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "96001606", "067a5879-72c6-4f30-9614-d8a964930f6b"
EAVE, RIDGE = 3.7, 6.6
X0, X1 = -6.05, 4.7
YS, YN = -7.96, 1.8          # main house south/north walls

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (-0.7, -3.0)
    # main walls; SW recessed porch: opening x X0..-2.8 on south, recess back y=-5.7
    segs = {
        "south": ([-2.8, YS], [X1, YS]),
        "porch_back": ([X0, -5.7], [-2.8, -5.7]),
        "porch_east": ([-2.8, -5.7], [-2.8, YS]),
        "east": ([X1, YS], [X1, YN]),
        "north": ([X1, YN], [X0, YN]),
        "west": ([X0, YN], [X0, -5.7]),
        "porch_west_back": ([X0, -5.7], [X0, YS]),  # placeholder replaced below
    }
    # west wall actually runs to YS but porch opens west too: split
    segs["west"] = ([X0, YN], [X0, -5.7])
    del segs["porch_west_back"]
    for name, (a, bb) in segs.items():
        B.wall(a, bb, 0.55, "trim", 0, 0.05)          # concrete foundation
        B.wall(a, bb, EAVE, "wall", 0.4, 0)           # clapboard
    # gable roof ridge E-W paralleling street, projecting eaves
    B.gable(X0, X1, YS, YN, EAVE, RIDGE, axis="x", mat="roof", over=0.65, gable_mat="wall")
    # eave brackets (braced projecting eaves) front + rear
    for yy in (YS - 0.35, YN + 0.35):
        for i in range(8):
            x = X0 + 0.7 + i * (X1 - X0 - 1.4) / 7
            g.box("trim", [x, EAVE - 0.3, -yy], [0.13, 0.55, 0.13])
    # wide hipped dormer, front slope, centre-east (photo), paired windows
    dcx, dhw, dfy = 0.9, 2.05, -7.05
    front = ([dcx - dhw, dfy], [dcx + dhw, dfy])
    B.wall(front[0], front[1], 5.9, "wall", 3.85, 0)
    for t in (0.32, 0.68):
        B.rect(front[0], front[1], t, 1.1, 4.55, 5.72, mullions=0)
    for sx in (-1, 1):  # cheeks
        B.roof_quad("wall", ([dcx + sx * dhw, dfy], 3.85), ([dcx + sx * dhw, -4.1], 5.55),
                    ([dcx + sx * dhw, -4.1], 5.9), ([dcx + sx * dhw, dfy], 5.9))
    B.hip(dcx - dhw, dcx + dhw, dfy, -3.9, 5.9, 6.75, 1.25, over=0.3)  # hipped dormer roof
    # recessed SW porch: solid apron south+west, square corner post, steps,
    # door + window in recess back wall, porch ceiling under main eave
    B.box("wall", X0, -2.8, YS, YS + 0.16, 0.5, 1.45)        # south apron
    B.box("wall", X0, X0 + 0.16, YS, -5.7, 0.5, 1.45)        # west apron
    B.box("trim", X0 - 0.05, -2.75, YS - 0.05, YS + 0.22, 1.45, 1.56)  # apron cap
    B.column(X0 + 0.28, YS + 0.28, 1.45, EAVE, r=0.14, square=True)    # square corner post
    B.column(-2.95, YS + 0.28, 0.5, EAVE, r=0.13, square=True)
    B.box("trim", X0, -2.8, YS, -5.7, 0.35, 0.52)            # porch floor
    pb = segs["porch_back"]
    B.door(pb[0], pb[1], 0.68, w=0.98, h0=0.52, h1=2.62, transom=False)
    B.rect(pb[0], pb[1], 0.28, 0.9, 1.05, 2.55, mullions=0)
    B.steps([X0, YS], [-2.8, YS], 0.68, w=1.5, top=0.52, n=3)
    # front single window east; west gable end windows + basement; east end
    B.rect(segs["south"][0], segs["south"][1], 0.82, 0.95, 1.05, 2.6, mullions=0)
    B.rect(segs["south"][0], segs["south"][1], 0.38, 0.95, 1.05, 2.6, mullions=0)
    w = segs["west"]
    for t in (0.3, 0.68):
        B.rect(w[0], w[1], t, 0.9, 1.05, 2.55, mullions=0)
    B.rect(w[0], w[1], 0.5, 0.8, 0.12, 0.5, mullions=0)       # basement window
    B.rect(w[0], w[1], 0.5, 0.65, 4.6, 5.5, mullions=0)      # attic (on gable, approx plane)
    e = segs["east"]
    for t in (0.3, 0.7):
        B.rect(e[0], e[1], t, 0.9, 1.05, 2.55, mullions=0)
    B.rect(e[0], e[1], 0.5, 0.65, 4.6, 5.5, mullions=0)
    # interior brick chimney near ridge, east of centre
    B.chimney(2.6, -2.6, 5.6, 7.65, w=0.72, mat="trim")
    # --- rear additions filling footprint north (not in nomination, flagged):
    # lower rear ell full width y YN..5.75, then NE wing x -0.66..4.48 y 5.75..10.63
    B.c = (-0.7, 3.5)
    ell = [([X0, YN], [X0, 5.75]), ([X0, 5.75], [-0.66, 5.75]),
           ([4.48, 5.75], [X1, YN])]
    # east side of ell is x=X1 approx (footprint 4.7->4.48)
    ell[2] = ([X1, YN], [4.48, 5.75])
    for a, bb in ell:
        B.wall(a, bb, 3.1, "wall", 0.3, 0)
        B.strip(a, bb, 0, 0.45, "trim", 0.04)
    B.hip(X0, X1, YN - 0.4, 5.75, 3.1, 4.35, 1.6, over=0.3)
    for a, bb in [ell[0], ell[1]]:
        B.rect(a, bb, 0.5, 0.9, 1.05, 2.45, mullions=0)
    B.c = (1.9, 8.2)
    wing = [([-0.66, 5.75], [-0.66, 10.56]), ([-0.66, 10.56], [4.48, 10.63]),
            ([4.48, 10.63], [4.48, 5.75])]
    for a, bb in wing:
        B.wall(a, bb, 2.95, "wall", 0.3, 0)
        B.strip(a, bb, 0, 0.45, "trim", 0.04)
    B.gable(-0.66, 4.48, 5.75, 10.63, 2.95, 4.5, axis="y", mat="roof", over=0.35, gable_mat="wall")
    B.rect(wing[1][0], wing[1][1], 0.5, 0.95, 1.05, 2.4, mullions=0)
    B.rect(wing[2][0], wing[2][1], 0.5, 0.95, 1.05, 2.4, mullions=0)
    B.door(wing[0][0], wing[0][1], 0.5, w=0.95, h0=0.4, h1=2.45, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Wilson House", GERS, B,
        [0.93, 0.91, 0.85, 1], [0.40, 0.38, 0.36, 1], [0.17, 0.21, 0.20, 1],
        EAVE, 7.65,
        "Manual bespoke from S7 + Photos p.1 viewed (p.2 BAD PAGE). 1.5-story Craftsman clapboard, "
        "side-gable roof paralleling street w/ braced projecting eaves, wide hipped dormer paired "
        "windows, recessed SW corner porch square post + solid apron, interior brick chimney. "
        "Eave 3.7m/ridge 6.6m/chimney 7.65m. FOOTPRINT FLAG: OSM polygon 18.6m deep w/ NE "
        "projection vs square-massed nomination house; main house modeled on south portion, north "
        "ell/wing as plain later additions. Detached garage + dish not modeled. No generator, "
        "no photo textures.",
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
        _repo / "models/montana/by-gers/067a5879-72c6-4f30-9614-d8a964930f6b/model.gltf",
        _here.parent / "models-by-gers/067a5879-72c6-4f30-9614-d8a964930f6b.gltf",
        _repo / "public/models/montana/96001606.gltf",
        _here / "model.gltf",
        _here / "96001606.gltf",
        _here / "067a5879-72c6-4f30-9614-d8a964930f6b.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 96001606 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 96001606 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
