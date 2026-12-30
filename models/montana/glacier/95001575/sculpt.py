#!/usr/bin/env python3
"""MANUAL bespoke: Roes Creek Campground Camptender's Cabin (95001575), 1938 NPS rustic.
Read S7 + Photos pp.1,3 (captions 2,4). Evidence: single-story rectangular log
building, chopper-cut log ends, deep saddle notches, concrete foundation,
logframe gable roof green-painted wood shingles, exposed log purlins/rafters,
roof extends to protect porch inset at southwest corner with log supports/
railings, board-and-batten gable ends each with louvered attic vent, central
stone chimney from ridge, primary entrance offset in southeast elevation
protected by porch, rear door centered in northeast elevation, six-over-one
double-hung windows paired in southeast and southwest elevations, painted
brown with light trim. Photo p.1: long (SW) facade, paired white-trim windows,
inset porch at right (SE/SW-corner) end, stone chimney at ridge, wide eaves.
Photo p.3: SE gable end, paired windows, porch post at corner.
Footprint 8.2x4.5m rotated rectangle fits cabin; compass labels in text are
~45deg off footprint axes (long facades = SW/NE, gable ends = SE/NW) - this
reading reconciles text with both photos. Eave 2.8m, ridge 4.9m by photo
proportion (manifest area-default 5.8m rejected as too tall for 1 story).
Local: u along long SW facade from S corner, v inward (NW)."""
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
 {'gersId':'16f3c54c-2077-40e2-9e1f-3cce7ee87a23','version':1,
  'outline':[[-113.5211978,48.6941999],[-113.5211724,48.6941652],[-113.5210671,48.694189],[-113.5210985,48.6942256],[-113.5211978,48.6941999]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "95001575", "16f3c54c-2077-40e2-9e1f-3cce7ee87a23"
EU = (0.951, 0.317); EV = (-0.317, 0.951); ORIGIN = (-2.9, -3.3)  # S corner
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
EAVE, RIDGE, W, D = 2.8, 4.55, 8.2, 4.5
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # walls: SW long (porch recess u<2.4), NE long, NW gable, SE gable (porch recess v<1.6)
    segs = {
        "sw": (T(2.4, 0), T(W, 0)), "ne": (T(W, D), T(0, D)),
        "nw": (T(0, D), T(0, 0)),  # placeholder replaced below
    }
    # NW gable is u=W end; SE gable is u=0 end
    walls = [(T(2.4,0), T(W,0)), (T(W,D), T(0,D)), (T(W,0), T(W,D)),
             (T(0,D), T(0,1.6)), (T(0,1.6), T(2.4,1.6)), (T(2.4,1.6), T(2.4,0))]
    for a, bb in walls:
        B.wall(a, bb, EAVE, "wall", 0.25, 0)
        B.strip(a, bb, 0, 0.28, "trim", 0.05)          # concrete foundation
        # horizontal log courses as geometry strips
        for i in range(7):
            h = 0.55 + i*0.32
            B.strip(a, bb, h, h+0.07, "accent", 0.045)
    # chopper-cut log ends protruding at corners
    yaw = math.atan2(-EU[1], EU[0])
    for (u, v) in [(W,0),(W,D),(0,D)]:
        for i in range(7):
            c = T(u, v)
            g.box("wall", [c[0], 0.45+i*0.32, -c[1]], [0.42, 0.2, 0.42], yaw=yaw)
    # gable roof ridge along u, wide eaves; board-and-batten gable triangles
    B.gable(0, 0, 0, 0, 0, 0) if False else None
    # manual roof in local coords (Builder.gable is axis-aligned only)
    ov = 0.55
    for (a, bb, c, d) in [
        (T(-ov,-ov), T(W+ov,-ov), T(W+ov,D/2), T(-ov,D/2)),
        (T(W+ov,D+ov), T(-ov,D+ov), T(-ov,D/2), T(W+ov,D/2))]:
        g.quad("roof", P(a,EAVE), P(bb,EAVE), P(c,RIDGE), P(d,RIDGE), u=5, v=2)
    for u in (0, W):  # gable triangles (board-and-batten = trim-ish wall)
        g.triangle("trim", P(T(u,0),EAVE), P(T(u,D),EAVE), P(T(u,D/2),RIDGE))
        for k in range(5):  # battens
            v = 0.6 + k*0.85
            hh = EAVE + (RIDGE-EAVE)*(1-abs(v-D/2)/(D/2)) - 0.15
            seg = (T(u, v-0.05), T(u, v+0.05))
            B.strip(seg[0], seg[1], EAVE, hh, "wall", 0.04)
        # louvered attic vent
        seg = (T(u,0), T(u,D))
        B.rect(seg[0], seg[1], 0.5, 0.55, 3.55, 4.15, mat="accent", mullions=0)
    # exposed purlin ends under gable eaves + rafter tails along long eaves
    for u in (-0.35, W+0.35):
        for v in (0.7, 1.5, D/2, 3.0, 3.8):
            hh = EAVE + (RIDGE-EAVE)*(1-abs(v-D/2)/(D/2)) - 0.18
            c = T(u, v); g.box("accent", [c[0], hh, -c[1]], [0.55, 0.14, 0.14], yaw=yaw)
    for i in range(9):
        u = 0.4 + i*0.95
        for v in (-0.35, D+0.35):
            c = T(u, v); g.box("accent", [c[0], EAVE-0.08, -c[1]], [0.13, 0.13, 0.6], yaw=yaw)
    # inset porch at SW/S corner: log post, railings, door in recessed SE wall
    c = T(0.12, 0.12); g.cylinder("accent", [c[0], 0, -c[1]], 0.11, EAVE-0.1, segments=10)
    c = T(2.3, 0.12); g.cylinder("accent", [c[0], 0, -c[1]], 0.10, EAVE-0.1, segments=10)
    for seg in [(T(0,0), T(2.4,0)), (T(0,0), T(0,1.6))]:
        B.strip(seg[0], seg[1], 0.82, 0.92, "accent", 0.02)   # top rail
        B.strip(seg[0], seg[1], 0.42, 0.5, "accent", 0.02)
        n, L = B.outward(seg[0], seg[1])
        for i in range(5):
            t = 0.12 + i*0.19
            p = [seg[0][0]+(seg[1][0]-seg[0][0])*t, seg[0][1]+(seg[1][1]-seg[0][1])*t]
            g.cylinder("accent", [p[0], 0, -p[1]], 0.035, 0.85, segments=6)
    # porch deck
    a,bb,cc,d = T(0,0),T(2.4,0),T(2.4,1.6),T(0,1.6)
    g.quad("accent", P(a,0.16),P(bb,0.16),P(cc,0.16),P(d,0.16), u=2, v=1, normal=[0,1,0])
    door_seg = (T(0,1.6), T(2.4,1.6))  # recessed SE (long) elevation wall, faces porch
    B.door(door_seg[0], door_seg[1], 0.55, w=0.95, h0=0.16, h1=2.25, transom=False)
    # paired 6-over-1 windows: SW long facade + SE gable; NE rear door + pair inferred
    sw = (T(2.4,0), T(W,0))
    for u in (4.6, 5.75):
        B.rect(sw[0], sw[1], (u-2.4)/(W-2.4), 0.85, 1.05, 2.35, mullions=2)
    B.rect(sw[0], sw[1], (7.35-2.4)/(W-2.4), 0.8, 1.05, 2.35, mullions=1)
    seg = (T(0,D), T(0,1.6))
    for v in (2.45, 3.6):
        B.rect(seg[0], seg[1], (D-v)/(D-1.6), 0.8, 1.05, 2.35, mullions=1)
    ne = (T(W,D), T(0,D))
    B.door(ne[0], ne[1], 0.5, w=0.95, h0=0.16, h1=2.25, transom=True)  # rear door centered NE
    for u in (1.6, 6.6):
        B.rect(ne[0], ne[1], (W-u)/W, 0.85, 1.05, 2.35, mullions=1)
    nw = (T(W,0), T(W,D))
    B.rect(nw[0], nw[1], 0.5, 0.85, 1.05, 2.35, mullions=1)
    # central stone chimney from ridge
    c = T(W/2, D/2)
    g.box("trim", [c[0], (RIDGE+5.2)/2-0.5, -c[1]], [0.85, 1.7, 0.85], yaw=yaw)
    g.box("trim", [c[0], 5.15, -c[1]], [1.0, 0.16, 1.0], yaw=yaw)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Roes Creek Campground Camptender's Cabin", GERS, B,
      [0.36,0.24,0.16,1],[0.22,0.34,0.26,1],[0.16,0.12,0.09,1],EAVE,5.23,
      "Manual bespoke from S7+Photos pp.1,3 viewed. Brown log walls w/ log courses+chopper ends, green wood-shingle gable, board-batten gables w/ louvered vents, inset SW porch w/ log posts/railings, paired 6-over-1 windows, central stone chimney. Eave 2.8 ridge 4.55 total 5.23 chimney by photo proportion (area-default 5.8 rejected). Footprint 8.2x4.5 fits; text compass ~45deg off footprint axes. No generator, no photo textures.",
      texture="clapboard")
