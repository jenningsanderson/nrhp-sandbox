#!/usr/bin/env python3
"""MANUAL bespoke: McCrossin, James, Cabin (100004710), 1908, Hamilton.
TEXT-ONLY: Photos PDF fetch returned NPS 'Unknown Asset' PNG placeholder
(not a PDF); nomination text S7 + photo log read. No building photo seen.
Evidence: one-story two-room log cabin, 26ft N-S x 20ft E-W (7.92x6.10m),
gable roof with 8ft (2.44m) gable extensions over BOTH north and south
elevations (two extra rafters each end), cedar shingles, natural stone
interior chimney projecting from EAST roof slope, hand-hewn peeled western
larch logs <1ft, saddle/Swedish notch, large gaps filled split poles +
daubing, stem-wall concrete foundation partially stone-faced (1999 rehab),
four-light/two-panel wood door + 2/2 double-hung window in north AND south
elevations, two 2/2 units east, one 2/2 west. South wood deck (modern,
under south extension) modeled low; north extension open.
FOOTPRINT FLAG: Overture polygon 12.0x8.0m (long axis 59deg = NNE, the
text's general N-S) is oversized vs 7.92x6.10m walls - it evidently traces
roof extensions/deck. Sculpted evidence form: walls 7.92x6.10, roof total
12.8m long (extensions 2.44m each end) slightly exceeding footprint ends,
roof width 6.9m inside footprint width. Principal facade = north gable
(front door, photo log 'close-up of front door' north; highway east).
Heights: no text/photo height; eave 3.0m (0.45 foundation + log wall,
near Overture ML 3.12), ridge 5.35m (pitch ~37deg, text style <45deg),
chimney cap 5.9m. Estimated, flagged.
Local: u NNE along cabin (north +u), v ESE (east +v).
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
 {'gersId':'7f690847-f64a-45f7-9fff-1b405a994ef1','version':2,
  'outline':[[-114.1815049,46.1713897],[-114.1814244,46.1714826],[-114.1815132,46.1715195],[-114.1815936,46.1714266],[-114.1815049,46.1713897]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100004710", "7f690847-f64a-45f7-9fff-1b405a994ef1"
A = math.radians(59); EU = (math.cos(A), math.sin(A)); EV = (math.sin(A), -math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 3.0, 5.35
U, V = 3.96, 3.05          # half length / half width of log walls
EXT = 2.44                 # 8ft gable extension each end

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (0, 0)
    faces = {"north": S(-V, U, V, U) if False else (T(U, -V), T(U, V)),
             "south": (T(-U, V), T(-U, -V)),
             "east": (T(U, V), T(-U, V)),
             "west": (T(-U, -V), T(U, -V))}
    # stone-faced concrete stem wall + log walls (clapboard texture = log courses)
    for seg in faces.values():
        B.wall(seg[0], seg[1], 0.45, "trim", 0, 0.06)
        B.wall(seg[0], seg[1], EAVE, "wall", 0.45, 0)
        # daubing/chinking light lines between log courses
        for i in range(1, 9):
            h = 0.45 + i * 0.28
            B.strip(seg[0], seg[1], h, h + 0.045, "trim", 0.012)
    # saddle-notch log ends protruding at corners, alternating
    yaw = math.atan2(-EU[1], EU[0])
    for su in (-1, 1):
        for sv in (-1, 1):
            for i in range(9):
                h = 0.62 + i * 0.28
                c = T(su*U, sv*V)
                if i % 2 == 0:   # log running u, end sticks past gable wall
                    cc = T(su*(U+0.14), sv*V)
                    g.box("wall", [cc[0], h, -cc[1]], [0.62, 0.24, 0.26], yaw=yaw)
                else:            # log running v
                    cc = T(su*U, sv*(V+0.14))
                    g.box("wall", [cc[0], h, -cc[1]], [0.26, 0.24, 0.62], yaw=yaw)
    # gable triangles (log) at both ends, inset from roof extension
    for su in (-1, 1):
        g.triangle("wall", P(T(su*U, -V), EAVE), P(T(su*U, V), EAVE), P(T(su*U, 0), RIDGE-0.12))
        for i in range(1, 6):  # chinking lines narrowing up gable
            h = EAVE + i * 0.36; w = V * (RIDGE-0.12-h) / (RIDGE-0.12-EAVE)
            seg = (T(su*U, -w), T(su*U, w)); B.strip(seg[0], seg[1], h, h+0.04, "trim", 0.012)
    # cedar-shingle gable roof with 8ft extensions both ends + eave overhang
    ru, rv = U + EXT, V + 0.42
    for sv in (-1, 1):
        g.quad("roof", P(T(-ru, sv*rv), EAVE), P(T(ru, sv*rv), EAVE),
               P(T(ru, 0), RIDGE), P(T(-ru, 0), RIDGE), u=8, v=3)
        # exposed rafter tails under eaves + extension rafters at gable ends
        for i in range(13):
            u = -U + i * (2*U/12); c = T(u, sv*(V+0.28))
            g.box("accent", [c[0], EAVE-0.10, -c[1]], [0.09, 0.12, 0.55], yaw=yaw)
    # ridge cap + barge boards on extension ends
    c = T(0, 0); g.box("roof", [c[0], RIDGE+0.03, -c[1]], [2*ru, 0.09, 0.24], yaw=yaw)
    for su in (-1, 1):
        for sv in (-1, 1):
            seg = (T(su*ru, sv*rv), T(su*ru, 0))
            # sloped barge as thin quad strip
            g.quad("accent", P(seg[0], EAVE-0.14), P(seg[1], RIDGE-0.14),
                   P(seg[1], RIDGE+0.02), P(seg[0], EAVE+0.02), u=2, v=0.2)
        # vertical posts supporting extension ends (style feature; text
        # mentions log rafters serving as support - posts flagged inferred)
        for sv in (-1, 1):
            p = T(su*(ru-0.25), sv*(V-0.15)); B.column(p[0], p[1], 0, 3.38, r=0.13, mat="wall", square=True)
    # natural stone chimney through east slope, interior, near north-of-centre
    cc = T(1.1, 1.05)
    g.box("trim", [cc[0], 4.55, -cc[1]], [0.85, 2.7, 0.85], yaw=yaw)
    g.box("trim", [cc[0], 5.86, -cc[1]], [1.02, 0.14, 1.02], yaw=yaw)
    for i in range(5):  # stone course lines
        g.box("accent", [cc[0], 3.6+i*0.45, -cc[1]], [0.88, 0.035, 0.88], yaw=yaw)
    # fenestration exactly per text: door+window N and S, 2 east, 1 west
    def win(seg, t): B.rect(seg[0], seg[1], t, 0.82, 1.25, 2.45, mullions=1)
    n, s, e, w = faces["north"], faces["south"], faces["east"], faces["west"]
    B.door(n[0], n[1], 0.36, w=0.95, h0=0.45, h1=2.5, transom=False); win(n, 0.72)
    B.door(s[0], s[1], 0.64, w=0.95, h0=0.45, h1=2.5, transom=False); win(s, 0.28)
    win(e, 0.30); win(e, 0.72); win(w, 0.5)
    B.steps(n[0], n[1], 0.36, w=1.4, top=0.45, n=2)
    # modern south wood deck under south extension (text: presently sports)
    dc = T(-(U+EXT/2), 0)
    g.box("accent", [dc[0], 0.22, -dc[1]], [EXT, 0.14, 2*V-0.3], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "McCrossin, James, Cabin", GERS, B,
      [0.42, 0.30, 0.20, 1], [0.56, 0.45, 0.33, 1], [0.20, 0.16, 0.12, 1], EAVE, 5.9,
      "Manual bespoke TEXT-ONLY (Photos PDF = NPS Unknown Asset placeholder). "
      "1908 log cabin 7.92x6.10m per text, saddle-notch log ends, daubed chinking, "
      "cedar gable roof with 2.44m extensions both gable ends, stone chimney east slope, "
      "door+2/2 window N&S, 2 windows E, 1 W. Eave 3.0/ridge 5.35/chimney 5.9 estimated "
      "(no photo). Footprint 12x8m oversized vs walls (traces roof/deck) - flagged. "
      "No generator, no photo textures.", texture="clapboard")
