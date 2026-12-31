#!/usr/bin/env python3
"""Brown & Hawkins Store, Seward (88000710). Evidence: Evolved store: 2-story frame, single false-front facade across buildings, balcony on eight slim columns (1909), paired 1/1 upper windows Tall false front with entablature/cornice, ground storefronts, 1-story hardware wing to south Photos: long false-front storefront with BROWN & HAWKINS sign, balcony/awning, display windows
Match: exact-name Brown & Hawkins Store pool footprint 849m2/35.0x29.4m, 85m from NRHP point; three contributing buildings merged in one polygon, documented false-front store modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "88000710"; NAME = 'Brown & Hawkins Store'
GERS = "fe5ada85-398f-42e0-a6e4-07652ada37f0"
ANG = 3.5; EAVE = 6.6; TOTAL = 9.2
WALL = [0.84, 0.8, 0.72, 1]; ROOF = [0.42, 0.4, 0.38, 1]; ACCENT = [0.18, 0.2, 0.22, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.44095330000002, 60.101409616666665)
WKB = "01030000000100000007000000d3437e471eae62c08878358af60c4e407cf6b75f19ae62c04cbca882f60c4e404348275c19ae62c02ae109bdfe0c4e40b89a2b391dae62c0d1ddbfc3fe0c4e40fd69a33a1dae62c079e6e5b0fb0c4e40df6465451eae62c0a36593b2fb0c4e40d3437e471eae62c08878358af60c4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'fe5ada85-398f-42e0-a6e4-07652ada37f0', 'version': 1, 'outline': [[-149.4411962, 60.1012738], [-149.4405974, 60.1012729], [-149.4405957, 60.101524], [-149.4410673, 60.1015248], [-149.441068, 60.101431], [-149.4411952, 60.1014312], [-149.4411962, 60.1012738]]}]
U0, U1, V0, V1 = -12.0, 12.0, -6.0, 6.0  # main block, footprint UV metres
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
    # three contributing buildings behind the unified false front, distinct:
    seg_walls(s, -12.0, -5.0, -6.0, 6.0, 0, 4.6)      # hardware dept (left, 1 storey + attic)
    s.roof_gable(-12.0,-5.0,-6.0,6.0,4.6,6.1,axis='v',over=0.3)
    seg_walls(s, -5.0, 3.0, -14.0, 6.0, 0, 6.6)       # original 1904 store, deep plan
    s.roof_gable(-5.0,3.0,-14.0,6.0,6.6,8.7,axis='v',over=0.3)
    seg_walls(s, 3.0, 12.0, -11.0, 6.0, 0, 6.2)       # 1907 building (right)
    s.roof_gable(3.0,12.0,-11.0,6.0,6.2,8.1,axis='v',over=0.3)
    # === stage 2: openings/features ===
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U1,V1)),t,1.0,4.2,5.9,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,4.2,5.9,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,4.2,5.9,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,4.2,5.9,'rect')
    # === stage 3: materials/refinement ===
    s.box(U0,U1,V1,V1+0.45,0,9.2,'wall'); s.box(U0+0.6,U1-0.6,V1+0.45,V1+0.62,7.6,8.7,'trim'); [s.win(((U0,V1+0.45),(U1,V1+0.45)),t,1.7,0.7,3.0) for t in (0.14,0.32,0.68,0.86)]; s.win(((U0,V1+0.45),(U1,V1+0.45)),0.5,1.5,0.1,3.0,'door'); s.box(U0,U1,V1+0.45,V1+2.1,3.35,3.6,'roof'); [s.column(u,V1+1.95,0,3.35,r=0.09) for u in (-11,-7.9,-4.7,-1.6,1.6,4.7,7.9,11)]; s.band(U0,U1,V1+0.4,V1+0.5,8.85,9.2,mat='accent',off=0.08)
    # === stage 5: judge fix (97ac642f) ===
    # seams between the three buildings + rear freight doors + side windows
    for u in (-5.0,3.0):
        s.box(u-0.14,u+0.14,V1+0.3,V1+0.52,0,9.2,'accent')
    for (u0,u1,vv) in ((-5.0,3.0,-14.0),(3.0,12.0,-11.0)):
        s.box((u0+u1)/2-1.2,(u0+u1)/2+1.2,vv-0.16,vv-0.02,0.15,3.2,'accent')
        s.box((u0+u1)/2-0.08,(u0+u1)/2+0.08,vv-0.26,vv-0.16,0.15,3.2,'trim')
    for t in (0.25,0.5,0.75):
        s.win(((U0,-6.0),(U0,6.0)),t,0.95,1.2,2.9); s.win(((12.0,6.0),(12.0,-11.0)),t,0.95,4.2,5.9)
    # railed second-floor balcony on the eight columns (was bare awning slab)
    s.rail(((U0,V1+2.02),(U1,V1+2.02)),3.6,4.55,n=25)
    s.rail(((U0,V1+0.5),(U0,V1+2.02)),3.6,4.55,n=4); s.rail(((U1,V1+2.02),(U1,V1+0.5)),3.6,4.55,n=4)
    # full entablature: architrave + dentil row + cornice above the sign board
    s.box(U0-0.15,U1+0.15,V1+0.38,V1+0.72,8.7,8.92,'trim')
    for i in range(32):
        u=U0+0.25+i*0.74; s.box(u,u+0.34,V1+0.44,V1+0.78,8.92,9.08,'trim')
    s.box(U0-0.25,U1+0.25,V1+0.3,V1+0.85,9.08,9.32,'trim')
    # BROWN & HAWKINS lettering on the sign board
    _L={'B':["110","101","110","101","110"],'R':["110","101","110","101","101"],
        'O':["010","101","101","101","010"],'W':["101","101","101","111","101"],
        'N':["101","111","111","101","101"],'&':["010","101","010","101","011"],
        'H':["101","101","111","101","101"],'A':["010","101","111","101","101"],
        'K':["101","110","100","110","101"],'I':["111","010","010","010","111"],
        'S':["111","100","111","001","111"],' ':["000"]*5}
    for i,ch in enumerate("BROWN & HAWKINS"):
        for r,row in enumerate(_L[ch]):
            for c,bit in enumerate(row):
                if bit=='1':
                    u=-10.6+i*1.42+c*0.34; h=8.52-r*0.2
                    s.box(u,u+0.29,V1+0.62,V1+0.76,h-0.17,h,'accent')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
