#!/usr/bin/env python3
"""MANUAL bespoke: Cougar Peak Lookout (100002774), 1952 L-4 lookout, no tower.
Read nomination Section 7 + photo captions (Photos PDF fetch 2026-12-17 returned
a 150x90 PNG placeholder, HTTP 200, 1965 bytes -- NOT digitized; sculpted from
text only, labeled). Evidence: 14x14 ft wood-frame cab, pyramidal cedar-shingle
roof, mortared stone foundation, drop/V-Rustic siding lower walls, south wall
door at east end (4 lights over 1 panel) + four 9-light windows west of it,
other three walls ribbon of five 4-light sashes (center casement), two
top-hinged shutters per side on outriggers, 3-ft catwalk all four sides on
4x4 legs with 4x4 post / 2x4 rail, stair east of center in south wall,
stainless stove pipe above south roof slope, guy wires at each corner.
Contributing outhouse (100 ft NW) / storage cellar / noncontributing repeater
shed NOT modeled (separate resources, flagged).
FOOTPRINT: Overture ML polygon 5.6x7.5 m vs cab 4.27x4.27 m (6.1 m incl.
catwalk): oversized/elongated; cab+catwalk sculpted at text size, centered,
long axis of polygon ~N-S. Heights by L-4 proportions (manifest 3.0/4.2
area-default): eave 2.95 m, apex 4.55 m, pipe 4.75 m.
Local frame: u east (5.1 deg), v north. Principal facade = south (front, per
photo caption 0001/0003), not longest footprint edge.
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
 {'gersId':'c197e784-6244-46ff-a91d-8092d13c3d87','version':4,
  'outline':[[-115.383553,47.744626],[-115.383479,47.74463],[-115.383487,47.744698],[-115.383562,47.744694],[-115.383553,47.744626]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100002774", "c197e784-6244-46ff-a91d-8092d13c3d87"
A = math.radians(5.1)
EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
H = 2.13          # half cab (14 ft)
DECK, SILL, WTOP, EAVE, APEX = 0.55, 1.55, 2.72, 2.95, 4.55

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (0.0, 0.0)
    faces = {"south": S(-H,-H,H,-H), "east": S(H,-H,H,H),
             "north": S(H,H,-H,H), "west": S(-H,H,-H,-H)}
    for name, seg in faces.items():
        # mortared stone foundation (roof-gray material), slightly proud
        B.wall(seg[0], seg[1], DECK, "roof", 0, 0.10)
        # drop siding lower wall + frieze band above window ribbon
        B.wall(seg[0], seg[1], SILL, "wall", DECK, 0)
        B.wall(seg[0], seg[1], EAVE, "wall", WTOP, 0)
        B.strip(seg[0], seg[1], SILL-0.07, SILL, "trim", 0.05)
        B.strip(seg[0], seg[1], WTOP, WTOP+0.07, "trim", 0.05)
        # corner boards
    for u, v in [(-H,-H),(H,-H),(H,H),(-H,H)]:
        c = T(u, v); g.box("trim", [c[0], (DECK+EAVE)/2, -c[1]], [0.14, EAVE-DECK, 0.14],
                           yaw=math.atan2(-EU[1], EU[0]))
    # window ribbons: south = 4 nine-light west of door; others 5 four-light
    def sash(seg, t, w, mull):
        B.rect(seg[0], seg[1], t, w, SILL, WTOP, mullions=mull)
        # horizontal sash bar (4-light / 9-light grid hint)
        B.rect(seg[0], seg[1], t, w, (SILL+WTOP)/2-0.03, (SILL+WTOP)/2+0.03,
               mat="trim", trim=False, mullions=0)
    seg = faces["south"]
    for i in range(4):                      # u from -1.85 to +0.55
        u = -1.85 + i*0.80
        sash(seg, (u+H)/(2*H), 0.68, 2)
    B.door(seg[0], seg[1], (1.55+H)/(2*H), w=0.82, h0=DECK, h1=2.62, transom=False)
    for name in ("east", "north", "west"):
        seg = faces[name]
        for i in range(5):
            t = 0.12 + i*0.19
            sash(seg, t, 0.62, 1)
    # pyramidal roof, overhang 0.38, metal ridge cap + stove pipe south slope
    o = H + 0.38
    corners = [T(-o,-o), T(o,-o), T(o,o), T(-o,o)]
    for i in range(4):
        g.triangle("roof", P(corners[i], EAVE), P(corners[(i+1)%4], EAVE), P(T(0,0), APEX))
    c = T(0, 0); g.box("trim", [c[0], APEX+0.02, -c[1]], [0.34, 0.10, 0.34],
                       yaw=math.atan2(-EU[1], EU[0]))
    c = T(0.85, -1.05)                      # stove pipe through south slope
    g.cylinder("accent", [c[0], 3.70, -c[1]], 0.07, 1.05, segments=10)
    # top-hinged shutters propped open on outriggers, two per side
    for name, seg in faces.items():
        n, L = B.outward(seg[0], seg[1])
        for t in (0.28, 0.72):
            cx = seg[0][0] + (seg[1][0]-seg[0][0])*t
            cy = seg[0][1] + (seg[1][1]-seg[0][1])*t
            d = [(seg[1][0]-seg[0][0])/L, (seg[1][1]-seg[0][1])/L]
            # panel hinged at WTOP, outer edge dropped to 2.30, 0.95 out
            a = [cx-d[0]*0.75, cy-d[1]*0.75]; bb = [cx+d[0]*0.75, cy+d[1]*0.75]
            a2 = [a[0]+n[0]*0.95, a[1]+n[1]*0.95]; b2 = [bb[0]+n[0]*0.95, bb[1]+n[1]*0.95]
            g.quad("wall", P(a, WTOP+0.05), P(bb, WTOP+0.05), P(b2, 2.58), P(a2, 2.58), u=1, v=1)
            for sgn in (-0.7, 0.7):         # outrigger struts
                p0 = [cx+d[0]*sgn, cy+d[1]*sgn]
                p1 = [p0[0]+n[0]*0.95, p0[1]+n[1]*0.95]
                g.quad("accent", P(p0, SILL), P([p0[0]+d[0]*0.05, p0[1]+d[1]*0.05], SILL),
                       P(p1, 2.58), P([p1[0]+d[0]*0.05, p1[1]+d[1]*0.05], 2.32))
    # 3-ft catwalk all four sides: deck, 4x4 legs, post+rail
    D = H + 0.91
    deck = [T(-D,-D), T(D,-D), T(D,D), T(-D,D)]
    inner = [T(-H,-H), T(H,-H), T(H,H), T(-H,H)]
    for i in range(4):
        j = (i+1) % 4
        g.quad("wall", P(inner[i], DECK), P(inner[j], DECK), P(deck[j], DECK), P(deck[i], DECK),
               u=3, v=1, normal=[0,1,0])
        # fascia
        B.wall(deck[i], deck[j], DECK, "wall", DECK-0.14, 0)
        # top rail + mid rail as thin strips on outer edge
        B.strip(deck[i], deck[j], DECK+0.92, DECK+1.00, "wall", -0.03)
        B.strip(deck[i], deck[j], DECK+0.48, DECK+0.54, "wall", -0.03)
        for k in range(6):
            t = k/5
            u = deck[i][0] + (deck[j][0]-deck[i][0])*t
            v = deck[i][1] + (deck[j][1]-deck[i][1])*t
            g.box("wall", [u, DECK/2, -v], [0.11, DECK, 0.11])          # leg to talus
            g.box("wall", [u, DECK+0.50, -v], [0.10, 1.00, 0.10])       # rail post
    # stair east of center, south side, down from catwalk
    for i in range(4):
        hh = DECK*(4-i)/4
        c = T(1.05, -D-0.18-i*0.30)
        g.box("wall", [c[0], hh/2, -c[1]], [0.85, hh, 0.32], yaw=math.atan2(-EU[1], EU[0]))
    # guy wires at each corner (narrow quads to ground anchors)
    for u, v in [(-H,-H),(H,-H),(H,H),(-H,H)]:
        a = T(u, v); bb = T(u*1.85, v*1.85)
        d = [bb[0]-a[0], bb[1]-a[1]]; L = math.hypot(*d); perp = [-d[1]/L*0.025, d[0]/L*0.025]
        g.quad("accent", P([a[0]-perp[0], a[1]-perp[1]], EAVE-0.15),
               P([a[0]+perp[0], a[1]+perp[1]], EAVE-0.15),
               P([bb[0]+perp[0], bb[1]+perp[1]], 0.05), P([bb[0]-perp[0], bb[1]-perp[1]], 0.05))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Cougar Peak Lookout", GERS, B,
        [0.66,0.58,0.47,1], [0.42,0.38,0.34,1], [0.16,0.18,0.20,1], EAVE, 4.75,
        "Manual bespoke from nomination Section 7 + photo captions ONLY: Photos PDF not digitized (fetch returned 150x90 PNG placeholder). 14x14ft L-4 cab on stone foundation, pyramidal cedar roof, south door east end + 4 nine-light windows, 5-sash ribbons other walls, propped top-hinged shutters, 3ft catwalk with rail/stair, stove pipe, guy wires. Footprint ML 5.6x7.5m oversized vs 4.27m cab (6.1m incl catwalk) - text size sculpted, flagged. Outhouse/cellar/repeater shed separate resources not modeled. No generator, no photo textures.",
        texture="clapboard")
