#!/usr/bin/env python3
"""City Hall, Old, Fairbanks (02000561). Evidence: Concrete two-story Art Deco; original 48x50ft, 50ft east elevation on Cushman principal; ~24x30ft addition; stepped-back elements Photos: flat-roofed 2-story block, horizontal banding, 5-bay principal facade with central entry and canopy, taller rear/side addition mass
Match: point-in-footprint 2333m2/72.7x62.7m h~13.0 merged downtown block; documented concrete two-story Art Deco city hall original 48x50ft + ~24x30ft addition modeled inside merged footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "02000561"; NAME = 'City Hall, Old'
GERS = "f618c751-efbb-48a3-802f-1b40bf3138e3"
ANG = 143.8; EAVE = 8.2; TOTAL = 8.6
WALL = [0.82, 0.8, 0.75, 1]; ROOF = [0.45, 0.45, 0.44, 1]; ACCENT = [0.2, 0.22, 0.25, 1]; TEXTURE = "concrete"
ANCHOR = (-147.72119873333335, 64.84187481666667)
WKB = "01030000000100000007000000dfa9db34117762c09c20a0b1e5355040d8f0f44a197762c0f06316ebe535504026bc4e34197762c0235f5331df355040cf3ddaee147762c04cb0ee0edf3550409032e202107762c0f98381e7de355040c26856b60f7762c03b45fde4de355040dfa9db34117762c09c20a0b1e5355040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'f618c751-efbb-48a3-802f-1b40bf3138e3', 'version': 2, 'outline': [[-147.7208504, 64.8421444], [-147.7218375, 64.8421581], [-147.7218267, 64.8417476], [-147.7213053, 64.8417394], [-147.7207045, 64.84173], [-147.720668, 64.8417294], [-147.7208504, 64.8421444]]},
]
U0, U1, V0, V1 = -7.6, 7.6, -7.3, 7.3  # main block, footprint UV metres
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
    seg_walls(s, -7.6, 7.6, -7.3, 7.3, 0, 8.2)
    s.box(-7.85,7.85,-7.55,7.55,8.2,8.6,'roof')
    seg_walls(s, 7.6, 14.9, -4.6, 4.6, 0, 7.4)
    s.box(7.35,15.15,-4.85,4.85,7.4,7.8,'roof')
    # === stage 2: openings/features ===
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U1,V1)),t,1.0,1.6,3.3,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,1.6,3.3,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U1,V1)),t,1.0,1.6,3.3,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U0,V0)),t,1.0,1.6,3.3,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U1,V1)),t,1.0,5.2,6.9,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,5.2,6.9,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U1,V1)),t,1.0,5.2,6.9,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U0,V0)),t,1.0,5.2,6.9,'rect')
    # === stage 3: materials/refinement ===
    s.band(-7.6,7.6,-7.3,7.3,7.5,8.2,mat='trim',off=0.09); s.band(-7.6,7.6,-7.3,7.3,4.3,4.65,mat='trim',off=0.07); s.box(-1.6,1.6,7.3,8.6,3.1,3.35,'trim'); s.win(((-7.6,7.3),(7.6,7.3)),0.5,1.8,0.1,3.0,'door'); s.steps(((-7.6,7.3),(7.6,7.3)),0.5,w=2.6,top=0.5,n=3)

    # stage 5: infilled apparatus bays (Cushman front + west side),
    # stepped-back Art Deco piers, parapet medallions, roof flagpole
    for u in (-4.6,0,4.6):
        s.box(u-1.35,u+1.35,7.28,7.52,0.15,3.35,'accent')
        [s.box(u-1.35,u+1.35,7.5,7.56,h,h+0.09,'trim') for h in (0.95,1.75,2.55)]
    for v in (-3.4,3.4):
        s.box(-7.82,-7.58,v-1.1,v+1.1,0.15,2.9,'accent')
    for u,h in ((-7.6,8.9),(-3.8,9.15),(3.8,9.15),(7.6,8.9)):
        s.box(u-0.42,u+0.42,7.25,7.62,0,h,'trim')
    [s.box(u-0.34,u+0.34,7.3,7.58,7.62,8.12,'trim') for u in range(-6,7,2)]
    s.column(0,0,8.6,12.2,r=0.07)
    s.box(-0.55,0.55,-0.12,0.12,8.55,9.35,'trim')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 12.952990531921387.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
