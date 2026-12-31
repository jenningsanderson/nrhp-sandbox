#!/usr/bin/env python3
"""A. E. C. Cottage No. 23, Anchorage (90000825). Evidence: 1.5-story frame bungalow, gable parallel to front, open front porch, drop siding, large central front dormer (alteration), rear addition, 35ft3in front, three unsymmetrical bays, door left and paired 9/1 windows right, brick chimney near ridge Photos: dark siding cottage, broad front porch, shed dormer, snow roof
Match: point-in candidate 132m2/13.9x9.5m, h6.06; documented cottage about 97m2, footprint too-big, documented cottage modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "90000825"; NAME = 'A. E. C. Cottage No. 23'
GERS = "42eb4463-2e60-41bf-b57c-a14ec1354022"
ANG = 22.2; EAVE = 4.4; TOTAL = 6.8
WALL = [0.42, 0.36, 0.3, 1]; ROOF = [0.36, 0.34, 0.32, 1]; ACCENT = [0.88, 0.86, 0.8, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.894894775, 61.22001255)
WKB = "01030000000100000005000000dd836b49a2bc62c00dd29d712b9c4e40a04bdd3aa4bc62c0509951e2299c4e4035536baba3bc62c09923754c279c4e408ddbc3b9a1bc62c0565cc1db289c4e40dd836b49a2bc62c00dd29d712b9c4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '42eb4463-2e60-41bf-b57c-a14ec1354022', 'version': 3, 'outline': [[-149.8948104, 61.2200758], [-149.8950476, 61.2200282], [-149.8949792, 61.2199493], [-149.8947419, 61.2199969], [-149.8948104, 61.2200758]]}]
U0, U1, V0, V1 = -6.7, 6.7, -4.5, 4.5  # main block, footprint UV metres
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
    seg_walls(s, -6.7, 6.7, -4.5, 4.5, 0, 4.4)
    s.roof_gable(-6.7,6.7,-4.5,4.5,4.4,6.8,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.2,2.9,'rect')
    # === stage 3: materials/refinement ===
    s.dormer(0,V1,'N',3.9,w=3.4,h=1.5); s.win(((U0,V1),(U1,V1)),0.24,1.05,0.15,2.55,'door'); s.box(U0,U1,V1,V1+1.6,2.85,3.08,'roof'); [s.column(u,V1+1.45,0,2.85) for u in (-6.3,-2.1,2.1,6.3)]; s.chimney(3.2,0,6.1,7.6,w=0.7,mat='accent'); s.steps(((U0,V1),(U1,V1)),0.24,w=1.8,top=0.55,n=3)
    # === stage 5: judge fix (97ac642f) ===
    # rear addition as its own lower massing, distinct from the main cottage
    seg_walls(s,-4.6,1.6,V0-2.7,V0,0,3.15); s.roof_gable(-4.6,1.6,V0-2.7,V0,3.15,4.35,axis='u',over=0.28)
    for t in (0.28,0.72):
        s.win(((-4.6,V0-2.7),(1.6,V0-2.7)),t,0.9,1.15,2.7)
    s.win(((-4.6,V0-2.7),(-4.6,V0)),0.5,0.9,1.15,2.7)
    # 9/1 sash: nine-pane upper sash grids on the front windows
    for u in (-4.47,0.0,4.47):
        for du in (-0.27,0.0,0.27):
            s.box(u+du-0.03,u+du+0.03,V1+0.14,V1+0.21,2.28,2.86,'accent')
        for h in (2.46,2.66):
            s.box(u-0.42,u+0.42,V1+0.14,V1+0.21,h,h+0.06,'accent')
    # porch railing either side of the entry steps
    s.rail(((U0,V1+1.45),(-4.35,V1+1.45)),0.1,0.95,n=5)
    s.rail(((-2.05,V1+1.45),(U1,V1+1.45)),0.1,0.95,n=16)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 6.057708263397217.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
