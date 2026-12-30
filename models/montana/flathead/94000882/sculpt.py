#!/usr/bin/env python3
"""MANUAL bespoke model: Federal Building (94000882), Kalispell.

Sculpted from nomination Section 7 (.cache-nrhp-text/94000882.txt) and
Photos PDF pp.1,3,5,7,9,11 viewed from cache (NW front, SE, S, SW, NW
close, NE rear), NOT the generic generator. No photo textures.
Evidence: Colonial/Georgian Revival masonry (brick) 1917, two stories
+ full brick basement, symmetrical 5-bay west front, double-hung
first-floor windows nine lights per sash under semi-circular fanlights
with sidelights/consoles/springing stones (tall arched openings in
photos), paired second-floor windows, decorative brickwork under
first-floor windows and belt at base of second-floor windows, corbelled
brick pilasters with corbelled capitals, dentils under cornice, flat
roof surmounted by balustrade, no pediment at front entrance, modern
front doors flanked by concrete urns, non-original north entrance,
large garage bay on north, concrete ramp on south (rear), two-story
rear addition (1978 text / 1965+central addition in significance)
built to match but simplified, brick parapets instead of balustrade.
Photos show: west front 5 arched bays (center door), north and south
sides tall arched ground windows + paired upper windows, a lower
one-story rear/southeast wing with two large arched windows and
slotted parapet (p.5), and a plain two-story northeast rear block with
garage door (p.11).
FOOTPRINT MISMATCH FLAGGED: Overture/OSM plain rectangle 41x29m merges
the 1917 main block with rear additions filling the rectangle. Model
sculpts main block (west 24.5m of depth, full 29m width) + southeast
one-story wing + northeast plain two-story block inside the footprint;
the main/addition division (local u=+4) is inferred from photos, not
surveyed. Local frame: u east-ish along 41m axis (bearing ~76deg),
v north-ish along 29m front (bearing ~-13deg). Heights: cornice 9.4m,
balustrade top 10.05m (Overture 9.16m ~ cornice), SE wing 6.2m, NE
block 8.6m, by photo proportion.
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'8896236e-19f7-442a-8b0d-51f39caab819','version':2,
  'outline':[[-114.3106439,48.1965678],[-114.311182,48.1964823],[-114.3110916,48.1962252],[-114.3105575,48.1963179],[-114.3106439,48.1965678]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "94000882", "8896236e-19f7-442a-8b0d-51f39caab819"
U = (0.968, 0.251); V = (-0.227, 0.974)   # u east-ish, v north-ish
def T(u, v): return [u * U[0] + v * V[0], u * U[1] + v * V[1]]
YAW = math.atan2(-U[1], U[0])
U0, U1, V0, V1 = -20.5, 20.5, -14.5, 14.5   # merged footprint rectangle
MU1 = 4.0                                    # main block east wall (inferred)
CORNICE, BALUSTRADE = 9.4, 10.05
CTR = T((U0 + MU1) / 2, 0)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def quad(mat, a, b, c, d):
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=6, v=3)
    def box(mat, uc, vc, du, dv, h0, h1):
        c = T(uc, vc)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [du, h1 - h0, dv], yaw=YAW)
    def walls(u0, u1, v0, v1, h, ctr):
        es = {"west": seg(u0, v0, u0, v1), "north": seg(u1, v1, u0, v1),
              "east": seg(u1, v1, u1, v0), "south": seg(u0, v0, u1, v0)}
        for a, b in es.values():
            B.wall(a, b, h, "wall", 0.0, 0.0, ref=ctr)
        return es

    # ---------- 1917 main block ----------
    es = walls(U0, MU1, V0, V1, CORNICE, CTR)
    for a, b in es.values():
        B.strip(a, b, 0.0, 0.9, "wall", 0.06, ref=CTR)        # brick basement
        B.strip(a, b, 0.9, 1.08, "trim", 0.12, ref=CTR)       # watertable
        B.strip(a, b, 4.95, 5.25, "wall", 0.13, ref=CTR)      # belt at 2nd-floor base
        B.strip(a, b, 8.75, 9.05, "wall", 0.16, ref=CTR)      # frieze
        B.dentils(a, b, 8.48, ref=CTR, spacing=0.46)          # dentils under cornice
        B.strip(a, b, 9.05, CORNICE, "trim", 0.30, ref=CTR)   # cornice
    quad("roof", (U0 + .3, V0 + .3, CORNICE - .1), (MU1 - .3, V0 + .3, CORNICE - .1),
         (MU1 - .3, V1 - .3, CORNICE - .1), (U0 + .3, V1 - .3, CORNICE - .1))
    # balustrade: top/bottom rails + balusters on west/north/south
    for name in ("west", "north", "south"):
        a, b = es[name]
        B.strip(a, b, BALUSTRADE - .18, BALUSTRADE, "trim", 0.22, ref=CTR)
        B.strip(a, b, CORNICE + .08, CORNICE + .24, "trim", 0.22, ref=CTR)
        n, L = B.outward(a, b, ref=CTR)
        count = int(L / 0.55)
        for i in range(count + 1):
            t = i / count
            B.rect(a, b, t, 0.13, CORNICE + .24, BALUSTRADE - .18, "trim", 0.22, ref=CTR)
        for t in (0.02, 0.25, 0.5, 0.75, 0.98):  # balustrade piers
            B.rect(a, b, t, 0.55, CORNICE, BALUSTRADE + .05, "trim", 0.24, ref=CTR)

    def bay(edge, t, door=False):
        """One bay: tall arched 9/9 window (or door) + paired upper windows."""
        a, b = edge
        n, L = B.outward(a, b, ref=CTR)
        if door:
            B.arch(a, b, t, 2.0, 0.95, 4.85, ref=CTR)
            B.door(a, b, t, w=1.7, h0=0.95, h1=3.55, ref=CTR)
            B.disc(a, b, t, 1.55, 4.18, "accent", 0.10, ref=CTR)   # fanlight
            for s in (-1, 1):  # sidelights
                B.window(a, b, t + s * 1.25 / L, 0.42, 1.15, 3.45, ref=CTR)
            B.steps(a, b, t, w=3.4, top=0.95, nsteps=5, ref=CTR)
            for s in (-1, 1):  # concrete urns flanking door
                cx = a[0] + (b[0] - a[0]) * (t + s * 2.1 / L) + n[0] * 1.15
                cy = a[1] + (b[1] - a[1]) * (t + s * 2.1 / L) + n[1] * 1.15
                B.column([cx, cy], 0.34, 0.0, 0.75, mat="trim", seg=10)
                B.column([cx, cy], 0.42, 0.75, 1.05, mat="trim", seg=10)
        else:
            B.arch(a, b, t, 1.85, 1.35, 4.85, ref=CTR)
            for dt in (-0.46, 0.0, 0.46):  # nine-light sash divisions
                B.rect(a, b, t + dt / L, 0.06, 1.35, 4.45, "trim", 0.10, ref=CTR)
            B.rect(a, b, t, 1.8, 2.85, 2.95, "trim", 0.10, ref=CTR)
            B.rect(a, b, t, 2.1, 1.02, 1.28, "wall", 0.12, ref=CTR)  # brickwork below
        # paired second-floor windows
        for s in (-1, 1):
            B.window(a, b, t + s * 0.56 / L, 0.82, 5.90, 7.85, ref=CTR)
        B.rect(a, b, t, 2.45, 8.02, 8.20, "trim", 0.10, ref=CTR)     # lintel band
        # basement window
        if not door:
            B.window(a, b, t, 1.0, 0.22, 0.78, ref=CTR)

    # west front: symmetrical 5 bays, center door (photo p.1)
    for i, t in enumerate((0.12, 0.31, 0.5, 0.69, 0.88)):
        bay(es["west"], t, door=(i == 2))
    # corbelled pilasters between front bays
    a, b = es["west"]
    for t in (0.025, 0.215, 0.405, 0.595, 0.785, 0.975):
        B.rect(a, b, t, 0.62, 1.08, 8.48, "wall", 0.14, ref=CTR)
        B.rect(a, b, t, 0.80, 8.05, 8.48, "wall", 0.18, ref=CTR)  # corbelled capital
    # north + south sides of main block: 4 bays each (photos pp.7,9)
    for name in ("north", "south"):
        for t in (0.14, 0.38, 0.62, 0.86):
            bay(es[name], t)
        a, b = es[name]
        for t in (0.02, 0.26, 0.5, 0.74, 0.98):
            B.rect(a, b, t, 0.62, 1.08, 8.48, "wall", 0.14, ref=CTR)
            B.rect(a, b, t, 0.80, 8.05, 8.48, "wall", 0.18, ref=CTR)

    # ---------- southeast one-story rear wing (photo p.5) ----------
    se_ctr = T((MU1 + U1) / 2, V0 / 2)
    se = walls(MU1, U1, V0, 0.0, 5.9, se_ctr)
    for a, b in se.values():
        B.strip(a, b, 0.0, 0.9, "wall", 0.06, ref=se_ctr)
        B.strip(a, b, 5.9, 6.2, "wall", 0.14, ref=se_ctr)      # brick parapet
        B.strip(a, b, 6.08, 6.2, "trim", 0.20, ref=se_ctr)
    quad("roof", (MU1 + .2, V0 + .2, 5.85), (U1 - .2, V0 + .2, 5.85),
         (U1 - .2, -0.2, 5.85), (MU1 + .2, -0.2, 5.85))
    a, b = se["south"]  # two large arched windows + slotted parapet (p.5)
    for t in (0.32, 0.68):
        B.arch(a, b, t, 2.1, 1.3, 4.9, ref=se_ctr)
        B.rect(a, b, t, 0.07, 1.3, 4.5, "trim", 0.10, ref=se_ctr)
        B.rect(a, b, t, 2.0, 2.9, 3.0, "trim", 0.10, ref=se_ctr)
    for i in range(9):  # parapet slots
        B.rect(a, b, 0.08 + i * 0.105, 0.32, 5.98, 6.14, "accent", 0.16, ref=se_ctr)
    a, b = se["east"]   # plain east wall, arched door (photo p.3)
    B.arch(a, b, 0.72, 1.25, 0.35, 3.35, ref=se_ctr)
    B.door(a, b, 0.72, w=1.05, h0=0.35, h1=2.55, ref=se_ctr)
    B.window(a, b, 0.30, 1.1, 2.2, 4.2, ref=se_ctr)
    # concrete access ramp along south rear (text) - simplified slab + rail
    box("trim", MU1 + 3.2, V0 - 0.82, 7.5, 1.65, 0.0, 0.55)
    ra, rb = seg(MU1 - 0.4, V0 - 1.62, MU1 + 6.8, V0 - 1.62)
    B.strip(ra, rb, 0.95, 1.05, "trim", 0.0, ref=T(MU1, 0))

    # ---------- northeast plain two-story rear block (photo p.11) ----------
    ne_ctr = T((MU1 + U1) / 2, V1 / 2)
    ne = walls(MU1, U1, 0.0, V1, 8.3, ne_ctr)
    for a, b in ne.values():
        B.strip(a, b, 8.3, 8.6, "wall", 0.14, ref=ne_ctr)      # brick parapet, no balustrade
        B.strip(a, b, 8.48, 8.6, "trim", 0.20, ref=ne_ctr)
    quad("roof", (MU1 + .2, 0.2, 8.25), (U1 - .2, 0.2, 8.25),
         (U1 - .2, V1 - .2, 8.25), (MU1 + .2, V1 - .2, 8.25))
    a, b = ne["north"]  # large garage bay (text) + small upper windows
    B.rect(a, b, 0.62, 3.6, 0.05, 3.15, "trim", 0.06, ref=ne_ctr)
    B.rect(a, b, 0.62, 3.35, 0.12, 3.0, "accent", 0.09, ref=ne_ctr)
    for h in (0.85, 1.6, 2.35):
        B.rect(a, b, 0.62, 3.35, h, h + 0.07, "trim", 0.11, ref=ne_ctr)
    for t in (0.22, 0.62):
        B.window(a, b, t, 1.1, 5.6, 7.5, ref=ne_ctr)
    B.window(a, b, 0.22, 1.1, 1.6, 3.6, ref=ne_ctr)
    B.door(a, b, 0.90, w=1.05, h0=0.95, h1=3.3, ref=ne_ctr, transom_h=0.4)  # non-original north entrance
    B.steps(a, b, 0.90, w=1.8, top=0.95, nsteps=4, ref=ne_ctr)
    a, b = ne["east"]   # plain rear wall, few windows (inferred)
    for t in (0.3, 0.7):
        B.window(a, b, t, 1.1, 5.6, 7.5, ref=ne_ctr)
        B.window(a, b, t, 1.1, 1.8, 3.8, ref=ne_ctr)
    return B

def main():
    B = build()
    write_model(REF, "Federal Building", GERS, B,
                [0.68, 0.53, 0.42, 1],   # buff-red brick (B/W photos light tone)
                [0.30, 0.29, 0.28, 1],   # asphalt flat roof
                [0.15, 0.19, 0.23, 1],   # dark glass / doors
                CORNICE, BALUSTRADE,
                "Manual model from nomination Section 7 + Photos PDF pp.1,3,5,7,9,11; "
                "5-bay west front, cornice 9.4m, balustrade 10.05m (Overture 9.16m). "
                "FOOTPRINT MISMATCH: 41x29m rectangle merges 1917 main block with "
                "rear additions; main/SE-wing/NE-block division inferred from "
                "photos. No generic generator, no photo textures.",
                texture="brick")

if __name__ == "__main__":
    main()
