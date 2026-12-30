#!/usr/bin/env python3
"""Gakona Roadhouse, Gakona (77001579). Evidence: 'two-story rectangular log structure... original 20 X 30 feet, one-story 15 X 30 lean-to east; corrugated metal medium-gabled roof' 'doorway center of 20-foot side bordered by three 9-pane windows, one above door'; saddle-corner horizontal logs Photo: two-story log gable front, central door, 9-pane windows, metal roof
Match: point-in-footprint Gakona Lodge complex 364m2 vs documented roadhouse ~98m2; documented log roadhouse modeled inside footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "77001579"; NAME = 'Gakona Roadhouse'
GERS = "9564660b-6dec-46b3-8139-a4cc64b7a3f4"
ANG = 159.0; EAVE = 5.2; TOTAL = 7.4
WALL = [0.42, 0.32, 0.22, 1]; ROOF = [0.55, 0.56, 0.55, 1]; ACCENT = [0.85, 0.82, 0.74, 1]; TEXTURE = "log"
ANCHOR = (-145.30312136666666, 62.30233274166667)
WKB = "0103000000010000000d000000d92c4d00b42962c00ff857eab4264f4011798148b52962c002d4d4b2b5264f401a2dacc0b52962c0aa66310cb3264f40e2e07778b42962c0b78ab443b2264f40dcdb8882b42962c02ea7a90ab2264f402210f978b22962c04046e5cbb0264f4051c2a794b22962c08854072fb0264f40e7fae362b12962c0e271f673af264f40e7429bd2b02962c0691b7fa2b2264f4073d5e18db12962c010a26b15b3264f40fc2eb65ab12962c00f12fd35b4264f40952fc3dab32962c0918ebcbdb5264f40d92c4d00b42962c00ff857eab4264f40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '9564660b-6dec-46b3-8139-a4cc64b7a3f4', 'version': 1, 'outline': [[-145.3032228, 62.3023961], [-145.3033793, 62.30242], [-145.3034366, 62.3023391], [-145.3032801, 62.3023152], [-145.3032849, 62.3023084], [-145.3030362, 62.3022704], [-145.3030494, 62.3022517], [-145.3029036, 62.3022294], [-145.3028348, 62.3023265], [-145.3029241, 62.3023402], [-145.3028997, 62.3023746], [-145.3032049, 62.3024213], [-145.3032228, 62.3023961]]},
]
U0, U1, V0, V1 = -4.6, 4.6, -3.0, 3.0  # main block, footprint UV metres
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
    # Stage 5: documented 20x30 ft (6.1x9.1 m) two-storey log block, front
    # on the 20-ft gable end (+u), + one-storey 15x30 ft lean-to on east
    # (+v) side. Openings cut to documented pattern only.
    seg_walls(s, -4.57, 4.57, -3.05, 3.05, 0, 5.2)
    s.roof_gable(-4.57, 4.57, -3.05, 3.05, 5.2, 7.4, axis="u", over=0.35)  # corrugated metal, medium gable
    seg_walls(s, -4.57, 4.57, 3.05, 7.62, 0, 3.0, sides="NEW")
    s.roof_shed_v(-4.57, 4.57, 3.05, 7.62, 4.1, 3.0, over=0.25)
    front = ((4.57, -3.05), (4.57, 3.05))
    s.win(front, 0.5, 1.0, 0.1, 2.0, "door")            # centre door, 20-ft side
    for t in (0.18, 0.82): s.win(front, t, 0.85, 1.0, 2.2)  # two 9-pane flanking
    s.win(front, 0.5, 0.85, 3.5, 4.8)                  # third 9-pane above door, head below eave
    s.win(((4.57, 3.05), (4.57, 7.62)), 0.5, 0.61, 1.2, 2.11)  # small 2x3 ft lean-to south window
    east = ((-4.57, 7.62), (4.57, 7.62))
    for t in (0.25, 0.5, 0.75): s.win(east, t, 0.7, 1.2, 2.2)   # three small east lean-to windows
    s.win(((-4.57, 7.62), (-4.57, 3.05)), 0.5, 0.95, 0.1, 2.1, "door")  # lean-to north door
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                  texture_from_stage=5, wall_color_from_stage=5,
                  extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))