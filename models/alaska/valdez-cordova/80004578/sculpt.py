#!/usr/bin/env python3
"""St. Michael the Archangel Church, Cordova (80004578). Evidence: 'rectangular shape medium gable roof, modest entry vestibule echoing main roof; north/south walls three double hung 12-pane sashes each' 'squared cupola pyramidal roof, high cross; second cross over west gable'; white church Photo: white steep-gabled church, entry vestibule, small cupola with cross, snow
Match: named St Michael the Archangel Church exact-name 238m2 despite point 239m away. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "80004578"; NAME = 'St. Michael the Archangel Church'
GERS = "fc8de3a4-837c-4783-9af5-bdab7853aed4"
ANG = 2.1; EAVE = 3.6; TOTAL = 8.6
WALL = [0.88, 0.87, 0.83, 1]; ROOF = [0.38, 0.37, 0.36, 1]; ACCENT = [0.2, 0.26, 0.34, 1]; TEXTURE = "siding"
ANCHOR = (-145.7443804, 60.542458775)
WKB = "01030000000100000005000000818d356dd03762c0d253e41071454e40af1c6b90d33762c0b4b002d770454e40a3e47a80d33762c0045aba826d454e407555455dd03762c0b6bc72bd6d454e40818d356dd03762c0d253e41071454e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'fc8de3a4-837c-4783-9af5-bdab7853aed4', 'version': 1, 'outline': [[-145.7441927, 60.542513], [-145.7445757, 60.5425061], [-145.7445681, 60.5424045], [-145.7441851, 60.5424115], [-145.7441927, 60.542513]]},
]
U0, U1, V0, V1 = -10.5, 10.5, -5.6, 5.6  # main block, footprint UV metres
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
    # Stage 5: shrunk to documented scale - interior 44x23 ft (13.4x7.0 m)
    # nave inside oversize footprint, vestibule inside footprint, medium
    # gable, squared cupola/pyramidal roof, three crosses.
    seg_walls(s, -4.5, 8.9, -3.5, 3.5, 0, 3.6)
    s.roof_gable(-4.5, 8.9, -3.5, 3.5, 3.6, 6.4, axis="u", over=0.35)
    seg_walls(s, -7.5, -4.5, -2.2, 2.2, 0, 2.9)                # entry vestibule echoing main roof
    s.roof_gable(-7.5, -4.5, -2.2, 2.2, 2.9, 4.4, axis="u", over=0.3)
    for seg in (((-4.5, 3.5), (8.9, 3.5)), ((8.9, -3.5), (-4.5, -3.5))):
        for t in (0.22, 0.5, 0.78): s.win(seg, t, 0.85, 1.15, 2.85)  # three 12-pane double-hung sashes each long wall, rectangular
    east = ((8.9, -3.5), (8.9, 3.5))
    for t in (0.3, 0.7): s.win(east, t, 0.85, 1.15, 2.85, mat="wall")  # two boarded-up altar windows
    s.win(((-7.5, -2.2), (-7.5, 2.2)), 0.5, 1.15, 0.1, 2.35, "door")  # west entry
    s.box(-0.9, 0.9, -0.9, 0.9, 5.9, 7.0, "wall")              # squared cupola
    s.win(((-0.9, -0.9), (-0.9, 0.9)), 0.5, 0.6, 6.15, 6.8)   # cupola opening (photo)
    s.pyramid(0, 0, 1.15, 1.15, 7.0, 7.95)
    def cross(u, v, h0, h1):
        s.box(u - 0.05, u + 0.05, v - 0.05, v + 0.05, h0, h1, "trim")
        s.box(u - 0.28, u + 0.28, v - 0.05, v + 0.05, h1 - 0.38, h1 - 0.28, "trim")
        s.box(u - 0.18, u + 0.18, v - 0.05, v + 0.05, h0 + 0.22, h0 + 0.32, "trim")
    cross(0, 0, 7.9, 8.6)        # high cross on cupola
    cross(-4.5, 0, 6.35, 6.95)   # second cross over west gable
    cross(-7.62, 0, 2.55, 3.1)   # third cross above west entrance door
    s.cyl(3.2, -1.6, 0.08, 5.0, 6.1, mat="trim", seg=8)  # stovepipe (photo)
    s.band(-4.5, 8.9, -3.5, 3.5, 0, 0.35, mat="trim", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                  texture_from_stage=5, wall_color_from_stage=5,
                  extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))