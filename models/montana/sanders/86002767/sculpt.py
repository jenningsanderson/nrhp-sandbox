#!/usr/bin/env python3
"""MANUAL bespoke: Gem Saloon (86002767), 808 Main St, Thompson Falls, 1914.
Read Physical Description + Photos p.1 (caption p.2, looking west).
Evidence: two-story brick (American bond), concrete foundation/full
basement, built-up composition (flat) roof, one-story attached brick
addition built 1914, 1981 one-story wood-frame metal-roof storage/freight
addition at SE corner; front (south) pressed facade, recessed entry
splitting two display windows, boarded area left concealing second-story
stair entry, band of wood coping separating stories, four double-hung
windows above, wood cornice with blocking course to roof, projecting
sign on metal rod (blank, no lettering); east side first-floor door +
boarded second-floor window; west wall common with neighbour; rear
doorway splitting double-hung windows on second story; interior brick
stack near east wall. Photo: plain east side w/ one small upper window,
shed at rear, hanging sign centre front, darker lower neighbour/addition
to west not part of main block.
Footprint 7.86m wide x 17.15m deep fits main block + rear 1-story
addition (sculpted rear 4.4m lower). Heights: manifest 5.0m area-default
rejected; parapet 7.9m by photo proportion vs 7.86m width.
Local: u east along front, v north (depth) from front. EU angle -19deg.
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
 {'gersId':'c24b2b82-3ff7-4ef6-85e6-734dcb2ffd5f','version':1,
  'outline':[[-115.3462926,47.5941518],[-115.3463673,47.5940052],[-115.3462682,47.5939822],[-115.3461936,47.5941289],[-115.3462926,47.5941518]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86002767", "c24b2b82-3ff7-4ef6-85e6-734dcb2ffd5f"
EU = (0.9455, -0.3256); EV = (0.3256, 0.9455)  # u ESE, v NNE
ORIGIN = (-2.8, -8.1)  # SW front corner approx (footprint pt1 offset)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
W, D, DMAIN, PAR = 7.86, 17.15, 12.75, 7.9
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = T(W / 2, D / 2)
    front = (T(0, 0), T(W, 0)); east = (T(W, 0), T(W, D))
    rear = (T(W, D), T(0, D)); west = (T(0, D), T(0, 0))
    # main 2-story block walls (front/east/west to DMAIN, rear of main above addition)
    B.wall(front[0], front[1], PAR, "wall", 0, 0)
    B.wall(T(W, 0), T(W, DMAIN), PAR, "wall", 0, 0)
    B.wall(T(0, DMAIN), T(0, 0), PAR, "wall", 0, 0)
    B.wall(T(W, DMAIN), T(0, DMAIN), PAR, "wall", 4.1, 0)  # main rear above addition roof
    # rear 1-story brick addition
    B.wall(T(W, DMAIN), T(W, D), 4.1, "wall", 0, 0)
    B.wall(rear[0], rear[1], 4.1, "wall", 0, 0)
    B.wall(T(0, D), T(0, DMAIN), 4.1, "wall", 0, 0)
    for seg, h in [(front, PAR), (east, PAR), (west, PAR), (rear, 4.1)]:
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.05)  # concrete foundation
    # flat roofs behind parapet / addition roof
    def slab(u0, v0, u1, v1, h):
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad("roof", P(a, h), P(bb, h), P(c, h), P(d, h), u=4, v=6, normal=[0, 1, 0])
    slab(0.15, 0.15, W - 0.15, DMAIN - 0.15, PAR - 0.35)
    slab(0.1, DMAIN, W - 0.1, D - 0.1, 4.25)
    # FRONT: cornice + blocking course, wood coping band, 4 upper windows
    for h0, h1, off, mat in [(7.15, 7.45, 0.22, "accent"), (7.45, PAR, 0.12, "wall")]:
        B.strip(front[0], front[1], h0, h1, mat, off)
    for seg in [(T(W, 0), T(W, DMAIN)), (T(0, DMAIN), T(0, 0))]:
        B.strip(seg[0], seg[1], 7.3, 7.6, "wall", 0.14)
    B.strip(front[0], front[1], 3.85, 4.15, "trim", 0.16)  # wood coping band
    def atu(u): return u / W
    for u in (1.25, 3.05, 4.85, 6.65):
        B.rect(front[0], front[1], atu(u), 1.05, 4.75, 6.85, mullions=0)
    # storefront: boarded stair entry left, display windows, recessed centre entry
    B.rect(front[0], front[1], atu(0.85), 1.15, 0.25, 3.55, mat="trim", mullions=0)  # boarded stair door
    for u in (2.75, 5.55):
        B.rect(front[0], front[1], atu(u), 1.85, 0.65, 3.15, mullions=1)             # display glass
        B.rect(front[0], front[1], atu(u), 1.85, 0.25, 0.6, mat="trim", trim=False, mullions=0)  # bulkhead
    B.rect(front[0], front[1], atu(4.15), 1.15, 0.15, 3.3, mat="accent", mullions=0)  # recessed entry (dark reveal)
    B.rect(front[0], front[1], atu(4.15), 0.95, 0.15, 2.85, mat="trim", trim=False, mullions=0)
    B.strip(front[0], front[1], 3.3, 3.8, "trim", 0.07)  # boarded transom band
    for u in (0.25, 1.75, 3.95, 6.6, 7.6):  # storefront piers
        B.rect(front[0], front[1], atu(u), 0.32, 0.15, 3.85, mat="wall", trim=False, mullions=0)
    # projecting hanging sign (blank) on rod, centre front
    yaw = math.atan2(-EU[1], EU[0])
    c = T(4.15, -0.85); g.box("trim", [c[0], 4.25, -c[1]], [1.35, 1.55, 0.08], yaw=yaw)
    c = T(4.15, -0.45); g.box("accent", [c[0], 5.15, -c[1]], [1.1, 0.06, 0.06], yaw=yaw)
    # EAST side: small boarded upper window, first-floor door, plain wall
    def atv(v): return v / D
    B.rect(east[0], east[1], atv(9.5), 0.75, 5.3, 6.7, mat="trim", mullions=0)  # boarded
    B.rect(east[0], east[1], atv(4.2), 0.9, 1.1, 2.7, mullions=0)
    B.door(east[0], east[1], atv(11.3), w=0.95, h0=0.15, h1=2.6, transom=False)
    B.rect(east[0], east[1], atv(15.2), 1.0, 1.3, 2.9, mat="trim", mullions=0)  # boarded addition window
    # WEST common wall: near-blank, one high window inferred
    B.rect(west[0], west[1], 1 - atv(8.5), 0.85, 5.2, 6.6, mullions=0)
    B.rect(west[0], west[1], 1 - atv(15.0), 0.95, 1.3, 2.8, mullions=0)
    # REAR: addition door/window; main rear upper door splitting windows (above addition roof)
    B.door(rear[0], rear[1], 0.5, w=1.0, h0=0.15, h1=2.55, transom=False)
    for t in (0.22, 0.78):
        B.rect(rear[0], rear[1], t, 1.0, 1.25, 2.95, mullions=0)
    mainrear = (T(W, DMAIN), T(0, DMAIN))
    B.door(mainrear[0], mainrear[1], 0.5, w=0.95, h0=4.25, h1=6.5, transom=False)
    for t in (0.2, 0.8):
        B.rect(mainrear[0], mainrear[1], t, 1.0, 4.9, 6.8, mullions=0)
    # brick stack near east wall
    c = T(W - 1.0, DMAIN - 1.2); g.box("wall", [c[0], PAR + 0.55, -c[1]], [0.75, 1.9, 0.75], yaw=yaw)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Gem Saloon", GERS, B,
        [0.62, 0.38, 0.29, 1], [0.30, 0.29, 0.28, 1], [0.15, 0.17, 0.20, 1], PAR, 9.4,
        "Manual bespoke from Physical Description + Photos p.1 viewed. Two-story brick, flat roof behind wood cornice/blocking course (parapet 7.9m by photo proportion; 5.0m area-default rejected), wood coping band, 4 upper double-hung windows, recessed entry between display windows, boarded stair entry + transom, blank projecting sign (no lettering), plain east side, rear 1-story brick addition within footprint depth, brick stack. No generator, no photo textures.",
        texture="brick")
