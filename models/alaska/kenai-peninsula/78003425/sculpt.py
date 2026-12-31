#!/usr/bin/env python3
"""Cooper Landing Post Office, Cooper Landing (78003425). Evidence: Chalet-type log post office, overhanging front porch entrance with antlers/memorabilia, enlarged rear extension following same roof lines, concrete/brick steps Photos: very steep dark gable roof nearly to ground at front, log walls, triangular gable truss, lower side/rear wing
Match: exact-name Cooper Landing Post Office pool footprint 330m2/23.9x14.0m, 1271m from NRHP point; footprint too-big vs documented chalet cabin, documented form modeled inside it. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "78003425"; NAME = 'Cooper Landing Post Office'
GERS = "8eea588b-59fe-4e68-ae1e-8c232bce1a1b"
ANG = 139.9; EAVE = 4.0; TOTAL = 8.6
WALL = [0.48, 0.38, 0.28, 1]; ROOF = [0.28, 0.27, 0.26, 1]; ACCENT = [0.85, 0.82, 0.75, 1]; TEXTURE = "log"
ANCHOR = (-149.811598025, 60.489562425)
WKB = "0103000000010000000500000067237c94f6b962c00f098442a93e4e4086f99749f9b962c0ef810cd3ad3e4e4089bc40a4fab962c0de509db3aa3e4e404f965aeff7b962c09397eb23a63e4e4067237c94f6b962c00f098442a93e4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '8eea588b-59fe-4e68-ae1e-8c232bce1a1b', 'version': 1, 'outline': [[-149.8113501, 60.4895404], [-149.8116806, 60.4896797], [-149.8118459, 60.4895844], [-149.8115155, 60.4894452], [-149.8113501, 60.4895404]]}]
U0, U1, V0, V1 = -7.0, 5.0, -4.4, 4.4  # main block, footprint UV metres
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
    seg_walls(s, -7.0, 5.0, -4.4, 4.4, 0, 4.0)
    s.roof_gable(-7.0,5.0,-4.4,4.4,4.0,8.6,axis='u',over=0.35)
    seg_walls(s, 5.0, 11.0, -3.4, 3.4, 0, 3.4)
    s.roof_gable(5.0,11.0,-3.4,3.4,3.4,6.4,axis='u',over=0.35,mat='trim')  # pale metal wing roof (photo)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.2,2.9,'rect')
    # === stage 3: materials/refinement ===
    s.win(((U0,V1),(U1,V1)),0.5,1.2,0.15,2.6,'door'); s.box(-3.4,1.4,V1,V1+1.6,2.9,3.15,'roof'); [s.column(u,V1+1.45,0,2.9,r=0.14) for u in (-3.2,-1.0,1.2)]; s.box(-1.15,-0.85,V1+0.55,V1+0.65,3.3,4.3,'trim'); s.box(-1.45,-0.55,V1+0.58,V1+0.62,4.05,4.2,'trim'); s.steps(((U0,V1),(U1,V1)),0.5,w=2.0,top=0.5,n=3)
    # === stage 5: judge fix (97ac642f) ===
    # triangular gable truss + sign board on both chalet gable ends
    for ue in (U0-0.18,5.0+0.18):
        s.box(ue-0.09,ue+0.09,-3.1,3.1,4.35,4.6,'trim')          # tie beam
        s.box(ue-0.09,ue+0.09,-0.14,0.14,4.6,7.9,'trim')          # king post
        for k in range(6):                                          # stepped diagonals
            v=0.45+k*0.48; h=7.35-k*0.47
            s.box(ue-0.09,ue+0.09,v,v+0.55,h,h+0.24,'trim'); s.box(ue-0.09,ue+0.09,-v-0.55,-v,h,h+0.24,'trim')
        s.box(ue-0.1,ue+0.1,-1.5,1.5,3.55,4.25,'accent')           # sign board under truss
    # antler ornament under the porch overhang: crossed beams with tines
    for k in range(5):
        u=-1.9+k*0.42; h=3.25+k*0.3
        s.box(u,u+0.5,V1+1.5,V1+1.62,h,h+0.16,'trim'); s.box(-0.1-k*0.42,0.4-k*0.42,V1+1.5,V1+1.62,h,h+0.16,'trim')
    for u in (-1.75,-0.95,0.75,1.55):
        s.box(u,u+0.13,V1+1.5,V1+1.62,3.9,4.45,'trim')             # tines
    # protruding log corner ends
    for (cu,cv) in ((U0,V0),(U0,V1),(5.0,V0),(5.0,V1)):
        for h in (0.7,1.7,2.7):
            s.box(cu-0.32,cu+0.32,cv-0.14,cv+0.14,h,h+0.24,'wall')
            s.box(cu-0.14,cu+0.14,cv-0.32,cv+0.32,h+0.45,h+0.69,'wall')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
