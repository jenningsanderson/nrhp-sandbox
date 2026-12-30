#!/usr/bin/env python3
"""MANUAL bespoke: Gleim Building II (95000143), 255-257 W Front St, Missoula, c.1893.
Read S7 + Photos pp.1 (front), 3 + 5 (rear/sides, daylight basement).
Evidence: two-story rectangular stretcher-bond brick vernacular commercial,
two bays, flat front roof, side stepped parapets, arched windows,
double-front entryway, elaborate brick cornice (three corbelled bands over
sawtooth-header band over alternating-stretcher relief band over three
corbelled rows), cornice enclosed by vertical 5-ft brick pilasters with
corbelled bases; 2nd story four wood windows in two bays of two, two-tiered
header arches, wood sills (west bay 2/2, east joined 1/1 sliders);
1st floor remodeled rough vertical board-and-batten, two entryways each
centred wood door flanked by 3.5x5ft plate glass; slope to old river
channel, sides stepped to rear, rear daylight-basement section (1935-38)
brick with 3x3 metal-mullion windows, lower rear brick level with two
windows flanking centred metal garage door. Photos: front upper painted
white, ground dark boards, white doors; rear unpainted brick over
concrete lower side walls, tall chimney, garage door.
FOOTPRINT FLAG (MAJOR): polygon merges Gleim with neighbours (18.6m-wide
NE rectangle + SW arm). Gleim sculpted as NW 9.5m-wide portion, front on
NE polygon edge, depth 18.4m SW; SE + SW-arm portions left empty.
Datum = street level 0; daylight basement to -2.8 at rear (slope).
Parapet 8.6m (manifest 9.0 class-default, close), chimney 10.9m.
Local: u NW along front, v SW depth. EU=(-.72,.69) EV=(-.69,-.72).
Front NW corner at plan approx (4.32,16.18) is u=9.5 end; origin u0 = SE end.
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
 {'gersId':'d12f3ec3-19b6-4335-93e8-2a6c0f4ed4a3','version':1,
  'outline':[[-113.9978048,46.8711663],[-113.9976246,46.8712848],[-113.9977952,46.8714057],[-113.9979696,46.8712888],[-113.9979917,46.8712742],[-113.9981145,46.8711955],[-113.9980528,46.8711516],[-113.9979719,46.8712048],[-113.9978823,46.8711415],[-113.9978636,46.8711277],[-113.9978048,46.8711663]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "95000143", "d12f3ec3-19b6-4335-93e8-2a6c0f4ed4a3"
EU = (-0.719, 0.695); EV = (-0.695, -0.719)
ORIGIN = (11.15, 9.55)  # SE end of Gleim front (u=0,v=0), on NE footprint edge line
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
W, D, PAR = 9.5, 18.4, 8.6
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = T(W / 2, D / 2)
    front = (T(0, 0), T(W, 0)); nw = (T(W, 0), T(W, D))
    rear = (T(W, D), T(0, D)); se = (T(0, D), T(0, 0))
    # main walls: front white-painted (wall), sides/rear brick overlay later
    B.wall(front[0], front[1], PAR, "wall", 0, 0)
    B.wall(T(W, 0), T(W, 7.0), PAR, "wall", 0, 0)       # street-level side portion
    B.wall(T(W, 7.0), T(W, D), PAR, "wall", -2.8, 0)    # daylight-basement rear portion (slope)
    B.wall(T(0, 7.0), T(0, 0), PAR, "wall", 0, 0)
    B.wall(T(0, D), T(0, 7.0), PAR, "wall", -2.8, 0)
    B.wall(rear[0], rear[1], PAR, "wall", -2.8, 0)
    # unpainted brick on sides+rear (roof material = brick red), concrete lower sides (trim)
    for seg in (nw, se):
        B.wall(seg[0], seg[1], PAR - 0.15, "roof", 0.4, 0.04)
        u_ = W if seg is nw else 0
        a_, b_ = (T(u_, 7.0), T(u_, D)) if seg is nw else (T(u_, D), T(u_, 7.0))
        B.wall(a_, b_, 0.4, "trim", -2.8, 0.04)  # concrete lower side, rear only
        # stepped parapet along side: 3 steps down toward rear
        for i, h in enumerate((PAR, 8.25, 7.9)):
            a = T(W if seg is nw else 0, i * D / 3); bb = T(W if seg is nw else 0, (i + 1) * D / 3)
            if seg is se: a, bb = bb, a
            B.strip(a, bb, h - 0.35, h, "roof", 0.10)
    B.wall(rear[0], rear[1], PAR - 0.15, "roof", -2.8, 0.04)
    B.strip(rear[0], rear[1], -0.15, 0.35, "trim", 0.09)  # concrete band above garage level (photo)
    # flat roof slab
    a, bb, c, d = T(0.15, 0.15), T(W - 0.15, 0.15), T(W - 0.15, D - 0.15), T(0.15, D - 0.15)
    g.quad("accent", P(a, PAR - 0.4), P(bb, PAR - 0.4), P(c, PAR - 0.4), P(d, PAR - 0.4), u=4, v=7, normal=[0, 1, 0])
    # FRONT cornice: layered bands + sawtooth dentils + corner pilasters
    def atu(u): return u / W
    for h0, h1, off in [(6.95, 7.2, 0.03), (7.2, 7.5, 0.045), (7.5, 7.85, 0.03), (7.85, 8.15, 0.05), (8.15, PAR, 0.035)]:
        B.strip(front[0], front[1], h0, h1, "trim", off)
    for i in range(30):  # sawtooth header band
        B.rect(front[0], front[1], (i + 0.5) / 30, 0.16, 7.52, 7.83, mat="accent", trim=False, mullions=0)
    for u in (0.35, W - 0.35):  # 5-ft corner pilasters enclosing cornice
        B.rect(front[0], front[1], atu(u), 0.55, 6.6, PAR, mat="trim", trim=False, mullions=0)
        B.rect(front[0], front[1], atu(u), 0.75, 6.6, 6.95, mat="trim", trim=False, mullions=0)
    # upper windows: two bays of two, arched (west pair in photo left = NW = high u)
    for u in (1.55, 3.05, 6.45, 7.95):
        B.rect(front[0], front[1], atu(u), 1.1, 4.6, 6.5, mullions=1)  # segmental-arch windows (arch trim in photo)
    B.strip(front[0], front[1], 4.32, 4.48, "trim", 0.09)  # sill band
    # ground floor: dark vertical board-and-batten panel + two entryways
    B.wall(front[0], front[1], 4.3, "accent", 0, 0.05)
    B.strip(front[0], front[1], 4.05, 4.3, "trim", 0.08)  # board-and-batten top rail
    for uc in (2.4, 7.1):  # centred door flanked by plate glass
        B.rect(front[0], front[1], atu(uc), 1.05, 0.1, 3.15, mat="trim", trim=False, mullions=0)  # white door
        B.rect(front[0], front[1], atu(uc), 0.8, 1.35, 2.95, mat="accent", trim=False, mullions=0)
        for du in (-1.55, 1.55):
            B.rect(front[0], front[1], atu(uc + du), 1.35, 0.95, 3.15, mat="accent", mullions=0)
            B.rect(front[0], front[1], atu(uc + du), 1.35, 0.15, 0.9, mat="accent", trim=False, mullions=0)
    # SIDE windows: arched 1/1 upper, 3x3 lower rear section
    for seg, flip in [(nw, False), (se, True)]:
        for v in (4.5, 9.0, 13.5, 16.8):
            t = v / D if not flip else 1 - v / D
            B.rect(seg[0], seg[1], t, 1.05, 4.6, 6.5, mullions=1)
        for v in (12.5, 16.5):
            t = v / D if not flip else 1 - v / D
            B.rect(seg[0], seg[1], t, 1.25, -2.0, -0.35, mullions=2)
    # REAR: garage door centre lower, windows flanking; upper 3x3 + door opening
    B.rect(rear[0], rear[1], 0.5, 2.7, -2.75, -0.25, mat="trim", mullions=0)  # metal garage door
    for t in (0.18, 0.82):
        B.rect(rear[0], rear[1], t, 1.25, -2.0, -0.35, mullions=2)
    for t in (0.18, 0.82):
        B.rect(rear[0], rear[1], t, 1.3, 4.4, 6.6, mullions=2)
    B.rect(rear[0], rear[1], 0.5, 1.05, 3.6, 6.6, mat="accent", mullions=0)  # former back-door opening
    B.disc(rear[0], rear[1], 0.62, 0.55, 5.6, mat="accent")                    # round vent (photo p.3)
    # chimney (photo rear, tall brick)
    yaw = math.atan2(-EU[1], EU[0]); c = T(2.2, D - 2.0)
    g.box("roof", [c[0], 9.75, -c[1]], [0.85, 2.3, 0.85], yaw=yaw)  # top 10.9
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Gleim Building II", GERS, B,
        [0.94, 0.92, 0.87, 1], [0.48, 0.27, 0.20, 1], [0.20, 0.16, 0.13, 1], PAR, 10.9,
        "Manual bespoke from S7 + Photos pp.1,3,5 viewed. White-painted brick front, elaborate corbelled/sawtooth cornice with corner pilasters, 4 arched upper windows in two bays, dark board-and-batten ground floor with two door+plate-glass entryways, stepped side parapets, unpainted brick sides/rear over concrete daylight-basement lower level (to -2.8m, slope), rear garage door flanked by 3x3 windows, chimney 10.9m, parapet 8.6m. FOOTPRINT MAJOR: polygon merges neighbours; Gleim sculpted NW 9.5m portion only. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/d12f3ec3-19b6-4335-93e8-2a6c0f4ed4a3/model.gltf",
        _here.parent / "models-by-gers/d12f3ec3-19b6-4335-93e8-2a6c0f4ed4a3.gltf",
        _repo / "public/models/montana/95000143.gltf",
        _here / "model.gltf",
        _here / "95000143.gltf",
        _here / "d12f3ec3-19b6-4335-93e8-2a6c0f4ed4a3.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 95000143 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 95000143 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
