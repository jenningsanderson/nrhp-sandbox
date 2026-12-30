#!/usr/bin/env python3
"""MANUAL bespoke: H. D. Rossiter Building (94000138), Sheridan, 1897 Western Commercial.
Read S7 + Photos pp.1,3,5. Evidence: red brick masonry store, large rectangular
mass one story, elaborately pedimented/corbelled cornice, primary facade west,
central recessed entry with large flanking display windows, cast-iron columns
Ionic capitals, panelled wood/tiled kick panels, large double transoms multi-
pane borders, pair heavy wooden glass/panel doors, brick parapet on I-beams
heavily ornamented: towering gable-capped pilasters, central pediment,
corbelled brickwork, dentil courses, handpainted lettering (NOT reproduced -
blank sign panels), solid flat awning added c.1960s on metal rods, north/south
parapet steps down toward rear, south flat masonry plane to street with
pilasters marking roofline steps, peaked caps, sole rear secondary entrance
with transom + brick hood molding, single-story building abuts north, frame
building abuts east rear, 1979 warehouse added at back.
Photos: 3-bay storefront under awning, sign band, dentil/corbel parapet with
4 gable-capped pilasters + central pediment w/ round sign disc (blank), long
south side stepping down east, rear door.
FOOTPRINT FLAG (MAJOR): polygon 49.1x13.7m merges historic store with rear
frame abutment + 1979 warehouse. Modeled historic store only: 13.7 wide x
36m deep from west facade (photo south-side proportion), rear ~13m of polygon
left empty. Heights by photo proportion vs 13.7m facade: storefront 3.6,
sign band to 6.1, parapet 7.5, pediment 8.4. Overture height 3.18m rejected
(that is awning/storefront height only).
Local: u along west facade N->S, v eastward depth."""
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
 {'gersId':'5d01b323-0235-49ae-94a4-2835e9bee1eb','version':4,
  'outline':[[-112.196444,45.455956],[-112.197051,45.45584],[-112.197004,45.455721],[-112.196398,45.455837],[-112.196444,45.455956]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000138", "5d01b323-0235-49ae-94a4-2835e9bee1eb"
EU = (0.270, -0.963); EV = (0.963, 0.270); ORIGIN = (-25.5, 0.2)  # NW corner
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
W, D, PAR = 13.7, 36.0, 7.5
YAW = math.atan2(-EU[1], EU[0])
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    front = (T(0,0), T(W,0)); south = (T(W,0), T(W,D))
    rear = (T(W,D), T(0,D)); north = (T(0,D), T(0,0))
    # main mass: front full parapet height, sides stepping down (3 steps)
    B.wall(front[0], front[1], PAR, "wall", 4.7, 0)  # above storefront (entry recess open below)
    B.wall(T(0,0), T(5.15,0), 4.7, "wall", 0, 0)
    B.wall(T(8.55,0), T(W,0), 4.7, "wall", 0, 0)
    B.wall(rear[0], rear[1], 6.1, "wall", 0, 0)
    for seg_base, name in [(south, "s"), (north, "n")]:
        for i, (v0, v1, h) in enumerate([(0,12,7.5),(12,24,6.85),(24,D,6.1)]):
            u = W if name == "s" else 0
            a, bb = (T(u,v0), T(u,v1)) if name == "s" else (T(u,v1), T(u,v0))
            B.wall(a, bb, h, "wall", 0, 0)
            B.strip(a, bb, h-0.32, h, "wall", 0.20)          # parapet cap/cornice
            B.strip(a, bb, h-0.85, h-0.5, "wall", 0.12)      # corbel course
    # flat roof behind parapet, slight slope steps
    for (v0, v1, h) in [(0,12,7.05),(12,24,6.4),(24,D,5.7)]:
        a,bb,c,d = T(0,v0),T(W,v0),T(W,v1),T(0,v1)
        g.quad("roof", P(a,h),P(bb,h),P(c,h),P(d,h), u=4, v=4, normal=[0,1,0])
    # FRONT parapet ornament: corbel/dentil courses, pilasters, central pediment
    B.strip(front[0], front[1], 6.15, 6.5, "wall", 0.16)
    for i in range(30):
        B.rect(front[0], front[1], (i+0.5)/30, 0.26, 6.55, 6.95, mat="wall", trim=False, mullions=0)
    B.strip(front[0], front[1], 6.95, 7.2, "wall", 0.24)
    B.strip(front[0], front[1], 7.2, PAR, "wall", 0.10)
    def pilaster(u, h, seg=front, wdt=0.95):
        t = u/W
        B.rect(seg[0], seg[1], t, wdt, 3.55, h-0.55, mat="wall", trim=False, mullions=0)
        # gable cap: triangle prism approx via wall triangle + cap box
        c = T(u, -0.18)
        g.box("wall", [c[0], h-0.28, -c[1]], [wdt+0.25, 0.55, 0.55], yaw=YAW)
        a, bb = T(u-wdt/2-0.12, -0.42), T(u+wdt/2+0.12, -0.42)
        g.triangle("wall", P(a,h-0.05), P(bb,h-0.05), P(T(u,-0.42),h+0.62))
    for u in (0.55, 4.65, 9.05, 13.15):
        pilaster(u, 7.95)
    # central pediment between inner pilasters + blank round sign disc
    a, bb = T(4.65,-0.30), T(9.05,-0.30)
    g.triangle("wall", P(a,PAR), P(bb,PAR), P(T(W/2,-0.30),8.45))
    B.strip((T(4.65,0),T(9.05,0)), (T(9.05,0),T(4.65,0)), 0, 0, "wall", 0) if False else None
    B.disc(front[0], front[1], 0.5, 1.1, 7.3, "accent", 0.34, ring=True, seg=20)
    # blank sign panels (lettering not reproduced) 3 bays
    for u in (2.6, W/2, 11.1):
        B.rect(front[0], front[1], u/W, 3.55, 4.85, 6.05, mat="accent", trim=False, mullions=0)
    # storefront: recessed center entry, display windows, transoms, kick panels
    for u in (2.6, 11.1):
        B.rect(front[0], front[1], u/W, 3.7, 0.85, 3.45, mullions=3)          # display glass
        B.rect(front[0], front[1], u/W, 3.7, 0.12, 0.8, mat="trim", trim=False, mullions=3)  # kick panels
        B.rect(front[0], front[1], u/W, 3.7, 3.55, 4.7, mat="trim", mullions=4)  # transom band
    # recessed entry: side cheeks + back wall with double doors
    for u in (5.15, 8.55):
        seg = (T(u,0), T(u,1.5)); B.wall(seg[0], seg[1], 4.7, "wall", 0, 0)
    back = (T(5.15,1.5), T(8.55,1.5))
    B.wall(back[0], back[1], 4.7, "wall", 0, 0)
    B.door(back[0], back[1], 0.5, w=1.9, h0=0.08, h1=3.15, double=True, transom=True)
    for u in (5.7, 8.0):
        B.rect(back[0], back[1], (u-5.15)/3.4, 0.75, 0.85, 3.3, mullions=0)
    B.rect(front[0], front[1], 0.5, 3.4, 3.55, 4.7, mat="trim", mullions=3)  # entry transom
    # cast-iron columns with Ionic capitals at storefront piers
    for u in (0.55, 4.65, 9.05, 13.15):
        c = T(u, -0.22)
        g.cylinder("accent", [c[0], 0.1, -c[1]], 0.13, 4.55, segments=10)
        g.box("accent", [c[0], 4.72, -c[1]], [0.48,0.22,0.48], yaw=YAW)
    # flat awning canopy on posts + tie rods (c.1960s addition, photo)
    a,bb,c,d = T(-0.3,-2.5),T(W+0.3,-2.5),T(W+0.3,0.1),T(-0.3,0.1)
    g.quad("trim", P(a,3.62),P(bb,3.62),P(c,3.78),P(d,3.78), u=6, v=1, normal=[0,1,0])
    g.quad("trim", P(a,3.30),P(bb,3.30),P(bb,3.62),P(a,3.62), u=6, v=1)  # fascia
    for u in (0.4, 4.65, 9.05, 13.3):
        c = T(u, -2.35); g.cylinder("accent", [c[0], 0, -c[1]], 0.06, 3.6, segments=8)
    # SOUTH side: pilasters at steps w/ peaked caps, blank sign panel, rear door
    for v, h in [(0.6,7.95),(12,7.3),(24,6.55),(35.2,6.55)]:
        seg = (T(W,v-0.5), T(W,v+0.5))
        B.strip(seg[0], seg[1], 0, h-0.5, "wall", 0.16)
        c = T(W+0.18, v); g.box("wall", [c[0], h-0.25, -c[1]], [0.55,0.5,1.2], yaw=YAW)
        a, bb = T(W+0.42, v-0.62), T(W+0.42, v+0.62)
        g.triangle("wall", P(a,h-0.02), P(bb,h-0.02), P(T(W+0.42,v),h+0.55))
    B.rect(south[0], south[1], 6.5/D, 8.5, 4.7, 5.85, mat="accent", trim=False, mullions=0)  # blank side sign
    B.door(south[0], south[1], 31.5/D, w=1.05, h0=0.08, h1=2.6, transom=True)  # rear secondary entrance
    B.strip((T(W,30.7),T(W,32.3)), (T(W,30.7),T(W,32.3)), 0, 0, "wall", 0) if False else None
    seg = (T(W,30.65), T(W,32.35)); B.strip(seg[0], seg[1], 3.15, 3.45, "wall", 0.22)  # brick hood
    for v in (16, 21, 27):  # small high windows south (inferred, photo mostly blank)
        B.rect(south[0], south[1], v/D, 0.95, 3.6, 5.0, mullions=1)
    # NORTH side abutted: plain, few high windows; REAR plain + door
    for v in (8, 18, 28):
        B.rect(north[0], north[1], 1-v/D, 0.95, 3.6, 5.0, mullions=1)
    B.door(rear[0], rear[1], 0.5, w=1.2, h0=0.08, h1=2.7, transom=False)
    for u in (3.2, 10.5):
        B.rect(rear[0], rear[1], (W-u)/W, 1.1, 3.4, 5.0, mullions=1)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Rossiter, H. D., Building", GERS, B,
      [0.58,0.30,0.24,1],[0.38,0.36,0.34,1],[0.20,0.22,0.24,1],PAR,8.45,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Red brick Western Commercial: recessed entry, display windows+transoms+kick panels, cast-iron Ionic columns, blank sign panels (no lettering), dentil/corbel parapet, 4 gable-capped pilasters, central pediment+blank disc, flat awning on posts, south stepped parapet+pilasters+rear door. Parapet 7.5 pediment 8.45 by photo proportion (Overture 3.18 rejected). Footprint 49.1x13.7 merges rear warehouse/abutments - modeled 13.7x36 historic store only, flagged. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/5d01b323-0235-49ae-94a4-2835e9bee1eb/model.gltf",
        _here.parent / "models-by-gers/5d01b323-0235-49ae-94a4-2835e9bee1eb.gltf",
        _repo / "public/models/montana/94000138.gltf",
        _here / "model.gltf",
        _here / "94000138.gltf",
        _here / "5d01b323-0235-49ae-94a4-2835e9bee1eb.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 94000138 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 94000138 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
