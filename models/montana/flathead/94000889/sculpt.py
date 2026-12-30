#!/usr/bin/env python3
"""MANUAL bespoke: Great Northern Railway Depot (94000889), Kalispell.
Read S7 + Photos pp.1,3,5,7. Evidence: one- and two-story brick building,
stucco exterior cladding (1929), hipped wood-shingle roof, concrete
foundation; 1/1 wooden double-hung, 2nd floor slightly arched; 3 doors
north, 2 south, one pane; sills rough native rock; baggage west end,
waiting rooms flanking projecting mid-section, offices 2nd floor; 1929
overhanging eaves shortened 3-4.5ft on one-story wings. Photos: 2-story
centre block (4 upper bays S, projecting bay w/ 2 narrow upper + door),
1-story wings both ends w/ hip roofs, tall narrow white-trim windows,
dark rock sills, tall stucco chimney, sign panel S centre. p.5 N: centre
projects w/ own hip cap, grouped ground windows, wing doors. p.7 E wing
3+3 windows. p.3 W wing end 3 windows, front tall windows.
FOOTPRINT: Overture/OSM rectangle 35.17x12.97m long axis ENE (14deg) is
max extent; actual plan stepped - centre depth 13m, wings ~10.5m (flagged
minor). Heights Overture-rooted: centre eave 6.0m (ML height 5.99), hip
top 9.19m (manifest total); wing eave 3.7m/top 6.1m by photo proportion.
Local: u east along depot, v north. South front v negative side.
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
 {'gersId':'157a2862-3fa0-4a92-a3bc-b356a9649ded','version':2,
  'outline':[[-114.3129255,48.1996313],[-114.3133856,48.1995548],[-114.313343,48.199441],[-114.3128829,48.1995176],[-114.3129255,48.1996313]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000889", "157a2862-3fa0-4a92-a3bc-b356a9649ded"
ANG = math.radians(14); EU = (math.cos(ANG), math.sin(ANG)); EV = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # centre 2-story u[-7,7] v[-6.5,6.5]; wings u[-17.6,-7]&[7,17.6] v[-5.25,5.25]
    def block(u0, u1, v0, v1, h):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.06)        # concrete foundation
            B.strip(seg[0], seg[1], h-0.32, h, "trim", 0.14)      # eave frieze
    def hip(u0, u1, v0, v1, eave, top, inset, over=0.55):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        rv = (v0+v1)/2; ru0, ru1 = u0+inset, u1-inset
        B.roof_quad("roof", (T(u0, v0), eave), (T(u1, v0), eave), (T(ru1, rv), top), (T(ru0, rv), top))
        B.roof_quad("roof", (T(u1, v1), eave), (T(u0, v1), eave), (T(ru0, rv), top), (T(ru1, rv), top))
        g.triangle("roof", P(T(u1, v0), eave), P(T(u1, v1), eave), P(T(ru1, rv), top))
        g.triangle("roof", P(T(u0, v1), eave), P(T(u0, v0), eave), P(T(ru0, rv), top))
    block(-7, 7, -6.5, 6.5, 6.0); hip(-7, 7, -6.5, 6.5, 6.0, 9.19, 5.2)
    block(-17.6, -7, -5.25, 5.25, 3.7); hip(-17.6, -7, -5.25, 5.25, 3.7, 6.1, 4.6)
    block(7, 17.6, -5.25, 5.25, 3.7); hip(7, 17.6, -5.25, 5.25, 3.7, 6.1, 4.6)
    # projecting mid-section bay on south centre-east (p.3): shallow projection
    for seg in [S(3.2, -7.6, 6.8, -7.6), S(6.8, -7.6, 6.8, -6.5), S(3.2, -6.5, 3.2, -7.6)]:
        B.wall(seg[0], seg[1], 6.0, "wall", 0, 0)
    hip(3.2, 6.8, -7.6, -5.6, 6.0, 7.1, 1.4, over=0.35)
    # tall narrow window helper w/ rock sill (accent sill strip)
    def win(a, bb, t, h0, h1, w=1.08, arch_top=False):
        if arch_top:
            B.arch(a, bb, t, w, h0, h1)
        else:
            B.rect(a, bb, t, w, h0, h1, mullions=0)
        B.rect(a, bb, t, w+0.3, h0-0.22, h0-0.08, mat="accent", trim=False, mullions=0)
    # south centre: 4 upper slightly-arched, ground windows + door + sign panel
    sc = S(-7, -6.5, 3.2, -6.5)
    for t in (0.16, 0.40, 0.64, 0.88):
        win(sc[0], sc[1], t, 3.75, 5.65, arch_top=True)
    for t in (0.16, 0.40, 0.88):
        win(sc[0], sc[1], t, 0.75, 3.05)
    B.door(sc[0], sc[1], 0.64, w=1.15, h0=0.1, h1=2.65, transom=True)
    B.rect(sc[0], sc[1], 0.52, 4.6, 3.05, 3.65, mat="trim", trim=False, mullions=0)  # Chamber sign panel
    # south projecting bay: 2 narrow upper, door ground
    pb = S(3.2, -7.6, 6.8, -7.6)
    for t in (0.3, 0.7):
        win(pb[0], pb[1], t, 3.9, 5.5, w=0.8, arch_top=True)
    B.door(pb[0], pb[1], 0.5, w=1.1, h0=0.1, h1=2.6, transom=False)
    # south wings: 3 tall windows each (p.3 W, p.7 E), W wing door
    sw = S(-17.6, -5.25, -7, -5.25)
    for t in (0.22, 0.55, 0.85):
        win(sw[0], sw[1], t, 0.75, 3.05)
    se = S(7, -5.25, 17.6, -5.25)
    for t in (0.2, 0.5, 0.8):
        win(se[0], se[1], t, 0.75, 3.05)
    # wing ends: 3 windows each (p.3 W end, p.7 E end)
    for seg in [S(-17.6, 5.25, -17.6, -5.25), S(17.6, -5.25, 17.6, 5.25)]:
        for t in (0.25, 0.5, 0.75):
            win(seg[0], seg[1], t, 0.8, 3.0, w=0.85)
    # north centre: projecting section read via grouped windows; 3 doors north total
    nc = S(7, 6.5, -7, 6.5)
    for t in (0.14, 0.30, 0.52, 0.68, 0.84):
        win(nc[0], nc[1], t, 3.75, 5.65, arch_top=True)
    win(nc[0], nc[1], 0.22, 0.75, 3.05, w=2.2)      # grouped triple (p.5)
    for t in (0.52, 0.68, 0.84):
        win(nc[0], nc[1], t, 0.75, 3.05)
    # north wings: windows + doors (2 of 3 north doors in wings, 1 centre-east)
    nw = S(-7, 5.25, -17.6, 5.25)
    for t in (0.25, 0.8):
        win(nw[0], nw[1], t, 0.75, 3.05)
    B.door(nw[0], nw[1], 0.55, w=1.1, h0=0.1, h1=2.6, transom=False)
    ne = S(17.6, 5.25, 7, 5.25)
    win(ne[0], ne[1], 0.3, 0.75, 3.05, w=1.7)
    B.door(ne[0], ne[1], 0.68, w=1.1, h0=0.1, h1=2.6, transom=False)
    B.door(nc[0], nc[1], 0.38, w=1.1, h0=0.1, h1=2.6, transom=False)
    # tall stucco chimney (p.7, east of centre roof)
    yaw = math.atan2(-EU[1], EU[0]); c = T(5.6, 2.2)
    g.box("wall", [c[0], 8.6, -c[1]], [0.95, 4.6, 0.95], yaw=yaw)
    g.box("trim", [c[0], 10.85, -c[1]], [1.12, 0.22, 1.12], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Great Northern Railway Depot", GERS, B,
        [0.74, 0.67, 0.55, 1], [0.33, 0.30, 0.27, 1], [0.30, 0.28, 0.25, 1],
        6.0, 9.19,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Stucco 1-2 story depot, 2-story centre projecting mid-section, 1-story hip wings, tall narrow 1/1 windows slightly arched above, rough rock sills, 3 doors N/2 S, tall chimney. Centre eave 6.0/top 9.19m Overture-rooted; footprint rectangle is max extent, wings narrower (flagged). No generator, no photo textures.",
        texture="stucco")
