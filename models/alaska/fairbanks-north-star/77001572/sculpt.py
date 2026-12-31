#!/usr/bin/env python3
"""Hinckley-Creamer Dairy, Fairbanks (77001572). Evidence: 'modern dairy barn of Gothic proportions, measuring 36 by 110 feet'; large gambrel-roofed barn; surviving two-story frame house, bunkhouse/business office with garage, boiler house remains Photo: aerial of dairy complex in fields
Match: candidate 1 elongated barn footprint 351.8m2/41.5x9.9m at 18.2m chosen over candidate 0 Creamer's Dairy complex polygon 1682.8m2; CB5 complex (barn, house, bunkhouse/office/garage, boiler house) of which gambrel barn modeled: one-of-several. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "77001572"; NAME = 'Hinckley-Creamer Dairy'
GERS = "b79154e5-bee5-45e7-b031-329eb9ab570f"
ANG = 167.6; EAVE = 4.6; TOTAL = 9.2
WALL = [0.72, 0.68, 0.6, 1]; ROOF = [0.45, 0.44, 0.42, 1]; ACCENT = [0.3, 0.28, 0.25, 1]; TEXTURE = "clapboard"
ANCHOR = (-147.73945805, 64.8642662875)
WKB = "01030000000100000009000000a7d2aaf1ad7762c03b5c61b05137504051398144ae7762c0b3f1bb4450375040f42e83d6a87762c09c56653a4f375040eefb81bca87762c0787de6ac4f3750405734e72aa77762c08a5ea16a4f3750403fc4060ba77762c0a258b8f64f375040d68ba19ca87762c0c5179238503750404bc8ac83a87762c024c10aa650375040a7d2aaf1ad7762c03b5c61b051375040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'b79154e5-bee5-45e7-b031-329eb9ab570f', 'version': 2, 'outline': [[-147.7399834, 64.8643609], [-147.7400229, 64.8642742], [-147.7393601, 64.8642107], [-147.7393477, 64.864238], [-147.7391562, 64.8642222], [-147.739141, 64.8642556], [-147.7393325, 64.8642713], [-147.7393206, 64.8642974], [-147.7399834, 64.8643609]]},
]
U0, U1, V0, V1 = -16.7, 16.7, -5.5, 5.5  # main block, footprint UV metres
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
    seg_walls(s, -16.7, 16.7, -5.5, 5.5, 0, 4.6)
    # stage5: clean two-slope gambrel over 36x110ft plan (panelized)
    for _i in range(10):
        _a=-16.7+33.4*_i/10; _b=-16.7+33.4*(_i+1)/10
        for _sg in (1,-1):
            s.B.g.quad('roof',P(s.T(_a,_sg*5.85),4.55),P(s.T(_b,_sg*5.85),4.55),P(s.T(_b,_sg*3.05),7.45),P(s.T(_a,_sg*3.05),7.45))
            s.B.g.quad('roof',P(s.T(_a,_sg*3.05),7.45),P(s.T(_b,_sg*3.05),7.45),P(s.T(_b,0),9.05),P(s.T(_a,0),9.05))
    for _u in (-16.7,16.7):
        s.B.g.quad('wall',P(s.T(_u,-5.5),4.6),P(s.T(_u,5.5),4.6),P(s.T(_u,3.05),7.45),P(s.T(_u,-3.05),7.45))
        s.B.g.triangle('wall',P(s.T(_u,-3.05),7.45),P(s.T(_u,3.05),7.45),P(s.T(_u,0),9.05))
    # === stage 2: openings/features ===
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(((U0,V1),(U1,V1)),t,1.0,1.6,3.3,'rect')
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(((U1,V0),(U0,V0)),t,1.0,1.6,3.3,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.6,3.3,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.6,3.3,'rect')
    # === stage 3: materials/refinement ===
    s.box(-2.2,2.2,5.5,5.85,0,3.6,'accent'); s.box(-0.1,0.1,5.5,5.9,3.6,5.2,'accent'); s.win(((-16.7,5.5),(16.7,5.5)),0.5,1.2,5.4,7.0,'rect'); s.cyl(10,0,0.55,8.85,10.05,mat='trim',seg=10); s.cone(10,0,0.72,10.05,10.85,mat='roof',seg=10); s.box(9.35,10.65,-0.65,0.65,8.7,8.95,'wall')

    # stage 5: annex dairy-complex volumes (house, bunkhouse/office/
    # garage) -- placement provisional, complex beyond barn footprint
    seg_walls(s,-15,-5,9.5,16.5,0,5.6)
    s.roof_gable(-15,-5,9.5,16.5,5.6,7.9,axis='u',over=0.35)
    for t in (0.2,0.4,0.6,0.8):
        s.win(((-15,9.5),(-5,9.5)),t,0.95,1.4,3.0,'rect')
        s.win(((-15,9.5),(-5,9.5)),t,0.95,3.7,5.2,'rect')
    s.win(((-15,9.5),(-5,9.5)),0.5,1.1,0.1,2.5,'door')
    seg_walls(s,2,14,9.5,15.5,0,3.2)
    s.roof_gable(2,14,9.5,15.5,3.2,5.0,axis='u',over=0.35)
    for t in (0.18,0.38,0.62,0.82): s.win(((2,9.5),(14,9.5)),t,0.95,1.3,2.8,'rect')
    s.box(6.6,9.4,9.15,9.55,0.1,2.7,'accent')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 3.618133544921875.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
