#!/usr/bin/env python3
"""Campus Center, Anchorage (79000409). Evidence: Student Union 113ft square 2-story plus two 73ft-square 3-story dormitories, all 25ft tall, on podium, white stucco/precast, bronze glass vertical strips alternating white panels, free-standing square columns, flat roofs in common plane Photo: long low modern block, vertical fins/glass strips, flat roof
Match: candidate 1 named Atwood Center / Atwood North / Atwood South Residential Halls, 3710m2 polygon with courtyard hole at 0.7m; three-building complex modeled, flagged one-of-several; candidate 0 recreation hall rejected. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "79000409"; NAME = 'Campus Center'
GERS = "1583461a-8308-4e9f-80fa-6e827dd6aedd"
ANG = 99.7; EAVE = 7.6; TOTAL = 8.3
WALL = [0.88, 0.87, 0.84, 1]; ROOF = [0.5, 0.49, 0.47, 1]; ACCENT = [0.35, 0.26, 0.16, 1]; TEXTURE = "stucco"
ANCHOR = (-149.80363910526316, 61.19094886315789)
WKB = "01030000000200000014000000747b4963b4b962c0b2b8ffc874984e40aaa8b008b4b962c0f4797bc674984e40faaf181ab4b962c066b49fd67e984e402b8fc93db8b962c0ef3b86c77e984e40ddda7866b8b962c028b517d176984e408bc7a06ebbb962c05234c5d276984e408634cfb6bfb962c0117349d576984e407a13e8b8bfb962c0a0e238f06a984e4080f4a853b9b962c0b72407ec6a984e40ab03c534b8b962c0236530eb6a984e40d4827236b8b962c0335f14f362984e40d4f94be6b3b962c0a4a42ce862984e4077ff0efbb3b962c0a557b9066c984e40862ef2fcb3b962c081f167d36c984e40aa60f998b4b962c05772bad16c984e40ba9168b8b7b962c087f656c96c984e40ec3a0ac6b7b962c006e56cf074984e40233dfb80b6b962c0cafacdc474984e4062838593b4b962c01ef928c874984e40747b4963b4b962c0b2b8ffc874984e4009000000630f481db8b962c00d80023972984e4060a527d1b7b962c0e300553772984e40e94317d4b7b962c0f058220670984e40e5b67d8fbab962c03e528e1370984e405c188e8cbab962c031fac04472984e40361da622bab962c072bb3c4272984e40506d7022bab962c0e86f9dda74984e4099afdc1cb8b962c0bef0efd874984e40630f481db8b962c00d80023972984e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '1583461a-8308-4e9f-80fa-6e827dd6aedd', 'version': 3, 'outline': [[-149.80327, 61.191064], [-149.8032268, 61.1910637], [-149.8032351, 61.1913708], [-149.8037404, 61.191369], [-149.8037598, 61.191126], [-149.8041299, 61.1911262], [-149.8046526, 61.1911265], [-149.8046536, 61.1907635], [-149.8038729, 61.190763], [-149.8037361, 61.1907629], [-149.8037369, 61.1905197], [-149.8032104, 61.1905184], [-149.8032203, 61.1907967], [-149.8032212, 61.1908211], [-149.8032956, 61.1908209], [-149.8036768, 61.1908199], [-149.8036833, 61.1910687], [-149.8035283, 61.1910635], [-149.803293, 61.1910639], [-149.80327, 61.191064]]}]
U0, U1, V0, V1 = -17.0, 17.0, -28.0, 6.0  # main block, footprint UV metres
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model, P)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def seg_walls(s, u0, u1, v0, v1, h0, h1, sides="NESW", mat="wall"):
    """Walls in ~4m panels so renderers sort openings correctly."""
    if (u1 - u0) >= (v1 - v0):
        n = max(1, int((u1 - u0) / 4) + 1)
        for i in range(n):
            a, b = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "NS" or (c == "W" and i == 0) or (c == "E" and i == n - 1))
            s.walls(a, b, v0, v1, h0, h1, mat=mat, sides=sd)
    else:
        n = max(1, int((v1 - v0) / 4) + 1)
        for i in range(n):
            a, b = v0 + (v1 - v0) * i / n, v0 + (v1 - v0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "EW" or (c == "S" and i == 0) or (c == "N" and i == n - 1))
            s.walls(u0, u1, a, b, h0, h1, mat=mat, sides=sd)

def proud_windows(s, centre=(0, 0)):
    """Stage-5 lesson: openings as shallow proud boxes offset outward;
    flat polys were diagonal-clipped by centroid-sorted renderers."""
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door", "gothic"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        L = math.hypot(du, dv) or 1; tu, tv = du / L, dv / L
        nu, nv = tv, -tu
        if (cu - centre[0]) * nu + (cv - centre[1]) * nv < 0: nu, nv = -nu, -nv
        def bx(half_w, off, half_d, a, b, m):
            pts = [(cu + nu * (off + sn * half_d) + tu * st * half_w,
                    cv + nv * (off + sn * half_d) + tv * st * half_w)
                   for sn in (-1, 1) for st in (-1, 1)]
            c = [(pts[0], a), (pts[1], a), (pts[3], a), (pts[2], a),
                 (pts[0], b), (pts[1], b), (pts[3], b), (pts[2], b)]
            for f in ((3, 2, 6, 7), (1, 0, 4, 5), (2, 0, 4, 6), (1, 3, 7, 5), (7, 6, 5, 4)):
                s.B.g.quad(m, *[P(s.T(*c[i][0]), c[i][1]) for i in f])
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w / 2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win


install_panelization(Builder, [True, 1.7])  # panelized walls (painter-sort)


def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s)
    # === stage 1: footprint lock + massing ===
    pass  # cruciform massing rebuilt stage 5
    # === stage 2: openings/features ===
    # === stage 3: materials/refinement ===
    pass  # strips/podium rebuilt stage 5
    # === stage 5: judge fix (97ac642f) ===
    # cruciform formal plan: 113 ft square Student Union at the head,
    # two 73 ft square residence halls as opposite arms, all 25 ft high
    # with FLAT roofs in one common plane, on podium extensions.
    s.box(-20.0,20.0,-15.0,37.0,0,0.6,'trim')                    # union podium (+10 ft sides, +30 ft front/rear)
    s.box(-45.0,-17.0,-25.0,3.0,0,0.6,'trim'); s.box(17.0,45.0,-25.0,3.0,0,0.6,'trim')
    seg_walls(s,-17.0,17.0,-6.0,28.0,0.6,7.6); s.box(-17.4,17.4,-6.4,28.4,7.6,7.95,'roof')
    seg_walls(s,-42.0,-20.0,-22.0,0.0,0.6,7.6); s.box(-42.4,-19.6,-22.4,0.4,7.6,7.95,'roof')
    seg_walls(s,20.0,42.0,-22.0,0.0,0.6,7.6); s.box(19.6,42.4,-22.4,0.4,7.6,7.95,'roof')
    for (a,b,c,d) in ((-17,17,-6,28),(-42,-20,-22,0),(20,42,-22,0)):
        s.band(a,b,c,d,7.25,7.6,mat='trim',off=0.12)             # white fascia, common plane
    # monumental stair at the crossing, between the halls toward the union
    for k in range(7):
        s.box(-4.5,4.5,-19.5+k*1.9,-17.6+k*1.9,0,0.18+k*0.09,'trim')
    # free-standing SQUARE columns: stair-court facades + matching opposite row
    for i in range(9):
        u=-16.0+i*4.0
        s.box(u-0.26,u+0.26,-7.9,-7.38,0.6,7.6,'trim'); s.box(u-0.26,u+0.26,29.38,29.9,0.6,7.6,'trim')
    for (a,b) in ((-42.0,-20.0),(20.0,42.0)):
        for i in range(6):
            u=a+1.8+i*3.7; s.box(u-0.26,u+0.26,1.38,1.9,0.6,7.6,'trim')
        for i in range(5):
            v=-19.5+i*4.4; uu=-18.6 if a<0 else 18.6
            s.box(uu-0.26,uu+0.26,v-0.26,v+0.26,0.6,7.6,'trim')
    # projecting bronze-glass vertical strips alternating white precast panels
    for i in range(8):
        u=-14.0+i*4.0
        s.box(u-0.6,u+0.6,-6.22,-6.02,0.95,7.25,'accent'); s.box(u-0.6,u+0.6,28.02,28.22,0.95,7.25,'accent')
    for (a,b) in ((-42.0,-20.0),(20.0,42.0)):
        for i in range(5):
            u=a+3.4+i*3.9
            s.box(u-0.6,u+0.6,0.02,0.22,0.95,7.25,'accent'); s.box(u-0.6,u+0.6,-22.22,-22.02,0.95,7.25,'accent')
    # window rows between strips: union two floors, halls three
    for (h0,h1) in ((1.5,3.3),(4.5,6.3)):
        for i in range(7):
            u=-12.0+i*4.0; s.win(((-17.0,-6.0),(17.0,-6.0)),(u+17)/34,1.5,h0,h1)
    for (a,b) in ((-42.0,-20.0),(20.0,42.0)):
        for (h0,h1) in ((1.15,2.65),(3.55,5.05),(5.95,7.3)):
            for i in range(4):
                u=a+5.3+i*3.9; s.win(((a,0.0),(b,0.0)),(u-a)/22,1.4,h0,h1)
    s.win(((-17.0,-6.0),(17.0,-6.0)),0.5,2.6,0.65,3.4,'door')
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
