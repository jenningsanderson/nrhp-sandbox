#!/usr/bin/env python3
"""F. E. Company Manager's House, Fairbanks (96000095). Evidence: 30x48ft Colonial Revival, shallow T plan leg 9.5x20ft rear/south, third floor under gable roof, north front elevation, one-story garage/laundry, fan-shaped leaded sash over panel door
Match: nearest candidate 37.4m tiny 36.7m2 rejected; reassigned footprint at published coords 64.85292,-147.71608, 757 Illinois St (Wikipedia F.E. Company Manager's House, checked 2026-12-30), 167m2/16.2x14.2m fits documented 30x48ft house + T leg. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "96000095"; NAME = "F. E. Company Manager's House"
GERS = "c97b88e8-57bb-40d3-bbf7-189835499f02"
ANG = 29.9; EAVE = 6.6; TOTAL = 9.8
WALL = [0.84, 0.82, 0.76, 1]; ROOF = [0.38, 0.37, 0.36, 1]; ACCENT = [0.3, 0.32, 0.34, 1]; TEXTURE = "clapboard"
ANCHOR = (-147.7160214, 64.8529216888889)
WKB = "0103000000010000000a00000046973787eb7662c06000868a96365040e43e8397ea7662c025198398953650404419aa62ea7662c0ba933e639536504029e384aee97662c0787302e4953650401a587d64e97662c0ef78ee989536504053db977de87662c078e62f3e96365040ad3a06bfe87662c06605758096365040d954826ae87662c042e7dabc9636504077aede97e97662c0832ff1ec9736504046973787eb7662c06000868a96365040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'c97b88e8-57bb-40d3-bbf7-189835499f02', 'version': 1, 'outline': [[-147.716251, 64.8529383], [-147.7161367, 64.8528806], [-147.7161115, 64.8528679], [-147.7160256, 64.8528986], [-147.7159903, 64.8528807], [-147.7158802, 64.8529201], [-147.7159114, 64.8529359], [-147.7158711, 64.8529503], [-147.7160148, 64.8530228], [-147.716251, 64.8529383]]},
]
U0, U1, V0, V1 = -7.3, 7.3, -4.6, 4.6  # main block, footprint UV metres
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
    seg_walls(s, -7.3, 7.3, -4.6, 4.6, 0, 6.6)
    s.roof_gable(-7.3,7.3,-4.6,4.6,6.6,9.8,axis='u',over=0.35)
    seg_walls(s, -1.45, 1.45, -10.2, -4.6, 0, 3.1)  # stage5: T-leg one story, not tower-like
    s.roof_gable(-1.45,1.45,-10.2,-4.6,3.1,4.3,axis='v',over=0.3)
    # === stage 2: openings/features ===
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U1,V1)),t,1.0,1.5,3.2,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.5,3.2,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,1.5,3.2,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,1.5,3.2,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U1,V1)),t,1.0,4.7,6.4,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,4.7,6.4,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,4.7,6.4,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,4.7,6.4,'rect')
    # === stage 3: materials/refinement ===
    [s.column(u,6.15,0,2.95,r=0.11) for u in (-1.3,1.3)]; s.roof_gable(-1.55,1.55,4.55,6.45,2.95,3.75,axis='v',over=0.18); s.win(((-1.5,4.6),(1.5,4.6)),0.5,1.15,0.08,2.45,'door'); s.win(((-1.5,4.6),(1.5,4.6)),0.5,1.25,2.5,3.15,'disc'); s.steps(((-1.5,6.4),(1.5,6.4)),0.5,w=1.8,top=0.32,n=2); [s.dormer(u,2.9,'N',6.8,w=1.3,h=1.5,depth=1.3) for u in (-4.2,4.2)]; s.chimney(5.8,0,8.8,10.6,w=0.65,mat='accent')

    # stage 5: shutters on front windows (photo), rear dormers,
    # one-story garage/laundry wing west with roof balustrade (text)
    for u in (-5.84,-2.92,2.92,5.84):
        for h0,h1 in ((1.5,3.2),(4.7,6.4)):
            s.box(u-0.78,u-0.52,4.58,4.72,h0,h1,'accent')
            s.box(u+0.52,u+0.78,4.58,4.72,h0,h1,'accent')
    [s.dormer(u,-2.9,'S',6.8,w=1.3,h=1.5,depth=1.3) for u in (-4.2,4.2)]
    seg_walls(s,-12.6,-7.3,-3.4,2.6,0,3.0)
    s.box(-12.85,-7.05,-3.65,2.85,3.0,3.28,'roof')
    s.rail(((-12.6,2.6),(-7.3,2.6)),3.3,4.05,n=8)
    s.rail(((-12.6,-3.4),(-12.6,2.6)),3.3,4.05,n=8)
    s.box(-12.85,-12.45,-1.9,1.1,0.1,2.55,'accent')
    s.win(((-12.6,2.6),(-7.3,2.6)),0.35,0.9,1.2,2.5,'rect')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
