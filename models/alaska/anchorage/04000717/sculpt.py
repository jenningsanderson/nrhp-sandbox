#!/usr/bin/env python3
"""Civil Works Residential Dwellings, Anchorage (04000717). Evidence: Two mirror-image 1-story frame cottages, metal gable roofs, wide clapboard siding, interior chimneys, concrete foundations, face west over Knik Arm Photos: white 1-story cottages, shallow metal gable roofs, small front gable/entry projections, sparse windows
Match: candidates 0 and 1 are the two mirror-image cottages at 786/800 Delaney St (128m2 at 5.4m and 145m2 at 12.4m); both modeled in one script, FOOTPRINTS and index overture list both GERS. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "04000717"; NAME = 'Civil Works Residential Dwellings'
GERS = "5973f6e6-e656-4f1e-8494-ceae6f418a90"
ANG = 60.2; EAVE = 3.5; TOTAL = 5.7
WALL = [0.88, 0.87, 0.83, 1]; ROOF = [0.58, 0.59, 0.58, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.8890975, 61.22760555)
WKB = "01030000000100000005000000bdbdb55d72bc62c0c4c83780239d4e406621f07673bc62c035acf3b9249d4e40952c27a174bc62c0a81721e1209d4e4092ae997c73bc62c014baa69b1f9d4e40bdbdb55d72bc62c0c4c83780239d4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '5973f6e6-e656-4f1e-8494-ceae6f418a90', 'version': 2, 'outline': [[-149.8889607, 61.2276459], [-149.8890948, 61.2276833], [-149.889237, 61.2275659], [-149.8890975, 61.2275271], [-149.8889607, 61.2276459]]}, {'gersId': '61b8a888-18c8-4b3c-9066-c1936e38cb66', 'version': 3, 'outline': [[-149.888836, 61.227762], [-149.888802, 61.227752], [-149.88869, 61.227849], [-149.888842, 61.22789], [-149.888991, 61.22776], [-149.888874, 61.227729], [-149.888836, 61.227762]]}]
U0, U1, V0, V1 = -7.3, 7.3, -4.1, 4.1  # main block, footprint UV metres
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
    seg_walls(s, -7.3, 7.3, -4.1, 4.1, 0, 3.5)
    s.roof_gable(-7.3,7.3,-4.1,4.1,3.5,5.7,axis='u',over=0.35)
    seg_walls(s, 17.4, 31.6, -6.1, 1.9, 0, 3.5)
    s.roof_gable(17.4,31.6,-6.1,1.9,3.5,5.7,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.2,2.9,'rect')
    # === stage 3: materials/refinement ===
    s.win(((U0,V1),(U1,V1)),0.5,1.05,0.15,2.5,'door'); s.chimney(0,0,5.0,6.4); [s.win(((17.4,1.9),(31.6,1.9)),t,1.0,1.2,2.9) for t in (0.2,0.5,0.8)]; [s.win(((31.6,-6.1),(17.4,-6.1)),t,1.0,1.2,2.9) for t in (0.25,0.55,0.85)]; s.win(((17.4,1.9),(31.6,1.9)),0.5,1.05,0.15,2.5,'door'); s.chimney(24.5,-2.1,5.0,6.4); s.box(-1.2,1.2,V1,V1+1.0,0,2.9,'wall'); s.box(23.3,25.7,1.9,2.9,0,2.9,'wall')
    # === stage 5: judge fix (97ac642f) ===
    # front cross-gable wings (garage/entry), mirrored between the two cottages
    seg_walls(s,-6.9,-2.1,4.1,7.7,0,3.5); s.roof_gable(-6.9,-2.1,4.1,7.7,3.5,5.35,axis='v',over=0.3)
    s.box(-6.15,-2.85,7.62,7.82,0.12,2.55,'accent')            # garage door, cottage 1
    for h in (0.7,1.35,2.0): s.box(-6.15,-2.85,7.82,7.92,h,h+0.13,'trim')
    s.win(((-2.1,4.1),(-2.1,7.7)),0.55,0.9,1.25,2.75)
    seg_walls(s,26.3,31.1,1.9,5.5,0,3.5); s.roof_gable(26.3,31.1,1.9,5.5,3.5,5.35,axis='v',over=0.3)
    s.box(27.05,30.35,5.42,5.62,0.12,2.55,'accent')            # garage door, cottage 2 (mirror)
    for h in (0.7,1.35,2.0): s.box(27.05,30.35,5.62,5.72,h,h+0.13,'trim')
    s.win(((26.3,5.5),(26.3,1.9)),0.45,0.9,1.25,2.75)
    # gabled hoods over the entry projections
    s.roof_gable(-1.45,1.45,4.1,5.35,2.9,3.75,axis='v',over=0.15)
    s.roof_gable(23.05,25.95,1.9,3.15,2.9,3.75,axis='v',over=0.15)
    # shutters flanking exposed front windows (photo)
    for (u,vv) in ((0,4.1),(4.87,4.1),(19.77,1.9),(24.5,1.9)):
        s.box(u-0.85,u-0.58,vv+0.03,vv+0.15,1.2,2.9,'accent'); s.box(u+0.58,u+0.85,vv+0.03,vv+0.15,1.2,2.9,'accent')
    # concrete foundation bands, both cottages and wings
    s.band(U0,U1,V0,V1,0,0.5,mat='trim',off=0.09); s.band(17.4,31.6,-6.1,1.9,0,0.5,mat='trim',off=0.09)
    s.band(-6.9,-2.1,4.1,7.7,0,0.5,mat='trim',off=0.09); s.band(26.3,31.1,1.9,5.5,0,0.5,mat='trim',off=0.09)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 3.560713291168213.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
