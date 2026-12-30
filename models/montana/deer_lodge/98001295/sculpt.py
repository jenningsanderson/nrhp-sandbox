#!/usr/bin/env python3
"""MANUAL bespoke: Matheson, Duncan, House (98001295), Anaconda, 1917.
Read Section 7 + Photos pp.1,3 (captions 2,4; p.3 is the garage, not modeled).
Evidence: 1.5-story side-gable Bungalow Craftsman, rectangular plan, concrete
foundation/full basement, original wood clapboard, wood-shingle roof, engaged
front porch with rectangular wood columns on piers (east end enclosed with
multi-light windows), French doors (12 lights each) sheltered by porch flanked
by 6-over-1 windows, exposed rafter tails, knee braces, shed-roofed dining
pop-out on east elevation on three large wood brackets (9-over-1 flanked by
6-over-1), exterior brick fireplace chimney on east wall, interior brick
chimney piercing north roof slope, prominent front-gabled dormer (vergeboard,
three short 6-over-1), large rear gabled dormer (four 9-over-1), wood molding
delineating levels on east/west gable ends, 6-light/3-panel front door,
rear door + shed bay + c.1985 deck.
Photo p.1 (view to NW, camera SE): steep front roof slope, dormer left of
centre, porch across front with big multi-light grid at enclosed east end,
tall exterior chimney at east gable, small interior chimney behind ridge.
ORIENTATION: Overture footprint is 15.7 x 10.5 m with long axis NNE-SSW.
Text compass (front south / east pop-out / north dormer) is therefore read
rotated: front = long ESE facade, 'east' gable end = NNE short end, rear =
WNW long facade, 'west' gable = SSW short end. Ridge along long axis,
span 10.5 m. Local u: SSW->NNE along front (0..15.74), v: inward WNW
(0..10.52). Front porch engaged within footprint (back wall recessed).
Heights: eave 3.55, ridge 7.6 by photo proportion/span pitch; ML height
3.82 is not eave-to-ridge. Exterior chimney 8.3.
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
 {'gersId':'f87f73d4-41be-4113-8b0c-c358b245d1cd','version':4,
  'outline':[[-112.9706403,46.1314112],[-112.9705083,46.1313877],[-112.9704573,46.1315256],[-112.9705894,46.1315491],[-112.9706403,46.1314112]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "98001295", "f87f73d4-41be-4113-8b0c-c358b245d1cd"
# front edge pts[1]->pts[2]; EU along front, EV inward
ORIGIN = (3.13, -8.92); EU = (0.2497, 0.9683); EV = (-0.9683, 0.2497)
W, D = 15.74, 10.52          # front length, depth
EAVE, RIDGE = 3.55, 7.6

def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0],
                     ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- main walls (front wall recessed behind engaged porch u 0.8..12.6)
    faces = {
        "front_e": S(12.6, 0, W, 0), "front_w": S(0, 0, 0.8, 0),
        "porch_back": S(0.8, 1.9, 12.6, 1.9),
        "east_gable": S(W, 0, W, D), "rear": S(W, D, 0, D),
        "west_gable": S(0, D, 0, 0),
    }
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.05)       # concrete foundation
    # porch side cheeks + floor + piers/columns
    for u in (0.8, 12.6):
        seg = S(u, 0, u, 1.9); B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
    a, bb, c, d = T(0.8, -0.1), T(12.6, -0.1), T(12.6, 1.9), T(0.8, 1.9)
    g.quad("trim", P(a, 0.42), P(bb, 0.42), P(c, 0.42), P(d, 0.42), u=4, v=1, normal=[0, 1, 0])
    for u in (1.1, 4.0, 6.9, 9.8, 12.3):                    # rectangular columns on piers
        p = T(u, 0.28); yaw = math.atan2(-EU[1], EU[0])
        g.box("trim", [p[0], 0.55, -p[1]], [0.52, 1.1, 0.52], yaw=yaw)       # pier
        g.box("trim", [p[0], (1.1 + 3.15) / 2, -p[1]], [0.30, 2.05, 0.30], yaw=yaw)
        g.box("trim", [p[0], 3.22, -p[1]], [0.46, 0.16, 0.46], yaw=yaw)      # capital
    # porch beam + railing between piers (west/centre bays; east bay enclosed)
    seg = S(0.8, 0.28, 12.6, 0.28); B.strip(seg[0], seg[1], 3.15, 3.42, "trim", 0.02)
    seg = S(0.8, 0.28, 8.3, 0.28); B.strip(seg[0], seg[1], 0.95, 1.05, "trim", 0.02)
    for i in range(14):
        u = 1.0 + i * 0.52; p = T(u, 0.28)
        g.box("trim", [p[0], 0.72, -p[1]], [0.06, 0.55, 0.06])
    # enclosed east end of porch: multi-light grid (photo centre-right)
    seg = S(8.6, 0.30, 12.45, 0.30)
    B.wall(seg[0], seg[1], 3.15, "wall", 0.42, 0)
    B.rect(seg[0], seg[1], 0.5, 3.45, 1.15, 3.0, mat="accent", mullions=7)
    # steps at west-centre bay (photo left)
    seg = S(0.8, 0, 12.6, 0); B.steps(seg[0], seg[1], (2.55 - 0.8) / 11.8, w=1.9, top=0.42, n=3)
    # --- roof: steep side gable, ridge along u at v=D/2, wide eaves
    rv = D / 2
    B.roof_quad("roof", (T(-0.55, -0.65), EAVE - 0.12), (T(W + 0.55, -0.65), EAVE - 0.12),
                (T(W + 0.55, rv), RIDGE), (T(-0.55, rv), RIDGE))
    B.roof_quad("roof", (T(W + 0.55, D + 0.65), EAVE - 0.12), (T(-0.55, D + 0.65), EAVE - 0.12),
                (T(-0.55, rv), RIDGE), (T(W + 0.55, rv), RIDGE))
    for u in (0, W):                                          # gable triangles
        g.triangle("wall", P(T(u, 0), EAVE), P(T(u, D), EAVE), P(T(u, rv), RIDGE))
        seg = S(u, 0, u, D); B.strip(seg[0], seg[1], 3.28, 3.42, "trim", 0.06)  # level molding
    # exposed rafter tails + knee braces at gable eaves
    for v in (-0.45, D + 0.45):
        for i in range(16):
            u = 0.4 + i * 0.95; p = T(u, v)
            g.box("trim", [p[0], EAVE - 0.22, -p[1]], [0.09, 0.14, 0.55],
                  yaw=math.atan2(-EU[1], EU[0]))
    for u, v in [(0.25, -0.3), (W - 0.25, -0.3), (0.25, D + 0.3), (W - 0.25, D + 0.3)]:
        p = T(u, v); g.box("trim", [p[0], EAVE - 0.55, -p[1]], [0.14, 0.9, 0.14],
                           yaw=math.atan2(-EU[1], EU[0]))
    # --- dormers: front (3 short windows) + rear (4 windows), gabled, vergeboard
    def dormer(uc, width, front_v, sign, nwin):
        # sign -1 front (faces -v), +1 rear (faces +v); face plane at front_v
        u0, u1 = uc - width / 2, uc + width / 2
        base, top_wall, peak = 3.7, 5.95, 7.0
        seg = S(u0, front_v, u1, front_v)
        B.wall(seg[0], seg[1], top_wall, "wall", base - 0.6, 0)
        g.triangle("wall", P(T(u0, front_v), top_wall), P(T(u1, front_v), top_wall),
                   P(T(uc, front_v), peak))
        for i in range(nwin):
            uu = uc + (i - (nwin - 1) / 2) * (width / (nwin + 0.4))
            B.rect(seg[0], seg[1], (uu - u0) / width, 0.62, 4.55, 5.65, mullions=1)
        # cheeks + gabled dormer roof running back into main slope
        back_v = front_v - sign * 2.6
        for u in (u0, u1):
            seg2 = S(u, front_v, u, back_v); B.wall(seg2[0], seg2[1], top_wall, "wall", base, 0)
        B.roof_quad("roof", (T(u0 - 0.28, front_v + sign * 0.35), top_wall),
                    (T(uc, front_v + sign * 0.35), peak + 0.08),
                    (T(uc, back_v), peak + 0.55), (T(u0 - 0.28, back_v), top_wall + 0.45))
        B.roof_quad("roof", (T(uc, front_v + sign * 0.35), peak + 0.08),
                    (T(u1 + 0.28, front_v + sign * 0.35), top_wall),
                    (T(u1 + 0.28, back_v), top_wall + 0.45), (T(uc, back_v), peak + 0.55))
    dormer(5.9, 3.6, 0.95, -1, 3)
    dormer(7.6, 4.0, D - 1.05, +1, 4)
    # --- front porch-back fenestration: French doors flanked by 6-over-1,
    #     9-over-1 + 6-over-1 + awning + 6-light door on south wall
    pb = faces["porch_back"]
    def at(seg, u, u_start, length): return (u - u_start) / length
    B.door(pb[0], pb[1], at(pb, 5.6, 0.8, 11.8), w=1.7, h0=0.45, h1=2.75, double=True, transom=False)
    for u in (3.9, 7.3):
        B.rect(pb[0], pb[1], at(pb, u, 0.8, 11.8), 0.85, 1.05, 2.75, mullions=1)
    B.rect(pb[0], pb[1], at(pb, 9.6, 0.8, 11.8), 0.9, 1.05, 2.75, mullions=1)
    B.rect(pb[0], pb[1], at(pb, 11.0, 0.8, 11.8), 0.8, 1.9, 2.6, mullions=0)   # awning
    B.door(pb[0], pb[1], at(pb, 2.0, 0.8, 11.8), w=0.95, h0=0.45, h1=2.6, transom=False)
    fe = faces["front_e"]
    B.rect(fe[0], fe[1], 0.45, 0.9, 1.05, 2.75, mullions=1)
    # --- east gable end (u=W): pop-out, exterior chimney, windows
    eg = faces["east_gable"]  # v 0..D
    # shed-roofed pop-out centred v=5.3, projecting +u, on 3 brackets
    pu0, pu1 = W, W + 0.85; pv0, pv1 = 3.6, 7.0
    seg = S(pu1, pv0, pu1, pv1); B.wall(seg[0], seg[1], 3.05, "wall", 0.75, 0)
    for v in (pv0, pv1):
        seg2 = S(pu0, v, pu1, v); B.wall(seg2[0], seg2[1], 3.05, "wall", 0.75, 0)
    B.roof_quad("roof", (T(pu0 - 0.1, pv0 - 0.25), 3.45), (T(pu0 - 0.1, pv1 + 0.25), 3.45),
                (T(pu1 + 0.3, pv1 + 0.25), 3.0), (T(pu1 + 0.3, pv0 - 0.25), 3.0))
    B.rect(seg[0], seg[1], 0.5, 1.05, 1.25, 2.8, mullions=1)          # 9-over-1 centre
    for t in (0.16, 0.84):
        B.rect(seg[0], seg[1], t, 0.7, 1.25, 2.8, mullions=0)         # flanking 6-over-1
    for v in (4.0, 5.3, 6.6):                                          # large brackets
        p = T(W + 0.42, v); g.box("trim", [p[0], 0.62, -p[1]], [0.85, 0.5, 0.16],
                                  yaw=math.atan2(-EU[1], EU[0]))
    # exterior brick fireplace chimney, south end of east wall
    p = T(W + 0.42, 1.55); yaw = math.atan2(-EU[1], EU[0])
    g.box("accent", [p[0], 4.15, -p[1]], [0.8, 8.3, 1.0], yaw=yaw)
    g.box("trim", [p[0], 8.18, -p[1]], [0.95, 0.28, 1.15], yaw=yaw)
    B.rect(eg[0], eg[1], 2.85 / D, 0.65, 1.5, 2.5, mullions=0)        # fixed flanking chimney
    B.rect(eg[0], eg[1], 8.9 / D, 0.9, 1.05, 2.75, mullions=1)        # 9-over-1 north end
    for v in (4.35, 6.2):                                              # gable pair
        B.rect(eg[0], eg[1], v / D, 0.8, 4.35, 5.75, mullions=1)
    for v in (2.2, 8.35):                                              # gable awning windows
        B.rect(eg[0], eg[1], v / D, 0.7, 4.5, 5.15, mullions=0)
    # --- west gable end (u=0)
    wg = faces["west_gable"]  # v D..0 (seg from (0,D) to (0,0))
    def atv(v): return (D - v) / D
    for v in (3.6, 4.9, 7.6):
        B.rect(wg[0], wg[1], atv(v), 0.85, 1.05, 2.75, mullions=1)
    B.rect(wg[0], wg[1], atv(9.2), 0.65, 1.5, 2.5, mullions=0)
    B.rect(wg[0], wg[1], atv(5.26), 0.85, 4.35, 5.8, mullions=1)
    B.rect(wg[0], wg[1], atv(7.1), 0.9, 4.35, 5.75, mullions=1)
    B.rect(wg[0], wg[1], atv(3.4), 0.65, 4.5, 5.3, mullions=0)
    # --- rear (v=D): door west end, shed bay east of it, deck, windows
    r = faces["rear"]  # u W..0
    def atr(u): return (W - u) / W
    B.door(r[0], r[1], atr(1.8), w=0.95, h0=0.55, h1=2.65, transom=False)
    seg = S(3.1, D + 0.7, 5.3, D + 0.7); B.wall(seg[0], seg[1], 2.95, "wall", 0.7, 0)
    for u in (3.1, 5.3):
        seg2 = S(u, D, u, D + 0.7); B.wall(seg2[0], seg2[1], 2.95, "wall", 0.7, 0)
    B.roof_quad("roof", (T(2.9, D - 0.1), 3.35), (T(5.5, D - 0.1), 3.35),
                (T(5.5, D + 0.95), 2.9), (T(2.9, D + 0.95), 2.9))
    B.rect(seg[0], seg[1], 0.5, 1.5, 1.2, 2.65, mullions=0)           # modern fixed window
    for u in (8.6, 11.2, 13.8):
        B.rect(r[0], r[1], atr(u), 0.9, 1.05, 2.75, mullions=1)
    a, bb, c, d = T(0.6, D), T(3.2, D), T(3.2, D + 1.7), T(0.6, D + 1.7)   # c.1985 deck
    g.quad("trim", P(a, 0.55), P(bb, 0.55), P(c, 0.55), P(d, 0.55), u=2, v=1, normal=[0, 1, 0])
    # interior brick chimney piercing north (rear) slope
    p = T(3.9, 6.6); g.box("accent", [p[0], 6.9, -p[1]], [0.8, 3.0, 0.8], yaw=yaw)
    g.box("trim", [p[0], 8.3, -p[1]], [0.95, 0.25, 0.95], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Matheson, Duncan, House", GERS, B,
                [0.83, 0.79, 0.68, 1], [0.33, 0.31, 0.29, 1], [0.42, 0.27, 0.20, 1],
                EAVE, 8.3,
                "Manual bespoke from S7+Photos p.1 viewed (p.3 garage not modeled). "
                "1.5-story side-gable Craftsman bungalow, clapboard, engaged porch with "
                "rectangular columns on piers + enclosed multi-light east end, front dormer "
                "3 windows, rear dormer 4, east pop-out on brackets, exterior+interior brick "
                "chimneys. Footprint 15.7x10.5m long axis NNE-SSW; text compass read rotated "
                "(front=ESE long facade). Eave 3.55 ridge 7.6 chimney 8.3 by photo/span. "
                "No generator, no photo textures.",
                texture="clapboard")
