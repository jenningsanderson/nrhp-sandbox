#!/usr/bin/env python3
"""Fairview Inn, Talkeetna (82004905). Evidence: 'two-story frame roadhouse-inn originally square, measuring 36 by 36 feet. A 12 by 20 foot addition... added to the north side'; 'medium-hipped pyramid roof with flat center, single center chimney' 'north and south facades each have four double-hung sash windows on second story; east/west three; ground floor paired windows with door between on south/east' Photo p.1: white siding two-story block, hip roof, FAIRVIEW INN sign band, lower annex at right, entry hood
Match: named The Fairview Inn at 1.5m, 338m2/28.5x18.2m vs documented 36x36ft + 12x20ft addition (~143m2): footprint too-big/merged with bar annex, documented inn modeled inside it. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "82004905"; NAME = 'Fairview Inn'
GERS = "3db2fa7b-55e9-42eb-bdd8-56eb3b3c8624"
ANG = 115.2; EAVE = 6.4; TOTAL = 9.2
WALL = [0.87, 0.85, 0.8, 1]; ROOF = [0.48, 0.47, 0.45, 1]; ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "clapboard"
ANCHOR = (-150.1133432888889, 62.32336442222223)
WKB = "0106000000020000000103000000010000000a000000ef642607a2c362c0491fa97466294f40d4145c07a2c362c0f6b0bc5065294f40576cdd17a1c362c061f1e54f65294f40d1dbe918a1c362c0340f60915f294f40cf7701409fc362c09f4f89905f294f402068603f9fc362c00f9d9e7763294f40bdc458a69fc362c00f9d9e7763294f40f364eda59fc362c01fa0fb7266294f4022140088a0c362c01fa0fb7266294f40ef642607a2c362c0491fa97466294f4001030000000100000005000000584403679fc362c0701c1dfc69294f40feb04a8ea0c362c0356090f469294f4081334289a0c362c0137c783b67294f40f616c5619fc362c04e38054367294f40584403679fc362c0701c1dfc69294f40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '3db2fa7b-55e9-42eb-bdd8-56eb3b3c8624', 'version': 2, 'outline': [[-150.1135288, 62.3234392], [-150.1135289, 62.3234044], [-150.1134147, 62.3234043], [-150.1134152, 62.323229], [-150.1131897, 62.3232289], [-150.1131894, 62.323348], [-150.1132385, 62.323348], [-150.1132383, 62.323439], [-150.1133461, 62.323439], [-150.1135288, 62.3234392]]},
]
U0, U1, V0, V1 = -5.5, 5.5, -5.5, 5.5  # main block, footprint UV metres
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
    seg_walls(s, -5.5, 5.5, -5.5, 5.5, 0, 6.4)
    s.roof_hip(-5.5,5.5,-5.5,5.5,6.4,9.0,4.3,over=0.35); s.box(-1.35,1.35,-1.35,1.35,8.95,9.18,'roof')  # flat-centre hip
    seg_walls(s, 5.5, 9.2, -3.0, 3.0, 0, 3.4)
    s.roof_gable(5.5,9.2,-3.0,3.0,3.4,5.2,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.16, 0.32, 0.68, 0.84]: s.win(((U0,V1),(U1,V1)),t,1.0,1.1,2.8,'rect')  # paired, door between
    for t in [0.16, 0.32, 0.68, 0.84]: s.win(((U1,V0),(U0,V0)),t,1.0,1.1,2.8,'rect')
    for t in [0.22, 0.78]: s.win(((U1,V0),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.22, 0.78]: s.win(((U0,V1),(U0,V0)),t,1.0,1.1,2.8,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U1,V1)),t,1.0,4.4,6.1000000000000005,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,4.4,6.1000000000000005,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,4.4,6.1000000000000005,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,4.4,6.1000000000000005,'rect')
    # === stage 5 fix (judge HELD 3.5/3.0/3.5/3.5/2.0 = 3.10): paired ground-floor windows flanking centre door (overlap removed), flat-centre hip roof; footprint too-big kept, annex orientation unverified ===
    # === stage 3: materials/refinement (as amended by stage 5) ===
    s.win(((U0,V1),(U1,V1)),0.5,1.3,0.1,2.7,'door'); s.box(-1.6,1.6,V1,V1+0.15,3.3,4.1,'trim'); s.box(-1.2,1.2,V1,V1+1.0,2.85,3.05,'roof'); s.chimney(0,0,8.8,10.0)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint too-big"}))
