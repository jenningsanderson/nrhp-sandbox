#!/usr/bin/env python3
"""Ruby Roadhouse, Ruby (82004898). Evidence: Low sprawling frame complex; red-brick asphalt sheeting over original board-and-batten; sheet-metal roof; three fire-brick chimneys; nine 2x3ft multi-pane windows 1935 building ~30x30ft with 20x20ft kitchen wing; later 30x60ft guest addition
Match: nearest footprint 98.3m2/12.4x8.0m at 6.7m chosen; roadhouse is a complex (Doc Frost log cabin 16x18.5ft, Tackstrom house, 1935 ~30x30ft building + 20x20ft kitchen wing + later 30x60ft guest addition) of which this is one part: one-of-several/too-small for whole complex. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "82004898"; NAME = 'Ruby Roadhouse'
GERS = "f75fbc0b-2c5a-4b52-8df3-bb3aad13ddb9"
ANG = 24.1; EAVE = 3.1; TOTAL = 6.0
WALL = [0.55, 0.32, 0.26, 1]; ROOF = [0.5, 0.5, 0.48, 1]; ACCENT = [0.3, 0.18, 0.15, 1]; TEXTURE = "shingle"
ANCHOR = (-155.493093675, 64.739692575)
WKB = "01030000000100000005000000eb6289bdc66f63c003d2fe07582f5040f0eb76acc86f63c0df71e547572f50405b74571bc86f63c0ec394437562f5040713b342cc66f63c0453af2f6562f5040eb6289bdc66f63c003d2fe07582f5040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'f75fbc0b-2c5a-4b52-8df3-bb3aad13ddb9', 'version': 1, 'outline': [[-155.4930103, 64.739748], [-155.4932463, 64.7397022], [-155.4931771, 64.7396372], [-155.492941, 64.7396829], [-155.4930103, 64.739748]]},
]
U0, U1, V0, V1 = -6.2, 1.0, -4.0, 4.0  # main block, footprint UV metres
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
    seg_walls(s, -6.2, 1.0, -4.0, 4.0, 0, 3.1)
    s.roof_gable(-6.2,1.0,-4.0,4.0,3.1,4.9,axis='u',over=0.35)
    seg_walls(s, 1.0, 6.2, -2.8, 2.8, 0, 2.8)
    s.roof_gable(1.0,6.2,-2.8,2.8,2.8,4.3,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]: s.win(((U0,V1),(U1,V1)),t,0.61,1.35,2.26,'rect')  # stage5: 2x3ft windows
    for t in [0.2, 0.4, 0.6, 0.8]: s.win(((U1,V0),(U0,V0)),t,0.61,1.35,2.26,'rect')  # stage5: nine total
    
    
    # === stage 3: materials/refinement ===
    [s.chimney(u,0,4.2,5.9,w=0.42,mat='accent') for u in (-4.5,0.5,4.5)]; s.win(((-6.2,4.0),(1.0,4.0)),0.5,1.1,0.1,2.4,'door')

    # stage 5: annex the complex parts the single footprint omits --
    # log cabin volume (north) and frame guest addition (south);
    # placement provisional, complex extends beyond this footprint.
    seg_walls(s,-6.0,-0.5,6.2,9.4,0,2.6,mat='trim')
    s.roof_gable(-6.0,-0.5,6.2,9.4,2.6,3.9,axis='u',over=0.3)
    [s.band(-6.0,-0.5,6.2,9.4,h,h+0.07,mat='accent',off=0.04) for h in (0.7,1.35,2.0)]
    s.win(((-6.0,6.2),(-0.5,6.2)),0.5,0.95,0.1,2.1,'door')
    seg_walls(s,0.0,7.0,-8.6,-5.2,0,2.9)
    s.roof_gable(0.0,7.0,-8.6,-5.2,2.9,4.3,axis='u',over=0.3)
    for t in (0.2,0.4,0.6,0.8): s.win(((0.0,-5.2),(7.0,-5.2)),t,0.61,1.3,2.21,'rect')
    s.win(((0.0,-5.2),(7.0,-5.2)),0.5,1.0,0.1,2.2,'door')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
