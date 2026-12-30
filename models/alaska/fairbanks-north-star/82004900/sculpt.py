#!/usr/bin/env python3
"""Chena Pump House, Fairbanks (82004900). Evidence: Original building 20ft wide x 108ft long, shallow gabled bay 8ft deep x 20ft wide projecting from middle of south side; simple gable roof length of building; five skylights spanned roof gable; corrugated siding; later north gabled entry + south flat-roof kitchen wing
Match: tiny 19.9m2 candidate 0 at 19m rejected; named The Pump House Restaurant & Saloon candidate 1, 1000.9m2/50.9x40m at 154.5m, at published coords 64.831389,-147.884722 / 796 Chena Pump Rd: converted pump house in merged restaurant footprint, documented 20x108ft building modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "82004900"; NAME = 'Chena Pump House'
GERS = "d0a1772c-c8ec-4535-a968-99934d18f193"
ANG = 9.9; EAVE = 4.6; TOTAL = 7.6
WALL = [0.58, 0.56, 0.52, 1]; ROOF = [0.45, 0.44, 0.42, 1]; ACCENT = [0.22, 0.24, 0.26, 1]; TEXTURE = "metal"
ANCHOR = (-147.88477077857144, 64.83131956428572)
WKB = "0103000000010000000f0000009524743c4b7c62c0f1f85168343550400a7778194f7c62c0267ca5e235355040f2c17cc34e7c62c0f0aa628536355040a59762584f7c62c0798e6dbe36355040bc4c5eae4f7c62c0af5fb01b36355040e5075339527c62c05ba3d4143735504049827005547c62c0aa3583ae33355040af923424537c62c0c8201c583335504061dee34c537c62c016a75a0b333550401855d0fe517c62c0ec866d8b323550408059ebd5517c62c069609ad832355040e1568b994e7c62c0a57e839b31355040ded8fd744d7c62c05d6a29c533355040f72004e44b7c62c0f876a62b333550409524743c4b7c62c0f1f8516834355040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'd0a1772c-c8ec-4535-a968-99934d18f193', 'version': 1, 'outline': [[-147.8841841, 64.8313237], [-147.8846557, 64.8314139], [-147.8846147, 64.8314527], [-147.8846857, 64.8314663], [-147.8847267, 64.8314275], [-147.8850371, 64.8314869], [-147.8852565, 64.8312794], [-147.8851491, 64.8312588], [-147.8851685, 64.8312405], [-147.8850092, 64.83121], [-147.8849897, 64.8312284], [-147.8845947, 64.8311528], [-147.8844552, 64.8312848], [-147.884264, 64.8312482], [-147.8841841, 64.8313237]]},
]
U0, U1, V0, V1 = -16.5, 16.5, -3.05, 3.05  # main block, footprint UV metres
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
    seg_walls(s, -16.5, 16.5, -3.05, 3.05, 0, 4.6)
    s.roof_gable(-16.5,16.5,-3.05,3.05,4.6,7.0,axis='u',over=0.35)
    seg_walls(s, -3.05, 3.05, -5.5, -3.05, 0, 3.0)  # stage5: 8x20ft shallow-gabled south bay
    s.roof_gable(-3.05,3.05,-5.5,-3.05,3.0,4.15,axis='v',over=0.3)
    # === stage 2: openings/features ===
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(((U0,V1),(U1,V1)),t,1.0,1.8,3.5,'rect')
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(((U1,V0),(U0,V0)),t,1.0,1.8,3.5,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.8,3.5,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.8,3.5,'rect')
    # === stage 3: materials/refinement ===
    [s.box(u-1.05,u+1.05,-0.85,0.85,6.82,7.02,'accent') for u in (-13,-6.5,0,6.5,13)]; [s.box(u-1.18,u+1.18,-0.98,0.98,6.72,6.84,'trim') for u in (-13,-6.5,0,6.5,13)]; s.box(-2.2,2.2,3.05,5.4,0,3.4,'wall'); s.roof_gable(-2.2,2.2,3.05,5.4,3.4,5.0,axis='v',over=0.25); s.win(((-2.2,5.4),(2.2,5.4)),0.5,1.6,0.1,2.8,'door'); seg_walls(s,-7.5,7.5,-8.0,-5.5,0,3.0); s.roof_shed_v(-7.5,7.5,-8.0,-5.5,2.85,3.45,over=0.25); [s.win(((-7.5,-8.0),(7.5,-8.0)),t,1.1,1.2,2.6,'rect') for t in (0.15,0.35,0.65,0.85)]; s.win(((-7.5,-8.0),(7.5,-8.0)),0.5,1.2,0.1,2.5,'door')  # stage5: kitchen wing with openings, not blank slab

    # stage 5: south-bay windows/door
    for t in (0.25,0.75): s.win(((-3.05,-5.5),(3.05,-5.5)),t,1.0,1.1,2.5,'rect')
    s.win(((-3.05,-5.5),(3.05,-5.5)),0.5,1.1,0.1,2.4,'door')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
