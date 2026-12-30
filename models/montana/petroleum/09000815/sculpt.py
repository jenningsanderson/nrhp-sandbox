#!/usr/bin/env python3
"""MANUAL bespoke: Winnett Block / Petroleum County Courthouse (09000815), 1917.
Read nomination Section 7 + photo log; viewed exterior photos embedded in the
Text PDF pp.39-47 (Photos PDF itself is the 1-page NPS not-digitized
placeholder). Evidence: flat-roofed rectangular two-story sandstone-block
commercial building, 75x75 ft, full basement, stone parapet w/ cementitious
parging, pressed-tin entablature/cornice below roofline, dominant 1/1 wood
sash w/ concrete lintels/sills. Faces south to Main St (principal), west to
Ashley Ave secondary. South: 3 bays divided by sandstone columns, off-centre
glass double-door entrance w/ transom + courthouse sign, c.1977 stucco panels
w/ side-by-side aluminium sliders, 3 parged brick vents at grade, white
painted sandstone stringcourse between floors, 12 upper 1/1 windows (2
infilled w/ smaller windows, photos 0001/0008). West: 7 upper windows, ground
two pairs + sandstone blocked-in door + one window (awnings in photo 0003).
North: back door, small shed-roof basement-stair addition near centre, fire
escape from 2nd story, large modern exterior brick chimney at NE corner,
4 uneven upper windows, 3 two-over-two + 1 small fixed ground windows.
East: 9 upper 1/1, 4 twelve-light fixed ground, parging, historic chimney
projecting 3 ft at NE; wall angles back east 22 ft from south end (jog not in
Overture footprint - flagged). 2005 metal shed (non-contributing) and the
hardware store 5 ft east are NOT modeled.
Footprint: Overture/OSM rectangle ~21.5x23.0 m vs text 22.86x22.86 m - good
fit, used as-is. Height: Overture ML 8.15 m kept as parapet top (matches
photo proportions: tall ground floor + upper floor + entablature/parapet);
NE chimney rises well above parapet in photos 0004/0005/0007 -> total 11.3 m.
Plan coords from footprint(): pts = NW, SW, SE, NE (x east, y north)."""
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
 {'gersId':'fb6fa8b8-077a-43a6-8569-d630b5add3a6','version':2,
  'outline':[[-108.3489944,47.0044403],[-108.3489978,47.0042344],[-108.3487178,47.0042323],[-108.3487144,47.0044382],[-108.3489944,47.0044403]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "09000815", "fb6fa8b8-077a-43a6-8569-d630b5add3a6"
PARAPET = 8.15      # Overture height, kept
CORNICE = 7.35      # entablature base
STRING = 3.85       # south stringcourse centre
CHIMNEY = 11.3      # NE brick chimney top, photo proportion

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    NW, SW, SE, NE = pts
    south, west, east, north = (SW, SE), (NW, SW), (SE, NE), (NE, NW)
    # main mass: sandstone walls to parapet top, flat roof slab set down inside
    for a, bb in (south, west, east, north):
        B.wall(a, bb, PARAPET, "wall", 0, 0)
    cx0 = sum(q[0] for q in pts) / 4; cy0 = sum(q[1] for q in pts) / 4
    inset = [[q[0] + (cx0 - q[0]) * 0.035, q[1] + (cy0 - q[1]) * 0.035] for q in pts]
    g.quad("roof", P(inset[1], 7.55), P(inset[2], 7.55), P(inset[3], 7.55),
           P(inset[0], 7.55), u=8, v=8, normal=[0, 1, 0])
    # parapet cap (parged, light) + pressed-tin entablature/cornice S+W
    for a, bb in (south, west, east, north):
        B.strip(a, bb, PARAPET - 0.12, PARAPET, "trim", 0.07)
    for a, bb in (south, west):
        B.strip(a, bb, CORNICE, CORNICE + 0.42, "trim", 0.14)   # entablature band
        B.strip(a, bb, CORNICE + 0.42, CORNICE + 0.55, "trim", 0.22)  # cornice lip
    for a, bb in (east, north):  # plainer cap band where parged/plain
        B.strip(a, bb, CORNICE + 0.3, CORNICE + 0.5, "trim", 0.08)

    def win(seg, t, w=1.05, h0=4.75, h1=6.75, mat="accent", mullions=0):
        B.rect(seg[0], seg[1], t, w, h0, h1, mat=mat, mullions=mullions)

    # ---- SOUTH (principal, Main St) ----
    B.strip(south[0], south[1], STRING - 0.16, STRING + 0.16, "trim", 0.09)  # white stringcourse
    # 12 upper 1/1 windows; #8 and #12 (from west) infilled smaller (photo 0001)
    for i in range(12):
        t = 0.055 + i * 0.0805
        if i in (7, 11):
            B.rect(south[0], south[1], t, 1.05, 4.75, 6.75, mat="trim", mullions=0)
            B.rect(south[0], south[1], t, 0.62, 5.05, 6.15, mat="accent", trim=False, mullions=0)
        else:
            win(south, t)
    # ground: stucco infill panels in 3 bays, sandstone piers between
    panels = [(0.095, 1.9), (0.225, 1.9), (0.335, 0.85), (0.505, 0.85),
              (0.605, 1.9), (0.765, 1.9), (0.895, 1.9)]
    for t, w in panels:
        B.rect(south[0], south[1], t, w, 0.55, 3.45, mat="trim", trim=False, mullions=0)
        if w > 1.2:  # side-by-side aluminium slider low in panel
            B.rect(south[0], south[1], t, 1.4, 1.2, 2.3, mat="accent", trim=False, mullions=1)
    for t in (0.385, 0.685):  # stone piers dividing the 3 bays
        B.rect(south[0], south[1], t, 0.95, 0.0, STRING - 0.16, mat="wall", trim=False, mullions=0)
    # off-centre main entrance: glass double doors + transom + sign plaque
    B.door(south[0], south[1], 0.425, w=1.55, h0=0.12, h1=2.75, double=True, transom=True)
    B.rect(south[0], south[1], 0.425, 1.35, 3.48, 3.72, mat="accent", trim=False, mullions=0)
    B.steps(south[0], south[1], 0.425, w=2.1, top=0.24, n=2)
    # 3 parged brick vents at grade
    for t in (0.16, 0.55, 0.83):
        B.rect(south[0], south[1], t, 0.62, 0.05, 0.5, mat="trim", trim=False, mullions=0)

    # ---- WEST (Ashley Ave, secondary facade) ----
    # 7 upper windows in pairs, blank parged north corner (photo 0003)
    for t in (0.24, 0.335, 0.455, 0.55, 0.67, 0.765, 0.885):  # t: north->south
        win(west, t)
    # ground S->N: two pairs, blocked-in door, one (barred) window
    for t in (0.885, 0.775, 0.575, 0.465):
        win(west, t, h0=1.05, h1=3.05)
    B.rect(west[0], west[1], 0.28, 1.05, 0.1, 2.75, mat="trim", mullions=0)  # blocked door
    win(west, 0.125, h0=1.05, h1=2.85)
    # awnings over 3 ground windows (photo 0003): sloped planes
    n, L = B.outward(west[0], west[1])
    d = [(west[1][0] - west[0][0]) / L, (west[1][1] - west[0][1]) / L]
    for t in (0.775, 0.575, 0.465):
        cx = west[0][0] + (west[1][0] - west[0][0]) * t
        cy = west[0][1] + (west[1][1] - west[0][1]) * t
        a = [cx - d[0] * 0.75 + n[0] * 0.05, cy - d[1] * 0.75 + n[1] * 0.05]
        bb = [cx + d[0] * 0.75 + n[0] * 0.05, cy + d[1] * 0.75 + n[1] * 0.05]
        c = [bb[0] + n[0] * 0.85, bb[1] + n[1] * 0.85]
        e = [a[0] + n[0] * 0.85, a[1] + n[1] * 0.85]
        B.roof_quad("trim", (a, 3.3), (bb, 3.3), (c, 2.85), (e, 2.85))

    # ---- EAST (parged, hardware store 5 ft away not modeled) ----
    for i in range(9):  # 9 upper 1/1, several boarded white in photo 0007
        t = 0.09 + i * 0.1025
        win(east, t, mat="trim" if i in (0, 2, 3, 4, 5, 6) else "accent")
    for t in (0.16, 0.40, 0.64, 0.86):  # 4 twelve-light fixed
        B.rect(east[0], east[1], t, 1.15, 1.15, 2.95, mullions=2)
    # historic plastered chimney projecting ~0.9 m at NE end of east wall
    B.box("trim", NE[0] - 0.55, NE[0] + 0.55, NE[1] - 1.7, NE[1] - 0.55, 0, PARAPET - 0.2)

    # ---- NORTH (rear) ----
    for t in (0.16, 0.38, 0.62, 0.84):  # 4 uneven upper (t: east->west)
        win(north, t, h0=4.85, h1=6.65)
    for t in (0.20, 0.34, 0.48):  # three two-over-two fixed
        B.rect(north[0], north[1], t, 1.0, 1.25, 2.9, mullions=1)
    win(north, 0.80, w=0.7, h0=1.7, h1=2.6)  # small single-light west of entrance
    B.door(north[0], north[1], 0.70, w=1.0, h0=0.1, h1=2.6, double=False, transom=False)
    # shed-roof basement-stair addition near centre, projecting north
    nn, Ln = B.outward(north[0], north[1])
    cx = north[0][0] + (north[1][0] - north[0][0]) * 0.50
    cy = north[0][1] + (north[1][1] - north[0][1]) * 0.50
    dn = [(north[1][0] - north[0][0]) / Ln, (north[1][1] - north[0][1]) / Ln]
    def np_(u, v): return [cx + dn[0] * u + nn[0] * v, cy + dn[1] * u + nn[1] * v]
    for seg in [(np_(-1.3, 1.5), np_(1.3, 1.5)), (np_(1.3, 1.5), np_(1.3, 0.0)),
                (np_(-1.3, 0.0), np_(-1.3, 1.5))]:
        B.wall(seg[0], seg[1], 1.55, "trim", 0, 0)
    B.roof_quad("roof", (np_(-1.45, 0.0), 2.15), (np_(1.45, 0.0), 2.15),
                (np_(1.45, 1.65), 1.55), (np_(-1.45, 1.65), 1.55))
    B.door((np_(-1.3, 1.5), np_(1.3, 1.5))[0], (np_(-1.3, 1.5), np_(1.3, 1.5))[1],
           0.5, w=0.9, h0=0.05, h1=1.45, double=False, transom=False)
    # fire escape: 2nd-story door + landing + stair descending west (photos 0004/0005)
    B.door(north[0], north[1], 0.60, w=0.95, h0=4.15, h1=6.35, double=False, transom=False)
    for i in range(11):
        t = 0.625 + i * 0.016
        px = north[0][0] + (north[1][0] - north[0][0]) * t + nn[0] * 0.75
        py = north[0][1] + (north[1][1] - north[0][1]) * t + nn[1] * 0.75
        h = 4.05 - i * 0.37
        g.box("accent", [px, h, -py], [0.42, 0.09, 1.05],
              yaw=math.atan2(-dn[1], dn[0]))
        rx = px + nn[0] * 0.5; ry = py + nn[1] * 0.5
        g.box("accent", [rx, h + 0.55, -ry], [0.4, 0.07, 0.07],
              yaw=math.atan2(-dn[1], dn[0]))
    # large modern brick chimney projecting north from NE corner
    B.box("wall", NE[0] - 1.85, NE[0] - 0.25, NE[1] - 0.45, NE[1] + 1.0, 0, CHIMNEY)
    B.box("trim", NE[0] - 1.95, NE[0] - 0.15, NE[1] - 0.55, NE[1] + 1.1,
          CHIMNEY - 0.18, CHIMNEY)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Winnett Block", GERS, B,
        [0.72, 0.62, 0.47, 1], [0.30, 0.29, 0.28, 1], [0.15, 0.19, 0.24, 1],
        PARAPET, CHIMNEY,
        "Manual bespoke from nomination S7 + Text-PDF photos pp.39-47 viewed "
        "(Photos PDF is NPS not-digitized placeholder). Sandstone 2-story "
        "75x75ft block, flat roof behind parged parapet 8.15m (Overture "
        "height kept), pressed-tin entablature, south 3-bay stucco-panel "
        "front w/ off-centre double-door entrance, white stringcourse, 12 "
        "upper windows (2 infilled); west 7 upper + blocked door + awnings; "
        "north fire escape, shed-roof basement addition, tall NE brick "
        "chimney 11.3m; east 9 upper/4 twelve-light. East wall jog + "
        "chimney projections not in footprint (flagged). 2005 shed and "
        "hardware store not modeled. No generator, no photo textures.",
        texture="stone")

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
        _repo / "models/montana/by-gers/fb6fa8b8-077a-43a6-8569-d630b5add3a6/model.gltf",
        _here.parent / "models-by-gers/fb6fa8b8-077a-43a6-8569-d630b5add3a6.gltf",
        _repo / "public/models/montana/09000815.gltf",
        _here / "model.gltf",
        _here / "09000815.gltf",
        _here / "fb6fa8b8-077a-43a6-8569-d630b5add3a6.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 09000815 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 09000815 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
