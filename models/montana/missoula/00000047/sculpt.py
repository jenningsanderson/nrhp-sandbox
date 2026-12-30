#!/usr/bin/env python3
"""MANUAL bespoke: Simons Block (00000047), Missoula, N. Higgins Ave.
Read S7 + Photos pp.1,3,5,7,9,11,13,15,17 (exterior),19,21,23 (interior),
25,27 (pre-rehab front/alley),29,31,33,35 (alley/rear/balcony/window).
Evidence: two-story Western Commercial masonry, rectangular, flat roof with
dentilated parapet and stepped sides, two frontal bays / six side bays,
one-story masonry rear addition (1912-21 carriage house). Wrap-around raised
facade, corner banded pilasters above roof line with concrete capitals,
cornice of raised stretcher courses + masonry dentilation, five second-floor
front windows in three groupings (paired / center 1/1 with flanking vertical
lights / paired), flat keystone arches, sandstone belt course. Street level
(1997-98 rehab): recessed three-door alcove with centered masonry pillar,
granite plinths, large plate-glass storefronts, multi-pane leaded transoms,
steel I-beam + signs, wainscoting below windows. North alley side: facade
wraps NW corner, four+ bays 1/1 with three-tiered segmental header arches
and granite sills, three pilasters corbelled at base extending above
parapet, five segmental ground openings. East rear second floor five bays,
two brick chimneys, balcony with shed roof; addition north entry, east
carriage entry with wide eave, steel runway/stair over addition roof.
FOOTPRINT: OSM rect 12.65 (front) x 30.8m incl. rear addition; main
2-story block 22.6m deep + 1-story addition, as sculpted. South party wall
against remodeled neighbor - plain.
Heights: parapet 9.6, pilaster/chimney tops 10.48 = Overture height kept.
Local: u north->south along front facade, v west->east depth; origin NW corner.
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
 {'gersId':'4ed213fa-50bd-4276-af6c-3f3f6d85ad11','version':2,
  'outline':[[-113.9936006,46.8724574],[-113.9936238,46.8724207],[-113.9932508,46.872311],[-113.9931851,46.8724161],[-113.9935576,46.8725259],[-113.9936006,46.8724574]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "00000047", "4ed213fa-50bd-4276-af6c-3f3f6d85ad11"
FW, DEPTH, MAIN_V, PARAPET, TOP = 12.65, 30.8, 22.6, 9.6, 10.48

def build():
    pts, b = footprint(GERS)
    nw, sw = pts[4], pts[1]
    eu = [sw[0]-nw[0], sw[1]-nw[1]]; L = math.hypot(*eu); EU = (eu[0]/L, eu[1]/L)
    EV = (-EU[1], EU[0])  # east-ish perpendicular (depth)
    def T(u, v): return [nw[0]+u*EU[0]+v*EV[0], nw[1]+u*EU[1]+v*EV[1]]
    B = Builder(pts); B.c = T(FW/2, DEPTH/2); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    def box(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    def face(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    front = face(0, 0, FW, 0); north = face(0, MAIN_V, 0, 0)
    south = face(FW, 0, FW, MAIN_V); rear = face(FW, MAIN_V, 0, MAIN_V)
    for a, bb in [north, south, rear]:
        B.wall(a, bb, PARAPET-0.7, "wall")
        B.strip(a, bb, 0, 0.5, "trim", 0.05)
    # front wall split around recessed alcove opening (u4.55-8.1, ground)
    for a, bb in [face(0, 0, 4.55, 0), face(8.1, 0, FW, 0)]:
        B.wall(a, bb, 4.55, "wall"); B.strip(a, bb, 0, 0.5, "trim", 0.05)
    B.wall(front[0], front[1], PARAPET-0.7, "wall", 4.55, 0)
    # dentilated cornice: raised stretcher strips + dentil row (front + north)
    for a, bb in [front, north]:
        B.strip(a, bb, PARAPET-0.7, PARAPET-0.42, "wall", 0.18)
        B.strip(a, bb, PARAPET-0.42, PARAPET-0.14, "wall", 0.10)
        B.strip(a, bb, PARAPET-0.14, PARAPET, "wall", 0.20)
        L = math.hypot(bb[0]-a[0], bb[1]-a[1]); n = int(L/0.42)
        for i in range(n):
            B.rect(a, bb, (i+0.5)/n, 0.19, PARAPET-0.42, PARAPET-0.14, mat="wall", trim=False, mullions=0)
    for a, bb in [south, rear]:
        B.strip(a, bb, PARAPET-0.7, PARAPET, "wall", 0.12)
    # flat roof + 4 skylights (S7 interior: multi-pane skylights)
    g.quad("roof", P(T(0.3, 0.3), 9.32), P(T(FW-0.3, 0.3), 9.32),
           P(T(FW-0.3, MAIN_V-0.3), 9.32), P(T(0.3, MAIN_V-0.3), 9.32), u=4, v=8, normal=[0, 1, 0])
    for v in (5.5, 10.5, 15.5, 20.0):
        box(FW/2, v, 1.3, 1.9, 9.32, 9.58, "trim")
    # sandstone belt course front + north wrap
    B.strip(front[0], front[1], 5.22, 5.48, "trim", 0.10)
    a, bb = face(0, 3.4, 0, 0); B.strip(a, bb, 5.22, 5.48, "trim", 0.10)
    # banded corner pilasters above roof line, concrete capitals
    for u in (0.48, FW-0.48):
        box(u, -0.08, 0.85, 0.42, 0.5, TOP-0.28, "wall")
        for h in range(1, 9):
            box(u, -0.09, 0.88, 0.44, h*1.18, h*1.18+0.09, "trim")   # banding
        box(u, -0.08, 1.05, 0.55, TOP-0.28, TOP, "trim")              # capital
        box(u, -0.10, 0.95, 0.5, 0, 0.62, "trim")                     # granite plinth
    def win(a, bb, t, w=0.95, h0=5.72, h1=8.32, key=True):
        B.rect(a, bb, t, w, h0, h1, mullions=0)
        B.rect(a, bb, t, w+0.34, h1+0.03, h1+0.26, mat="wall", trim=False, mullions=0)  # flat/segmental arch
        if key:
            B.rect(a, bb, t, 0.2, h1+0.02, h1+0.42, mat="trim", trim=False, mullions=0)  # keystone
    # five front upper windows, three groupings
    for u in (2.25, 3.65, 9.0, 10.4):
        win(front[0], front[1], u/FW)
    win(front[0], front[1], 0.5, w=1.65)                              # center + side lights
    for du in (-0.55, 0.55):
        B.rect(front[0], front[1], 0.5+du/FW, 0.08, 5.72, 8.32, mat="trim", trim=False, mullions=0)
    # --- storefront: plate glass, transoms, awnings, recessed alcove
    for uc in (2.55, 10.1):
        B.rect(front[0], front[1], uc/FW, 3.5, 0.72, 3.55, mullions=2)
        B.rect(front[0], front[1], uc/FW, 3.5, 0.12, 0.68, mat="trim", trim=False, mullions=3)  # wainscot
        B.rect(front[0], front[1], uc/FW, 3.5, 3.72, 4.42, mullions=5)  # leaded transom band
        g.quad("accent", P(T(uc-1.85, -1.15), 3.62), P(T(uc+1.85, -1.15), 3.62),
               P(T(uc+1.85, 0.05), 4.05), P(T(uc-1.85, 0.05), 4.05), u=3, v=1)  # awning
    B.strip(front[0], front[1], 4.55, 5.18, "accent", 0.09)           # I-beam / sign band
    # alcove: recessed 1.6m, side walls + back wall with 3 doors
    for a, bb in [face(4.55, 0, 4.55, 1.6), face(8.1, 1.6, 8.1, 0)]:
        B.wall(a, bb, 4.5, "wall")
        B.rect(a, bb, 0.5, 1.25, 0.72, 3.55, mullions=0)              # alcove plate glass
    back = face(4.55, 1.6, 8.1, 1.6); B.wall(back[0], back[1], 4.5, "wall")
    for u in (5.25, 6.32, 7.4):
        B.door(back[0], back[1], (u-4.55)/3.55, w=0.92, h0=0.08, h1=2.95, transom=True)
    box(FW/2, -0.05, 0.72, 0.5, 0, 4.55, "wall")                      # centered masonry pillar
    box(FW/2, -0.07, 0.86, 0.56, 0, 0.62, "trim")                     # granite plinth
    # --- north alley side: wrap bay + segmental windows + parapet pilasters
    win(north[0], north[1], 1-1.7/MAIN_V, w=1.7)                      # wrap-around upper
    B.rect(north[0], north[1], 1-1.7/MAIN_V, 1.7, 0.72, 3.55, mullions=1)
    B.rect(north[0], north[1], 1-1.7/MAIN_V, 1.7, 3.72, 4.42, mullions=3)
    for v in (5.8, 9.6, 13.4, 17.2, 21.0):
        win(north[0], north[1], 1-v/MAIN_V, key=False)
        B.rect(north[0], north[1], 1-v/MAIN_V, 1.0, 1.05, 3.35, mullions=0)  # segmental ground
        B.rect(north[0], north[1], 1-v/MAIN_V, 1.3, 3.38, 3.6, mat="wall", trim=False, mullions=0)
    for v in (7.0, 14.0, 20.5):                                       # pilasters above parapet
        box(-0.08, v, 0.42, 0.85, 4.8, TOP-0.25, "wall")
        box(-0.08, v, 0.55, 1.0, TOP-0.25, TOP, "trim")
    # south party wall: plain, two small upper windows (inferred, labeled)
    for v in (8.0, 16.0):
        win(south[0], south[1], v/MAIN_V, w=0.85, key=False)
    # --- rear main wall: 5 bays, balcony with shed roof, chimneys
    for u in (1.9, 4.3, 8.4, 10.8):
        win(rear[0], rear[1], 1-u/FW, key=False)
    B.door(rear[0], rear[1], 0.5, w=1.05, h0=4.85, h1=7.6, transom=False)
    box(FW/2, MAIN_V+0.85, 9.4, 1.7, 4.62, 4.8, "trim")               # balcony platform
    for u in (1.9, 4.3, 6.32, 8.4, 10.8):
        box(u, MAIN_V+1.55, 0.14, 0.14, 4.8, 8.25, "trim")            # T posts
    box(FW/2, MAIN_V+1.62, 9.4, 0.07, 5.72, 5.82, "accent")           # railing
    g.quad("roof", P(T(1.4, MAIN_V+1.95), 8.25), P(T(FW-1.4, MAIN_V+1.95), 8.25),
           P(T(FW-1.4, MAIN_V-0.05), 8.7), P(T(1.4, MAIN_V-0.05), 8.7), u=4, v=1)  # shed roof
    for u in (2.4, 10.25):
        box(u, MAIN_V-0.35, 0.8, 0.8, 7.5, TOP+0.12, "wall")          # rear chimneys
    # --- one-story rear addition (carriage house)
    add_n = face(0, DEPTH, 0, MAIN_V); add_s = face(FW, MAIN_V, FW, DEPTH)
    add_e = face(FW, DEPTH, 0, DEPTH)
    for a, bb in [add_n, add_s, add_e]:
        B.wall(a, bb, 4.35, "wall")
        B.strip(a, bb, 4.05, 4.35, "wall", 0.14)
    g.quad("roof", P(T(0.25, MAIN_V+0.2), 4.28), P(T(FW-0.25, MAIN_V+0.2), 4.28),
           P(T(FW-0.25, DEPTH-0.25), 4.28), P(T(0.25, DEPTH-0.25), 4.28), u=4, v=3, normal=[0, 1, 0])
    B.door(add_n[0], add_n[1], 1-(25.6-MAIN_V)/(DEPTH-MAIN_V), w=1.5, h0=0.08, h1=2.9, transom=True)
    B.rect(add_n[0], add_n[1], 1-(28.6-MAIN_V)/(DEPTH-MAIN_V), 0.95, 1.35, 2.6, mullions=1)
    B.rect(add_n[0], add_n[1], 1-(23.6-MAIN_V)/(DEPTH-MAIN_V), 0.8, 1.7, 2.6, mullions=1)
    B.arch(add_e[0], add_e[1], 0.5, 3.1, 0.05, 3.45, mat="accent")    # carriage entry arch
    for u in (2.2, 10.45):
        B.rect(add_e[0], add_e[1], 1-u/FW, 0.95, 2.15, 3.05, mullions=0)
    # wide eave over east entry on beams/braces
    g.quad("roof", P(T(2.6, DEPTH+1.5), 3.85), P(T(FW-2.6, DEPTH+1.5), 3.85),
           P(T(FW-2.6, DEPTH-0.05), 4.35), P(T(2.6, DEPTH-0.05), 4.35), u=3, v=1)
    for u in (3.2, 6.32, 9.45):
        box(u, DEPTH+0.7, 0.16, 1.5, 3.55, 3.72, "trim")
    # steel runway railing over addition roof, north edge (simplified)
    for i in range(12):
        box(0.55, MAIN_V+0.7+i*0.62, 0.06, 0.06, 4.35, 5.3, "accent")
    box(0.55, (MAIN_V+DEPTH)/2, 0.07, DEPTH-MAIN_V-0.6, 5.22, 5.32, "accent")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Simons Block", GERS, B,
      [0.50, 0.30, 0.22, 1], [0.28, 0.27, 0.26, 1], [0.13, 0.16, 0.15, 1],
      PARAPET, TOP,
      "Manual bespoke from S7+Photos exterior pp.1,3,5,7,9,11,13,15,17,25,27,29,31,33,35 "
      "viewed. Masonry 2-story flat roof, dentilated cornice, banded corner pilasters "
      "above roof with concrete capitals, 5 front upper windows in 3 groupings with "
      "keystone arches + sandstone belt, recessed 3-door storefront alcove with center "
      "pillar, plate glass/transoms/awnings, north alley segmental windows + parapet "
      "pilasters, rear balcony, 1-story carriage-house addition with arched entry. "
      "Parapet 9.6/total 10.48 (Overture height kept). Footprint incl. addition; "
      "main/addition split at 22.6m is interpretation. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/4ed213fa-50bd-4276-af6c-3f3f6d85ad11/model.gltf",
        _here.parent / "models-by-gers/4ed213fa-50bd-4276-af6c-3f3f6d85ad11.gltf",
        _repo / "public/models/montana/00000047.gltf",
        _here / "model.gltf",
        _here / "00000047.gltf",
        _here / "4ed213fa-50bd-4276-af6c-3f3f6d85ad11.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 00000047 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 00000047 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
