#!/usr/bin/env python3
"""Fourth Avenue Theatre (AHRS Site No. ANC-284), Anchorage (82001620). Evidence: Lathrop Building 86ft9in x 150ft, theatre 61ft8in wide x 130ft deep, Art Deco, 4-story pylon with vertical lettering, marquee, travertine ground floor Photos: streamlined theatre block, tall vertical 4TH AVENUE sign pylon, marquee, stepped massing
Match: candidate 0 (537m2/33.4x19.4m) at 17.4m chosen, Trapper Jack candidate rejected; documented Lathrop Building/theatre larger than footprint, flagged too-small. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "82001620"; NAME = 'Fourth Avenue Theatre (AHRS Site No. ANC-284)'
GERS = "b5bf6c3d-5195-4e3a-98e3-f67a10fa52f8"
ANG = 85.0; EAVE = 12.4; TOTAL = 17.2
WALL = [0.82, 0.78, 0.7, 1]; ROOF = [0.44, 0.42, 0.4, 1]; ACCENT = [0.55, 0.16, 0.14, 1]; TEXTURE = "stucco"
ANCHOR = (-149.89586062, 61.21831264)
WKB = "01030000000100000006000000e59d4319aabc62c0d6011077f59b4e401c2cf75dacbc62c08203b573f59b4e40690e5a59acbc62c0f83e0bf8eb9b4e40d6123ccfa9bc62c075bc13fdeb9b4e40a380a3d3a9bc62c06bc1e677f59b4e40e59d4319aabc62c0d6011077f59b4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'b5bf6c3d-5195-4e3a-98e3-f67a10fa52f8', 'version': 1, 'outline': [[-149.895764, 61.2184285], [-149.8960409, 61.2184281], [-149.8960387, 61.2181387], [-149.8957287, 61.2181393], [-149.8957308, 61.2184286], [-149.895764, 61.2184285]]}]
U0, U1, V0, V1 = -18.0, 10.0, -8.2, 8.2  # main block, footprint UV metres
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
    seg_walls(s, -18.0, 10.0, -8.2, 8.2, 0, 12.4)
    s.box(-18.25,10.25,-8.45,8.45,12.4,13.2,'roof')
    seg_walls(s, 10.0, 13.2, -2.2, 2.2, 0, 16.4)
    s.box(9.75,13.45,-2.45,2.45,16.4,17.2,'roof')
    # === stage 2: openings/features ===
    # === stage 3: materials/refinement ===
    s.box(13.2,13.45,-1.5,1.5,5.0,16.8,'accent'); pass  # marquee enlarged stage 5; s.win(((10.0,-8.2),(10.0,8.2)),0.5,2.6,0.1,3.4,'door'); s.band(U0,10.0,V0,V1,0,3.5,mat='trim',off=0.10); s.box(-18.0,10.0,V1,V1+0.25,12.0,12.45,'accent')
    # === stage 5: judge fix (97ac642f) ===
    # regular Deco bays: dark-glass windows in even rhythm, all elevations,
    # vertical piers between bays on the long sides (no red/irregular windows)
    for (h0,h1) in ((4.3,6.2),(7.6,9.5),(10.6,12.1)):
        for i in range(6):
            u=-15.7+i*4.65
            s.win(((U0,V1),(10.0,V1)),(u-U0)/28,1.25,h0,h1,mat='roof')
            s.win(((10.0,V0),(U0,V0)),(10.0-u)/28,1.25,h0,h1,mat='roof')
        for v in (-5.5,0.0,5.5):
            s.win(((U0,V1),(U0,V0)),(V1-v)/16.4,1.25,h0,h1,mat='roof')
    for i in range(7):
        u=-18.0+i*4.65
        s.box(u-0.32,u+0.32,V1-0.04,V1+0.2,3.5,12.4,'trim')
        s.box(u-0.32,u+0.32,V0-0.2,V0+0.04,3.5,12.4,'trim')
    # stepped/streamlined parapet along the top of both long sides and rear
    for (vv,sgn) in ((V1,1),(V0,-1)):
        s.box(U0,10.0,vv-0.1,vv+sgn*0.35,12.4,13.0,'wall')
        s.box(-14.0,6.0,vv-0.1,vv+sgn*0.35,13.0,13.55,'wall')
        s.box(-9.0,1.0,vv-0.1,vv+sgn*0.35,13.55,14.05,'accent')
    # enlarged marquee on four columns, fascia band + bulb row
    s.box(10.0,15.3,-5.7,5.7,3.45,4.25,'accent')
    s.box(15.05,15.45,-5.7,5.7,3.3,4.4,'trim')
    for v in (-5.2,-1.75,1.75,5.2):
        s.column(15.0,v,0,3.45,r=0.13)
    for i in range(11):
        v=-5.0+i*1.0; s.box(15.45,15.62,v-0.11,v+0.11,3.62,3.84,'trim')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
