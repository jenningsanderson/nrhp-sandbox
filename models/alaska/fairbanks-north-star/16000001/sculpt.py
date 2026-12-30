#!/usr/bin/env python3
"""St. Matthew's Episcopal Church, Fairbanks (16000001). Evidence: Log walls, cement foundation, wood-shingle roof; 'steeply pitched gabled roof'; 'gable end of the primary elevation has diagonal logs in the gable'; passageway walls/ceiling stained shiplap Photos PDF not digitized; 1030 Second Avenue
Match: point-in-footprint 610.6m2/44.7x27.8m merged church complex; documented log church with steep gable wood-shingle roof modeled inside; Photos NOT DIGITIZED, Text read. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "16000001"; NAME = "St. Matthew's Episcopal Church"
GERS = "2a105166-6894-4876-95b1-cae44cb18642"
ANG = 68.7; EAVE = 4.6; TOTAL = 10.2
WALL = [0.5, 0.4, 0.29, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.2, 0.16, 0.12, 1]; TEXTURE = "log"
ANCHOR = (-147.73079901111112, 64.84569965555555)
WKB = "0103000000010000000a00000004882760607762c0248ff17222365040a40689a3617762c0c4b12e6e23365040acc8e880647762c0194630c420365040e7954627667762c06d4ac33a1f3650409ba84a00637762c0214322c81c3650408d7f9f71617762c01a0ae93a1e365040d190966f627762c0bbe70a001f365040e01e3af3617762c0f62dce731f365040477cddd8627762c0013510262036504004882760607762c0248ff17222365040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '2a105166-6894-4876-95b1-cae44cb18642', 'version': 1, 'outline': [[-147.7305146, 64.8458526], [-147.7306688, 64.8459125], [-147.7310185, 64.8457499], [-147.7312199, 64.8456561], [-147.7308351, 64.8455067], [-147.730645, 64.8455951], [-147.7307661, 64.8456421], [-147.7307068, 64.8456697], [-147.7308163, 64.8457122], [-147.7305146, 64.8458526]]},
]
U0, U1, V0, V1 = -9, 9, -4.2, 4.2  # main block, footprint UV metres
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
    seg_walls(s, -9, 9, -4.2, 4.2, 0, 4.6)
    s.roof_gable(-9,9,-4.2,4.2,4.6,8.6,axis='u',over=0.35)
    seg_walls(s, -12.5, -9, -2.2, 2.2, 0, 3.6)
    s.roof_gable(-12.5,-9,-2.2,2.2,3.6,5.4,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U1,V1)),t,1.0,1.7,3.4,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U1,V0),(U0,V0)),t,1.0,1.7,3.4,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.7,3.4,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.7,3.4,'rect')
    # === stage 3: materials/refinement ===
    s.box(8.9,9.15,-2.6,2.6,4.6,5.0,'accent'); s.box(9.0,9.12,-0.08,0.08,8.4,10.2,'trim'); s.box(8.95,9.17,-0.55,0.55,9.45,9.62,'trim'); s.win(((9,-4.2),(9,4.2)),0.5,1.4,0.1,2.8,'door'); s.win(((9,-4.2),(9,4.2)),0.5,1.1,5.6,7.6,'gothic')

    # stage 5: diagonal logs in east gable (text identity detail):
    # chevron strips proud of the gable triangle + log cross over
    # paired vestibule doors
    for i in range(5):
        v0=-3.2+i*1.35; z0=4.85
        s.B.g.quad('accent',P(s.T(9.16,v0),z0),P(s.T(9.16,v0+0.32),z0),
                   P(s.T(9.16,v0+1.55),z0+1.75),P(s.T(9.16,v0+1.23),z0+1.75))
        s.B.g.quad('accent',P(s.T(9.16,-v0),z0),P(s.T(9.16,-v0-0.32),z0),
                   P(s.T(9.16,-v0-1.55),z0+1.75),P(s.T(9.16,-v0-1.23),z0+1.75))
    s.box(9.05,9.3,-0.14,0.14,3.15,4.35,'wall')
    s.box(9.05,9.3,-0.62,0.62,3.78,4.02,'wall')
    s.win(((9,-4.2),(9,4.2)),0.42,0.85,0.1,2.8,'door')
    s.win(((9,-4.2),(9,4.2)),0.58,0.85,0.1,2.8,'door')
    [s.band(U0,U1,V0,V1,h,h+0.08,mat='accent',off=0.04) for h in (1.1,2.2,3.3)]
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
