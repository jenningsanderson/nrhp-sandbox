#!/usr/bin/env python3
"""MANUAL bespoke: Lincoln School (97000500), 1914, Ole Bakke, 1209 Lolo St.
S7+Photos pp.1,3,5,7,9,11,13 viewed (captions: front faces north, east side,
SW corner, south side): 1.5-story five-room brick+stone Arts&Crafts school;
half-basement coursed rubble stone w/ water table intersecting basement
windows at semicircular arch base; battered stone entrance base; pitched-
gable asphalt roof w/ intersecting pitched-gable dormer + hipped cupola at
intersection; exposed rafters, wood brackets at gable ends, decorative end
rafters; stucco gable ends; main story common-bond yellow-brown brick, darker
reddish-brown brick arches/sills/entrance/decorative front panel; arched
front entrance w/ pitched-gable roof, exposed rafters/brackets, wood doors
w/ light above + windows either side; 6/6 upper, 3/3 lower windows; wood
exit stair upper floor at back. Photos: entrance west-of-center on north
front, long blank-panel wall east, 5 tall windows east gable end, south
cross-gable w/ tall windows + chimney + exit stair + lean-to.
Footprint 28.6x14.3m stepped polygon used as-is. Eave 5.6m ~Overture 5.45;
ridge 8.9, cupola 10.6 by photo proportion - Overture total 12.47 rejected.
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
 {'gersId':'ab9775ea-e62b-427b-a6da-7f36f1e5b736','version':2,
  'outline':[[-113.9669378,46.8845052],[-113.966998,46.8845052],[-113.9669982,46.8844077],[-113.9669051,46.8844076],[-113.9669051,46.884387],[-113.966725,46.8843868],[-113.966725,46.8843997],[-113.966622,46.8843996],[-113.9666218,46.8844995],[-113.9667087,46.8844995],[-113.9667087,46.8845158],[-113.9669378,46.884516],[-113.9669378,46.8845052]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "97000500", "ab9775ea-e62b-427b-a6da-7f36f1e5b736"
EAVE, RIDGE = 5.6, 8.9
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # walls on exact footprint polygon; stone half-basement + water table
    for i in range(len(pts)):
        a, bb = pts[i], pts[(i+1) % len(pts)]
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 0, 1.55, "trim", 0.09)                  # rubble stone basement
        B.strip(a, bb, 1.55, 1.72, "trim", 0.16)               # water table
        B.strip(a, bb, EAVE-0.22, EAVE, "wall", 0.14)          # eave band
    # main roof ridge E-W
    B.gable(-14.3, 14.3, -6.4, 6.6, EAVE, RIDGE, axis="x", over=0.55, gable_mat="trim")
    # north cross-gable dormer over entrance (x -9.2..-2.8), stucco gable
    B.gable(-9.2, -2.8, -0.5, 7.0, 5.9, 8.35, axis="y", over=0.45, gable_mat="trim")
    # south cross gable (x 3.8..10.2)
    B.gable(3.8, 10.2, -6.6, 0.5, 5.9, 8.35, axis="y", over=0.45, gable_mat="trim")
    # exposed rafter tails along north/south eaves + gable brackets
    for x in [i*1.35-13.5 for i in range(21)]:
        B.box("trim", x-0.06, x+0.06, 6.45, 7.15, 5.32, 5.48)
        B.box("trim", x-0.06, x+0.06, -7.0, -6.3, 5.32, 5.48)
    for x, y in [(-14.15,5.2),(-14.15,-4.6),(14.15,4.8),(14.15,-5.2),
                 (-8.9,6.9),(-3.1,6.9),(4.1,-6.5),(9.9,-6.5)]:
        B.box("trim", x-0.09, x+0.09, y-0.09, y+0.09, 4.85, 5.55)
    # --- north front (y~7 west/center, y5.2 east) ---
    front_w = [[-9.7,7.0],[7.7,7.0]]; front_e = [[7.7,5.2],[14.3,5.2]]
    def atx(seg, x): return (x-seg[0][0])/(seg[1][0]-seg[0][0])
    # dormer band of 3 windows in north stucco gable (photo p.3)
    for x in (-7.3, -6.0, -4.7):
        B.rect([-9.2,7.45],[-2.8,7.45], (x+9.2)/6.4, 1.05, 6.55, 7.35, mullions=1)
    # entrance: battered stone base cheeks, arched opening, double door, porch gable
    B.box("trim", -7.9, -7.15, 6.9, 8.35, 0, 2.5)
    B.box("trim", -4.85, -4.1, 6.9, 8.35, 0, 2.5)
    B.arch(front_w[0], front_w[1], atx(front_w,-6.0), 2.3, 0.55, 3.85)
    B.door(front_w[0], front_w[1], atx(front_w,-6.0), w=1.7, h0=0.55, h1=3.05,
           double=True, transom=True)
    for x in (-8.55, -3.45):                                   # windows either side of doors
        B.rect(front_w[0], front_w[1], atx(front_w,x), 0.8, 1.5, 3.2, mullions=0)
    # porch gable roof projecting north, brackets, blank name frieze (no lettering)
    B.gable(-8.8, -3.2, 6.8, 8.9, 3.95, 5.35, axis="y", over=0.35, gable_mat="trim")
    g.triangle("trim", P([-9.2,7.42],5.95), P([-2.8,7.42],5.95), P([-6.0,7.42],8.32))
    B.box("trim", -9.3, -2.7, 7.28, 7.42, 5.78, 5.98)
    B.rect([-8.6,9.1],[-3.4,9.1], 0.5, 3.4, 4.02, 4.32, mat="trim", trim=False, mullions=0)
    for x in (-8.2, -3.8):
        B.box("trim", x-0.08, x+0.08, 8.35, 8.55, 3.15, 3.95)
    B.steps(front_w[0], front_w[1], atx(front_w,-6.0), w=2.6, top=0.55, n=3)
    # front windows west of entrance + decorative brick panel east (blank wall p.1)
    for x in (-12.6, -10.8):
        B.rect([-14.3,5.8],[-9.7,5.8], (x+14.3)/4.6, 0.95, 2.5, 4.35, mullions=1)
    B.rect(front_w[0], front_w[1], atx(front_w,1.5), 8.6, 2.35, 4.85, mat="wall", trim=True, mullions=0)
    B.rect(front_w[0], front_w[1], atx(front_w,-1.2), 0.95, 2.6, 4.4, mullions=1)
    for x in (10.2, 12.6):
        B.rect(front_e[0], front_e[1], atx(front_e,x), 0.95, 2.6, 4.4, mullions=1)
    # basement arched windows north
    for x in (-12.4, -9.9, -1.5, 2.2, 5.6):
        B.arch(front_w[0], front_w[1], atx(front_w,x), 0.85, 0.35, 1.75)
    for x in (10.4, 12.8):
        B.arch(front_e[0], front_e[1], atx(front_e,x), 0.85, 0.35, 1.75)
    # --- east gable end: 5 tall classroom windows (p.1/p.7) ---
    east = [[14.3,-5.9],[14.3,5.2]]
    for y in (-4.2, -2.1, 0, 2.1, 4.0):
        B.rect(east[0], east[1], (y+5.9)/11.1, 1.15, 2.15, 4.95, mullions=1)
    B.rect(east[0], east[1], 0.5, 1.4, 6.3, 7.2, mullions=1)   # gable window
    for y in (-3.4, 0, 3.4):
        B.arch(east[0], east[1], (y+5.9)/11.1, 0.85, 0.35, 1.75)
    # --- west gable end ---
    west = [[-14.3,5.8],[-14.3,-5.0]]
    for y in (-3.6, -1.2, 1.2, 3.6):
        B.rect(west[0], west[1], (5.8-y)/10.8, 1.1, 2.3, 4.8, mullions=1)
    B.rect(west[0], west[1], 0.5, 1.3, 6.3, 7.15, mullions=1)
    # --- south rear: cross-gable tall windows, chimney, exit stair, lean-to ---
    south = [[6.5,-7.3],[-7.2,-7.3]]; south_e = [[14.3,-5.9],[6.5,-5.9]]
    for x in (4.9, 6.3, 7.7, 9.1):
        B.rect([3.8,-7.05],[10.2,-7.05], (x-3.8)/6.4, 1.05, 2.2, 4.95, mullions=1)
    for x in (5.6, 8.4):
        B.arch([3.8,-7.05],[10.2,-7.05], (x-3.8)/6.4, 0.85, 0.35, 1.75)
    B.chimney(7.0, -6.55, 4.5, 9.55, w=0.95)                  # chimney in front of south gable
    for x in (-5.6, -3.2, -0.8, 1.6):
        B.rect(south[0], south[1], (6.5-x)/13.7, 1.0, 2.5, 4.45, mullions=1)
        B.arch(south[0], south[1], (6.5-x)/13.7, 0.85, 0.35, 1.75)
    B.door(south[0], south[1], (6.5-(-6.4))/13.7, w=1.1, h0=0.3, h1=2.7, transom=False)
    for x in (9.2, 12.2):
        B.rect(south_e[0], south_e[1], (14.3-x)/7.8, 1.0, 2.5, 4.45, mullions=1)
    # wood exit stair from upper floor, south side west of cross gable (p.9/p.11)
    B.door(south[0], south[1], (6.5-3.1)/13.7, w=1.15, h0=2.55, h1=4.75, transom=False)
    for i in range(9):
        B.box("accent", 0.4+i*0.34, 0.78+i*0.34, -8.55, -7.55, 0, 2.5-i*0.27)
    B.box("accent", 0.3, 3.6, -8.62, -8.5, 3.15, 3.27)         # stair rail approx
    # lean-to shed over rear door east (p.11)
    g.quad("roof", P([10.6,-7.15],3.15), P([13.6,-7.15],3.15),
           P([13.6,-5.85],3.75), P([10.6,-5.85],3.75), u=3, v=1)
    B.door(south_e[0], south_e[1], (14.3-12.1)/7.8, w=1.1, h0=0.25, h1=2.6, transom=False)
    # hipped cupola at roof intersection over entrance axis
    cx, cy = -6.0, 0.1
    B.box("trim", cx-1.05, cx+1.05, cy-1.05, cy+1.05, 8.55, 9.65)
    for seg in [([cx-1.05,cy+1.05],[cx+1.05,cy+1.05]), ([cx+1.05,cy-1.05],[cx-1.05,cy-1.05]),
                ([cx+1.05,cy+1.05],[cx+1.05,cy-1.05]), ([cx-1.05,cy-1.05],[cx-1.05,cy+1.05])]:
        B.rect(seg[0], seg[1], 0.5, 1.5, 8.85, 9.45, mullions=2)
    B.hip(cx-1.05, cx+1.05, cy-1.05, cy+1.05, 9.65, 10.6, 0.95, over=0.38)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Lincoln School", GERS, B,
      [0.62,0.45,0.28,1], [0.30,0.28,0.26,1], [0.17,0.21,0.25,1], EAVE, 10.6,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13 viewed. North front, stone half-basement/water table, yellow-brown brick, stucco gables, cross-gable dormer + hipped cupola 10.6m, ridge 8.9m, eave 5.6m, arched stone entrance w/ gabled porch, decorative front panel, 5 tall east windows, south cross gable/chimney/exit stair, exposed rafters/brackets. Overture total 12.47m rejected by photo proportion (flagged). No lettering, no generator, no photo textures.",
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
        _repo / "models/montana/by-gers/ab9775ea-e62b-427b-a6da-7f36f1e5b736/model.gltf",
        _here.parent / "models-by-gers/ab9775ea-e62b-427b-a6da-7f36f1e5b736.gltf",
        _repo / "public/models/montana/97000500.gltf",
        _here / "model.gltf",
        _here / "97000500.gltf",
        _here / "ab9775ea-e62b-427b-a6da-7f36f1e5b736.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 97000500 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 97000500 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
