#!/usr/bin/env python3
"""St. John the Baptist Church, Angoon (80004589). Evidence: 'main chamber... measuring 37'10.5" in length and 21'2" in width'; 'medium low-angle gable roof capped by a quadrangular cupola... pyramidal roof, from which spires a R.O. cross' 'at the west (entry) end... rectangular tower, 8'2" in depth and 8'6.5" in width, which houses an entryway and bell tower of a partially exposed octagonal design, surmounted by a low-angle pyramidal roof' Photo p.1: white siding, steep gable end with bracketed eaves and cross, onion-like cupola/belfry with Orthodox cross at far end
Match: named St. John the Baptist Orthodox Church at 63m, 146m2/16.5x8.9m vs documented ~91m2 (37.8x21.2ft nave + 8.2ft tower): footprint too-big, documented church modeled inside it. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "80004589"; NAME = 'St. John the Baptist Church'
GERS = "39bcc23c-8d6f-41d8-ad0c-856b2d908078"
ANG = 145.2; EAVE = 4.2; TOTAL = 9.2
WALL = [0.89, 0.88, 0.84, 1]; ROOF = [0.42, 0.44, 0.45, 1]; ACCENT = [0.18, 0.2, 0.22, 1]; TEXTURE = "clapboard"
ANCHOR = (-134.586985625, 57.503534875)
WKB = "01030000000100000005000000c4a92050c7d260c0cb5c2a8073c04c40c60d0929c9d260c0b8b7b64b76c04c408124ecdbc9d260c0a7c8c62874c04c4064703903c8d260c04f2d115e71c04c40c4a92050c7d260c0cb5c2a8073c04c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '39bcc23c-8d6f-41d8-ad0c-856b2d908078', 'version': 1, 'outline': [[-134.5868302, 57.5035248], [-134.5870557, 57.5036101], [-134.587141, 57.5035449], [-134.5869156, 57.5034597], [-134.5868302, 57.5035248]]},
]
U0, U1, V0, V1 = -4.5, 7.0, -3.2, 3.2  # main block, footprint UV metres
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
    seg_walls(s, -4.5, 7.0, -3.2, 3.2, 0, 4.2)
    s.roof_gable(-4.5,7.0,-3.2,3.2,4.2,6.9,axis='u',over=0.35)
    seg_walls(s, -7.0, -4.5, -1.3, 1.3, 0, 5.4)
    s.roof_hip(-7.0,-4.5,-1.3,1.3,5.4,6.6,0.83,over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.4,3.0999999999999996,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.85,1.6,2.9,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.85,1.6,2.9,'rect')
    # === stage 5 fix (judge HELD 3.5/3.0/3.5/4.0/2.5 = 3.30): squared main cupola (quadrangular drum + pyramidal roof, was octagonal cone), exposed octagonal tower belfry above hip, gable-end windows cut 2->1 per photo; footprint too-big kept ===
    # === stage 3: materials/refinement (as amended by stage 5) ===
    s.box(1.7,3.3,-0.8,0.8,6.8,7.7,'wall'); s.pyramid(2.5,0,0.98,0.98,7.7,8.8,mat='roof'); s.box(2.43,2.57,-0.07,0.07,8.7,9.7,'trim'); s.box(2.22,2.78,-0.05,0.05,9.25,9.38,'trim'); s.cyl(-5.75,0,0.85,6.2,7.4,mat='wall',seg=8); s.cone(-5.75,0,1.02,7.4,8.6,mat='roof',seg=8); [s.box(-5.75+0.82*__import__('math').cos(__import__('math').radians(a))-0.16,-5.75+0.82*__import__('math').cos(__import__('math').radians(a))+0.16,0.82*__import__('math').sin(__import__('math').radians(a))-0.16,0.82*__import__('math').sin(__import__('math').radians(a))+0.16,6.55,7.25,'accent') for a in (0,90,180,270)]; s.box(-5.82,-5.68,-0.07,0.07,8.6,9.6,'trim'); s.box(-6.0,-5.5,-0.05,0.05,9.15,9.28,'trim'); s.win(((-7.0,1.3),(-7.0,-1.3)),0.5,1.1,0.1,2.6,'door'); s.brackets(((7.0,-3.2),(7.0,3.2)),4.1,n=4)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint too-big"}))
