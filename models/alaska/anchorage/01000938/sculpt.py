#!/usr/bin/env python3
"""Spring Creek Lodge, Chugiak (01000938). Evidence: T-plan peeled-log lodge: main block 20x36ft plus rear kitchen 10x24ft cross-gable, split-log gable siding, asphalt shingles, sheet-metal chimneys Photos: dark log lodge, broad gable roof, multi-pane windows, side/rear wing
Match: candidate 3 (63m2/10.2x6.1m) at 26.9m equals documented main lodge 36x20ft; smaller fragments rejected; rear kitchen addition exceeds footprint, flagged too-small. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "01000938"; NAME = 'Spring Creek Lodge'
GERS = "9ca2c640-5f6a-4170-a110-cadec99c2f8e"
ANG = 144.1; EAVE = 3.5; TOTAL = 5.6
WALL = [0.4, 0.31, 0.22, 1]; ROOF = [0.32, 0.3, 0.28, 1]; ACCENT = [0.85, 0.82, 0.74, 1]; TEXTURE = "log"
ANCHOR = (-149.46732500000002, 61.3911885)
WKB = "01030000000100000005000000239f573cf5ae62c04ab6ba9c12b24e405aa148f7f3ae62c05798bed710b24e407847c66af3ae62c0f75b3b5112b24e404145d5aff4ae62c0ea79371614b24e40239f573cf5ae62c04ab6ba9c12b24e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '9ca2c640-5f6a-4170-a110-cadec99c2f8e', 'version': 1, 'outline': [[-149.467436, 61.391193], [-149.467281, 61.391139], [-149.467214, 61.391184], [-149.467369, 61.391238], [-149.467436, 61.391193]]}]
U0, U1, V0, V1 = -5.0, 2.0, -3.0, 3.0  # main block, footprint UV metres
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
    seg_walls(s, -5.0, 2.0, -3.0, 3.0, 0, 3.5)
    s.roof_gable(-5.0,2.0,-3.0,3.0,3.5,5.6,axis='u',over=0.35)
    seg_walls(s, 2.0, 5.0, -2.2, 2.2, 0, 3.1)
    s.roof_gable(2.0,5.0,-2.2,2.2,3.1,4.8,axis='v',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.2,2.9,'rect')
    # === stage 3: materials/refinement ===
    s.win(((U0,V1),(U1,V1)),0.55,1.1,0.15,2.5,'door'); s.chimney(-2.5,0,5.0,6.4,w=0.35,mat='accent'); s.chimney(3.5,0,4.3,5.6,w=0.35,mat='accent'); pass  # porch columns/slab removed stage 5 (not evident in photos)
    # === stage 5: judge fix (97ac642f) ===
    # protruding round log corner ends (logs extend ~1 ft past corners), main + kitchen
    for (cu,cv) in ((U0,V0),(U0,V1),(2.0,V0),(2.0,V1),(5.0,-2.2),(5.0,2.2)):
        for h in (0.55,1.25,1.95,2.65):
            s.box(cu-0.34,cu+0.34,cv-0.13,cv+0.13,h,h+0.26,'wall')
            s.box(cu-0.13,cu+0.13,cv-0.34,cv+0.34,h+0.35,h+0.61,'wall')
    # split-log vertical siding on the gable ends
    for ue in (U0-0.06,2.06):
        for v in (-2.4,-1.6,-0.8,0.0,0.8,1.6,2.4):
            s.box(ue-0.07,ue+0.07,v-0.16,v+0.16,3.5,5.0-abs(v)*0.62,'accent')
    # poured concrete foundation band, both sections
    s.band(U0,2.0,V0,V1,0,0.45,mat='trim',off=0.09); s.band(2.0,5.0,-2.2,2.2,0,0.45,mat='trim',off=0.09)
    # T-plan proportions remain footprint-gated (63 m2 outline too small); kept labelled
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
