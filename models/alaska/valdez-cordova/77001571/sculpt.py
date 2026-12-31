#!/usr/bin/env python3
"""Cordova Post Office and Courthouse, Cordova (77001571). Evidence: 'L-shaped, 49 feet across front and 84 feet deep... low hip roof, squared brick chimneys'; front three stories 'double leaf entry doors... 12-light and 24-light double hung sashes, classical balance'; concrete construction Photo: pale three-story block, low hip roof, regular tall windows, entry canopy
Match: 448m2 at 17.5m, now Cordova Telephone Cooperative: same building reused; size/position convergence. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "77001571"; NAME = 'Cordova Post Office and Courthouse'
GERS = "f67f8e0e-3fe6-4a1e-ac1b-bbe06aabbc9a"
ANG = 90.4; EAVE = 10.2; TOTAL = 12.0
WALL = [0.84, 0.82, 0.78, 1]; ROOF = [0.4, 0.39, 0.38, 1]; ACCENT = [0.17, 0.19, 0.21, 1]; TEXTURE = "concrete"
ANCHOR = (-145.7574933, 60.5443464)
WKB = "0103000000010000000500000026b7dc4f3c3862c010d6b5acb1454e40aa10ea7d3e3862c0d51929a5b1454e40f5e450753e3862c0f1db6b9ca8454e40708b43473c3862c02d98f8a3a8454e4026b7dc4f3c3862c010d6b5acb1454e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'f67f8e0e-3fe6-4a1e-ac1b-bbe06aabbc9a', 'version': 1, 'outline': [[-145.7573623, 60.5444847], [-145.7576284, 60.5444838], [-145.7576243, 60.5442081], [-145.7573582, 60.544209], [-145.7573623, 60.5444847]]},
]
U0, U1, V0, V1 = -15.2, 15.2, -7.3, 7.3  # main block, footprint UV metres
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

install_panelization(Builder, [True, 1.7])  # stage 5: panelized walls

def proud_windows(s):
    # stage 5: rect/door openings as shallow proud boxes offset outward -
    # flat polys were diagonal-clipped by centroid-sorted (painter) renderers
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind == "flatdoor":
            return orig(seg, t, w, h0, h1, "door", mat)
        if kind not in ("rect", "door"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        vert = abs(du) < abs(dv)
        nu, nv = (dv, -du) if (dv * cu - du * cv) > 0 else (-dv, du)
        L = (nu * nu + nv * nv) ** 0.5 or 1; nu, nv = nu / L, nv / L
        def bx(half_w, off, half_d, a, b, m):
            ou, ov = cu + nu * off, cv + nv * off
            if vert: s.box(ou - half_d, ou + half_d, ov - half_w, ov + half_w, a, b, m)
            else: s.box(ou - half_w, ou + half_w, ov - half_d, ov + half_d, a, b, m)
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w / 2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win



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


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.7); proud_windows(s)
    # Stage 5: documented L plan, 49 ft front (14.9 m, across v) x 84 ft
    # deep (25.6 m, along u), set into hillside: three-storey street front
    # bar + rear leg on one side, low hip roofs, squared brick chimneys.
    seg_walls(s, 7.0, 15.2, -7.3, 7.3, 0, 10.2)                    # front bar
    s.roof_hip(7.0, 15.2, -7.3, 7.3, 10.2, 12.0, inset=3.4, over=0.35)
    seg_walls(s, -10.4, 7.0, -7.3, 0.5, 0, 10.2, sides="NSW")      # rear leg of L
    s.roof_hip(-10.4, 7.0, -7.3, 0.5, 10.2, 12.0, inset=3.2, over=0.35)
    front = ((15.2, -7.3), (15.2, 7.3))  # v -7.3 (left) to +7.3 (right)
    # ground tier: double-leaf entry at left + four small sashes to right
    s.win(front, 0.13, 1.8, 0.1, 2.9, "door")
    for t in (0.38, 0.55, 0.72, 0.89): s.win(front, t, 0.65, 1.5, 2.7)
    # second tier: 12-light over entry, three 24-light centre, 18-light right
    s.win(front, 0.13, 0.95, 4.3, 6.4)
    for t in (0.38, 0.55, 0.72): s.win(front, t, 1.15, 4.3, 6.4)
    s.win(front, 0.89, 1.0, 4.3, 6.4)
    # third tier: three centre matching below, end windows matching 18-light
    for t in (0.13, 0.89): s.win(front, t, 1.0, 7.7, 9.7)
    for t in (0.38, 0.55, 0.72): s.win(front, t, 1.15, 7.7, 9.7)
    s.box(15.2, 16.6, -6.6, -4.2, 3.15, 3.4, "trim")   # entry canopy
    s.band(7.0, 15.2, -7.3, 7.3, 9.75, 10.2, mat="trim", off=0.1)  # entablature/cornice
    # sparse evidence-based sides: series of double-hung on leg outer wall,
    # two windows + service door at tip of L, basement door only on left
    leg = ((-10.4, -7.3), (7.0, -7.3))
    for h0, h1 in ((4.3, 6.4), (7.7, 9.7)):
        for t in (0.2, 0.45, 0.7, 0.9): s.win(leg, t, 0.95, h0, h1)
    tip = ((-10.4, 0.5), (-10.4, -7.3))
    for t in (0.3, 0.55): s.win(tip, t, 0.9, 4.3, 6.2)
    s.win(tip, 0.82, 1.1, 0.1, 2.6, "door")            # service door, tip of L
    s.win(((7.0, 7.3), (15.2, 7.3)), 0.3, 1.0, 0.1, 2.5, "door")  # left basement door
    for t in (0.55, 0.8): s.win(((7.0, 7.3), (15.2, 7.3)), t, 0.95, 7.7, 9.7)
    s.chimney(-6.0, -3.4, 11.0, 12.8, w=0.9); s.chimney(6.0, -1.0, 11.0, 12.8, w=0.9)  # rear triangle + bend of L
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                  texture_from_stage=5, wall_color_from_stage=5,
                  extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))