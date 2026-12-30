#!/usr/bin/env python3
"""MANUAL bespoke: Swiftcurrent Fire Lookout (86003694), 1936, Glacier NP.
Read nomination text (Architectural Description + 1995 interior addendum)
and Photos PDF pp.1,3 (exteriors),5,7 (interiors); captions pp.2,4,6,8.
Evidence: two-story 14x14 ft square plan; first floor coursed ashlar stone
gathered locally; sloping walls to second story of heavy 2x8 timber;
vertical framing with glass panels (2'5"x4'6") on four sides; pairs of
large two-light windows dominate; gable roof heavy timber framing with
flagstone-and-mortar surface; standard 14x14 house on a 10-ft tower.
Photos: battered/stepped stone base about as tall as cab, board-shuttered
window pairs, wide eaves, slatted frieze under eave, guy wires from roof
corners to summit anchors, stone steps to door face.
Footprint: Overture/OSM square side 4.92 m (cab 4.27 m + stone base),
rotated ~10 deg; used as stone-base outline, cab inset to 14 ft.
Heights: stone base 3.0 m (10 ft tower), cab eave 5.55 m, ridge 6.72 m.
Manifest 3.0/4.2 m area-default rejected (flagged in review).
Local axes from footprint edges; u along NW edge, v toward SE.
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
 {'gersId':'f555ad2a-136e-42c1-b0c4-f555b8c33b7d','version':5,
  'outline':[[-113.7670066,48.7856095],[-113.767018,48.7855656],[-113.7669523,48.7855583],[-113.766941,48.7856021],[-113.7670066,48.7856095]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "86003694", "f555ad2a-136e-42c1-b0c4-f555b8c33b7d"
BASE_H, EAVE, RIDGE = 3.0, 5.55, 6.72
CAB = 2.135          # 14 ft / 2
BASE_BOT, BASE_TOP = 2.46, 2.28   # battered stone base half-widths

def build():
    pts, b = footprint(GERS)
    # local axes: u along first footprint edge (NW side), v perpendicular inward
    e = [pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]]
    L = math.hypot(*e); EU = (e[0] / L, e[1] / L)
    EV = (-EU[1], EU[0])
    if EV[0] * (0 - pts[0][0]) + EV[1] * (0 - pts[0][1]) < 0:
        EV = (-EV[0], -EV[1])
    def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    corners = [T(-CAB, -CAB), T(CAB, -CAB), T(CAB, CAB), T(-CAB, CAB)]
    B = Builder(corners); g = B.g

    # --- battered coursed-ashlar stone base (roof mat = grey stone) ---
    bot = [T(-BASE_BOT, -BASE_BOT), T(BASE_BOT, -BASE_BOT),
           T(BASE_BOT, BASE_BOT), T(-BASE_BOT, BASE_BOT)]
    top = [T(-BASE_TOP, -BASE_TOP), T(BASE_TOP, -BASE_TOP),
           T(BASE_TOP, BASE_TOP), T(-BASE_TOP, BASE_TOP)]
    for k in range(4):
        a, bb = bot[k], bot[(k + 1) % 4]
        c, d = top[(k + 1) % 4], top[k]
        g.quad("roof", P(a, 0), P(bb, 0), P(c, BASE_H), P(d, BASE_H), u=3, v=2)
        # ashlar course lines: thin dark strips following the batter
        for i in range(1, 6):
            h = BASE_H * i / 6
            hw = BASE_BOT + (BASE_TOP - BASE_BOT) * i / 6
            seg = [T(-hw, -hw), T(hw, -hw), T(hw, hw), T(-hw, hw)]
            B.strip(seg[k], seg[(k + 1) % 4], h - 0.03, h + 0.03, "wall", 0.02)
        # vertical joints, staggered per course (short accent ticks)
        for i in range(6):
            h0 = BASE_H * i / 6; hw = BASE_BOT + (BASE_TOP - BASE_BOT) * (i + .5) / 6
            seg = [T(-hw, -hw), T(hw, -hw), T(hw, hw), T(-hw, hw)]
            for t in (0.22, 0.5, 0.78):
                tt = t + (0.07 if i % 2 else -0.07)
                B.rect(seg[k], seg[(k + 1) % 4], tt, 0.045, h0 + 0.04,
                       h0 + BASE_H / 6 - 0.04, mat="wall", trim=False, mullions=0)
    # ledge slab at cab floor (catwalk remnant / base cap)
    led = [T(-2.42, -2.42), T(2.42, -2.42), T(2.42, 2.42), T(-2.42, 2.42)]
    for k in range(4):
        B.wall(led[k], led[(k + 1) % 4], BASE_H + 0.12, "roof", BASE_H - 0.05, 0)
    g.quad("roof", P(led[0], BASE_H + 0.12), P(led[1], BASE_H + 0.12),
           P(led[2], BASE_H + 0.12), P(led[3], BASE_H + 0.12), u=3, v=3, normal=[0, 1, 0])

    # --- timber cab: walls, corner posts, sill/head beams ---
    faces = {"nw": S(-CAB, -CAB, CAB, -CAB), "ne": S(CAB, -CAB, CAB, CAB),
             "se": S(CAB, CAB, -CAB, CAB), "sw": S(-CAB, CAB, -CAB, -CAB)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", BASE_H, 0)
        B.strip(seg[0], seg[1], BASE_H + 0.12, BASE_H + 0.42, "accent", 0.05)  # sill beam
        B.strip(seg[0], seg[1], EAVE - 0.42, EAVE, "accent", 0.05)             # head beam/frieze
        # slatted frieze under eave (photo): vertical trim ticks on dark band
        for i in range(13):
            B.rect(seg[0], seg[1], (i + .5) / 13, 0.09, EAVE - 0.38, EAVE - 0.04,
                   mat="trim", trim=False, mullions=0)
    for u, v in [(-CAB, -CAB), (CAB, -CAB), (CAB, CAB), (-CAB, CAB)]:
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("accent", [c[0], (BASE_H + EAVE) / 2, -c[1]], [0.24, EAVE - BASE_H, 0.24], yaw=yaw)

    # window pairs on every face (2'5" x 4'6" glass, two-light awning);
    # door replaces one window on SE face (photo p.3 stone steps)
    for name, seg in faces.items():
        for t in (0.28, 0.72):
            if name == "se" and t == 0.28:
                continue
            B.rect(seg[0], seg[1], t, 1.28, BASE_H + 0.50, BASE_H + 2.14, mullions=1)
            # board shutter folded flat beside window (photos show shutters)
            B.rect(seg[0], seg[1], t + 0.20, 0.34, BASE_H + 0.50, BASE_H + 2.14,
                   mat="roof", trim=False, mullions=0)
    seg = faces["se"]
    B.door(seg[0], seg[1], 0.28, w=0.95, h0=BASE_H + 0.12, h1=BASE_H + 2.05, transom=False)
    # stone steps up the base to the door (stepped blocks, photo p.3)
    yaw = math.atan2(-EU[1], EU[0])
    for i in range(5):
        v = CAB + 0.28 + i * 0.34; h = BASE_H - i * 0.58
        c = T(-CAB + 2 * CAB * 0.28, v) if False else T(0.28 * 2 * CAB - CAB, v)
        # se face runs u=CAB..-CAB as t grows; door u = CAB-0.28*2*CAB
        c = T(CAB - 0.56 * CAB, v)
        g.box("roof", [c[0], h / 2, -c[1]], [1.15, h, 0.36], yaw=yaw)
    # basement storage door in stone base, SW face
    seg = faces["sw"]
    B.rect(seg[0], seg[1], 0.5, 0.85, 0.15, 1.95, mat="accent", mullions=0)

    # --- gable roof, flagstone surface, wide overhang, ridge along u ---
    # built in local coords: eave rectangle +-2.75 u, +-2.72 v
    RU, RV = 2.62, 2.70
    eave_c = [T(-RU, -RV), T(RU, -RV), T(RU, RV), T(-RU, RV)]
    ridge = [T(-RU, 0), T(RU, 0)]
    g.quad("roof", P(eave_c[0], EAVE), P(eave_c[1], EAVE), P(ridge[1], RIDGE), P(ridge[0], RIDGE), u=4, v=2)
    g.quad("roof", P(eave_c[2], EAVE), P(eave_c[3], EAVE), P(ridge[0], RIDGE), P(ridge[1], RIDGE), u=4, v=2)
    # flagstone course lines on slopes
    for sgn in (-1, 1):
        for i in range(1, 4):
            f = i / 4; vv = sgn * RV * (1 - f); h = EAVE + (RIDGE - EAVE) * f
            a, bb = T(-RU, vv), T(RU, vv)
            g.quad("accent", P(a, h), P(bb, h), P(bb, h + 0.03), P(a, h + 0.03), u=4, v=0.1)
    # gable ends (timber) + barge trim
    for u in (-CAB, CAB):
        g.triangle("wall", P(T(u, -CAB), EAVE - 0.02), P(T(u, CAB), EAVE - 0.02), P(T(u, 0), RIDGE - 0.12))
        B.rect(S(u, -CAB, u, CAB)[0], S(u, -CAB, u, CAB)[1], 0.5, 0.5,
               EAVE + 0.08, EAVE + 0.55, mat="accent", mullions=0)
    # eave brackets: small accent blocks under overhang
    for name, seg in faces.items():
        for i in range(5):
            t = (i + .5) / 5
            n, L = B.outward(seg[0], seg[1])
            cx = seg[0][0] + (seg[1][0] - seg[0][0]) * t + n[0] * 0.32
            cy = seg[0][1] + (seg[1][1] - seg[0][1]) * t + n[1] * 0.32
            g.box("accent", [cx, EAVE - 0.16, -cy], [0.13, 0.32, 0.13], yaw=yaw)

    # --- guy wires from roof corners to ground anchors (photos) ---
    for u, v in [(-RU, -RV), (RU, -RV), (RU, RV), (-RU, RV)]:
        a = T(u, v); bpt = T(u * 1.95, v * 1.95)
        d = [bpt[0] - a[0], bpt[1] - a[1]]; Ld = math.hypot(*d)
        perp = [-d[1] / Ld * 0.022, d[0] / Ld * 0.022]
        g.quad("accent",
               P([a[0] - perp[0], a[1] - perp[1]], EAVE + 0.05),
               P([a[0] + perp[0], a[1] + perp[1]], EAVE + 0.05),
               P([bpt[0] + perp[0], bpt[1] + perp[1]], 0.05),
               P([bpt[0] - perp[0], bpt[1] - perp[1]], 0.05), u=1, v=1)
        g.box("roof", [bpt[0], 0.09, -bpt[1]], [0.26, 0.18, 0.26], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Swiftcurrent Fire Lookout", GERS, B,
                [0.66, 0.59, 0.50, 1], [0.50, 0.47, 0.42, 1], [0.16, 0.15, 0.13, 1],
                EAVE, RIDGE,
                "Manual bespoke from nomination text + Photos pp.1,3,5,7 viewed. "
                "14x14ft timber cab, paired two-light windows all faces, board shutters, "
                "battered coursed-ashlar stone base 3.0m (10ft tower), flagstone gable roof "
                "wide eaves, guy wires. Eave 5.55m ridge 6.72m; manifest area-default "
                "3.0/4.2m rejected. Footprint square 4.92m = stone base, cab inset 4.27m. "
                "No generator, no photo textures.",
                texture="clapboard")
