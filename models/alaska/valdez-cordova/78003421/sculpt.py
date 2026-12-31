#!/usr/bin/env python3
"""McCarthy General Store, McCarthy (78003421). Evidence: 'two story frame with single story wing... total front 47 feet; two-story section 56 ft long'; false-front store 'entrance diagonal slash... second story rooming house, separate front entrance'; painted tongue-and-groove Photo: false-front two-story store with signage, one-story wing, metal gable roof behind parapet
Match: named McCarthy-Kennicott Historical Museum (store reused as museum) 119m2; documented front 47ft/depth 56ft = 239m2, footprint half. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "78003421"; NAME = 'McCarthy General Store'
GERS = "fc075c69-8448-4f16-94ed-38aaebc1eed0"
ANG = 29.4; EAVE = 6.4; TOTAL = 8.6
WALL = [0.72, 0.66, 0.56, 1]; ROOF = [0.48, 0.47, 0.45, 1]; ACCENT = [0.18, 0.17, 0.16, 1]; TEXTURE = "siding"
ANCHOR = (-142.9207806, 61.434782775)
WKB = "01030000000100000005000000acadd85f76dd61c056a1dc11a9b74e403ad5b55178dd61c099b047f2a6b74e40f844e8b177dd61c0ac3b16dba4b74e406a1d0bc075dd61c0d46cd4f9a6b74e40acadd85f76dd61c056a1dc11a9b74e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'fc075c69-8448-4f16-94ed-38aaebc1eed0', 'version': 1, 'outline': [[-142.9207, 61.4348471], [-142.9209374, 61.4347823], [-142.9208612, 61.4347185], [-142.9206238, 61.4347832], [-142.9207, 61.4348471]]},
]
U0, U1, V0, V1 = -7.3, 7.3, -4.1, 4.1  # main block, footprint UV metres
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
    # Stage 5: documented total front 47 ft (14.3 m across v): two-storey
    # false-front store (56 ft / 17.1 m deep along u) + single-storey south
    # wing at front portion. Diagonal-slash NW entrance, separate upstairs
    # front entrance, large front sign bands.
    main = [(-8.53, -4.8), (8.53, -4.8), (8.53, 2.9), (6.63, 4.8), (-8.53, 4.8)]  # chamfered NW corner
    s.prism(main, 0, 6.4)
    s.roof_gable(-8.53, 8.53, -4.8, 4.8, 6.4, 8.2, axis="u", over=0.3)
    seg_walls(s, 2.0, 8.53, -9.53, -4.8, 0, 3.4, sides="SEW")   # one-storey south wing
    s.roof_shed_v(2.0, 8.53, -9.53, -4.8, 3.4, 4.3, over=0.25)
    s.box(8.28, 8.68, -4.8, 4.8, 6.4, 8.6, "wall")               # false-front parapet
    s.box(8.68, 8.78, -4.4, 4.4, 7.5, 8.3, "trim")               # masthead sign band
    s.box(8.53, 8.63, -4.4, 1.8, 3.1, 3.75, "trim")              # GROCERIES & MEAT / HARDWARE sign band
    diag = ((8.53, 2.9), (6.63, 4.8))
    s.win(diag, 0.5, 1.25, 0.1, 2.7, "flatdoor")                 # diagonal-slash entrance
    s.prism([(8.53, 2.9), (6.63, 4.8), (8.53, 4.8)], 2.85, 3.0, mat="trim", cap="trim")  # triangular overhang
    front = ((8.53, -4.8), (8.53, 2.9))
    s.win(front, 0.16, 1.0, 0.1, 2.6, "door")                    # separate upstairs front entrance
    s.box(8.53, 9.5, -4.1, -2.9, 0, 0.35, "trim")                # entry landing/step
    s.win(front, 0.62, 1.7, 0.7, 2.7)                            # large store window
    for t in (0.3, 0.68): s.win(front, t, 0.9, 4.3, 5.9)         # upper front windows (photo)
    wing_front = ((8.53, -9.53), (8.53, -4.8))
    s.win(wing_front, 0.32, 1.1, 0.8, 2.5)
    s.win(wing_front, 0.74, 0.95, 0.1, 2.4, "door")
    north = ((-8.53, 4.8), (6.63, 4.8))                          # sparse, photo-evidenced
    for t in (0.25, 0.55, 0.85): s.win(north, t, 0.85, 4.3, 5.8)
    for t in (0.35, 0.75): s.win(north, t, 0.9, 1.1, 2.6)
    s.box(-3.5, 1.5, 4.8, 4.9, 3.0, 3.6, "trim")                 # GENERAL MERCHANDISE north sign band
    s.win(((-8.53, 4.8), (-8.53, -4.8)), 0.5, 0.95, 0.1, 2.5, "door")  # smaller rear door
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                  texture_from_stage=5, wall_color_from_stage=5,
                  extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))