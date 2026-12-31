#!/usr/bin/env python3
"""St. Sergius Chapel, Chuathbaluk (80004585). Evidence read/seen:
nomination Section 7 (thematic pp.35-36) + Photos p.1. Centrally balanced
tri-part design W-E 12'3/26'9/14'6 long, 12'5/23'11/15'1 wide; nave low
hip roof with octagonal cylinder + onion dome + high cross, end chambers
medium gabled each with lesser onion/cross, open porch west with gable
roof, double-leaf doors, shingle walls, galvanized roofs, white trim and
skirt, raised on pilings (photo). Name-matched footprint 86 m from NRHP
point, outline stepped/loose; model to nomination dims inside it.
Sculpt origin = footprint ring vertex-mean anchor. No arguments."""
import math, sys
from pathlib import Path

REF = "80004585"; NAME = "St. Sergius Chapel"
GERS = "cd22b7d4-053a-49a6-92b3-1d089c4a621b"
ANG = 128.6; EAVE = 3.8; TOTAL = 7.8
WALL = [0.23, 0.16, 0.11, 1]; ROOF = [0.72, 0.73, 0.72, 1]  # dark shingle / galvanized
ACCENT = [0.12, 0.11, 0.1, 1]; TEXTURE = "shingle-wall"
ANCHOR = (-159.24408885833333, 61.57161601666667)
WKB = "0103000000010000000d000000d13b1570cfe763c0ba0155922bc94e409f61c504d0e763c066cfaff72cc94e40a1e2ee62d0e763c0909614692cc94e402a3cc32fd0e763c0ae539bee2bc94e402a6ad553d0e763c0e4ae14b82bc94e40d4015a04d0e763c0550ed2f82ac94e40846d1f4dd0e763c02c05ee8a2ac94e4096ad9a8ccfe763c0d3abb7bc28c94e40197849f7cee763c0fe5eaf5527c94e400502f802cee763c0cda6c8c628c94e40557c8d6ecee763c0df2527c929c94e405490fa46cfe763c0c06268d02bc94e40d13b1570cfe763c0ba0155922bc94e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'cd22b7d4-053a-49a6-92b3-1d089c4a621b', 'version': 3, 'outline': [[-159.244072, 61.571642], [-159.244143, 61.571685], [-159.244188, 61.571668], [-159.244163, 61.571653], [-159.244181, 61.571647], [-159.244143, 61.571624], [-159.244177, 61.571611], [-159.244086, 61.571556], [-159.244014, 61.571513], [-159.243898, 61.571557], [-159.243949, 61.571588], [-159.244052, 61.57165], [-159.244072, 61.571642]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model, P)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
install_panelization(Builder, [True, 1.7])  # stage 5: panelized walls

def proud_windows(s):
    # stage 5: rect/door openings as shallow proud boxes offset outward -
    # flat polys were diagonal-clipped by centroid-sorted (painter) renderers
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        vert = abs(du) < abs(dv)
        # outward normal in uv, pointing away from model centre
        nu, nv = (dv, -du) if (dv * cu - du * cv) > 0 else (-dv, du)
        L = (nu * nu + nv * nv) ** 0.5 or 1; nu, nv = nu / L, nv / L
        def bx(half_w, off, half_d, a, b, m):
            ou, ov = cu + nu * off, cv + nv * off
            if vert: s.box(ou - half_d, ou + half_d, ov - half_w, ov + half_w, a, b, m)
            else: s.box(ou - half_w, ou + half_w, ov - half_d, ov + half_d, a, b, m)
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")  # surround
        bx(w / 2, 0.09, 0.09, h0, h1, mat)                          # sash/leaf
        bx(0.035, 0.17, 0.03, h0, h1, "trim")                       # mullion/stile
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win

def cross(s, u, v, h0, h1, w=0.09):
    s.box(u - w / 2, u + w / 2, v - w / 2, v + w / 2, h0, h1, "trim")
    s.box(u - 0.32, u + 0.32, v - w / 2, v + w / 2, h1 - 0.42, h1 - 0.42 + w, "trim")
    s.box(u - 0.22, u + 0.22, v - w / 2, v + w / 2, h0 + 0.28, h0 + 0.28 + w, "trim")

def onion(s, u, v, r, h_drum, h_top):
    # stage 5 true onion profile: octagonal drum, bulbous belly, neck tip
    s.cyl(u, v, r * 0.80, h_drum, h_drum + r * 0.55, "wall", seg=8)
    s.cyl(u, v, r * 1.02, h_drum + r * 0.55, h_drum + r * 1.05, "roof", seg=8)
    s.cone(u, v, r * 1.02, h_drum + r * 1.05, h_top - r * 0.35, "roof", seg=8)
    s.cone(u, v, r * 0.34, h_top - r * 0.35, h_top, "roof", seg=8)
    cross(s, u, v, h_top - 0.05, h_top + 0.95)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.7); proud_windows(s)
    # Massing: tri-part W-E vestibule / nave / altar to nomination dims
    s.walls(-8.6, -4.9, -1.9, 1.9, 0.55, 3.0)             # vestibule (raised, photo)
    s.roof_gable(-8.6, -4.9, -1.9, 1.9, 3.0, 3.85, axis="u", over=0.35)  # medium gable
    s.walls(-4.9, 3.3, -3.65, 3.65, 0.55, EAVE)           # nave 26'9 x 23'11
    s.roof_hip(-4.9, 3.3, -3.65, 3.65, EAVE, 4.65, inset=3.4, over=0.4)  # LOW hip (text)
    s.walls(3.3, 7.7, -2.3, 2.3, 0.55, 3.2)               # altar 14'6 x 15'1
    s.roof_gable(3.3, 7.7, -2.3, 2.3, 3.2, 4.05, axis="u", over=0.35)
    for pu, pv in ((-9.9, -1.7), (-9.9, 1.7), (-8.7, -1.7), (-8.7, 1.7)):
        s.box(pu - 0.11, pu + 0.11, pv - 0.11, pv + 0.11, 0.55, 2.75, "trim")  # porch posts
    s.box(-10.1, -8.6, -1.9, 1.9, 0.35, 0.6, "trim")      # porch deck
    s.roof_gable(-10.1, -8.55, -1.95, 1.95, 2.7, 3.3, axis="u", over=0.25)  # low porch gable
    onion(s, -0.8, 0, 1.45, 4.35, 6.85)                     # nave onion dome + high cross
    onion(s, -6.75, 0, 0.8, 3.7, 5.35)                  # lesser domes, end chambers
    onion(s, 5.5, 0, 0.75, 3.9, 5.5)
    # === stage 2: openings/features ===
    south = ((-4.9, -3.65), (3.3, -3.65))
    for t in (0.27, 0.39, 0.61, 0.73):                   # paired vertical sashes (text)
        s.win(south, t, 0.72, 1.45, 3.25)
    north = ((3.3, 3.65), (-4.9, 3.65))
    for t in (0.27, 0.39, 0.61, 0.73):
        s.win(north, t, 0.72, 1.45, 3.25)
    s.win(((3.3, -2.3), (7.7, -2.3)), 0.5, 0.95, 1.5, 2.9)   # altar 3-pane windows
    s.win(((7.7, 2.3), (3.3, 2.3)), 0.5, 0.95, 1.5, 2.9)
    s.win(((-8.6, 1.9), (-8.6, -1.9)), 0.5, 1.5, 0.6, 2.7, "door")  # double-leaf entry
    s.win(((-8.6, 1.9), (-8.6, -1.9)), 0.5, 0.65, 3.05, 3.75, "arch")  # bell opening, W gable (text)
    s.cone(-8.75, 0, 0.2, 3.15, 3.6, "accent", seg=10)   # hanging bell
    s.win(((-8.6, -1.9), (-4.9, -1.9)), 0.45, 0.95, 0.6, 2.5, "door")  # S vestibule door
    s.win(((-4.9, 1.9), (-8.6, 1.9)), 0.5, 0.8, 1.7, 2.6)    # half-height N window
    s.steps(((-10.1, 1.9), (-10.1, -1.9)), 0.5, w=1.7, top=0.55, n=3)
    s.rail(((-10.0, -1.8), (-8.7, -1.8)), 0.6, 1.45, n=6)    # porch rails (photo)
    s.rail(((-10.0, 1.8), (-8.7, 1.8)), 0.6, 1.45, n=6)
    # === stage 3: materials/refinement ===
    s.band(-4.9, 3.3, -3.65, 3.65, 0.05, 0.8, mat="trim", off=0.06)  # white skirt (photo)
    s.band(-8.6, -4.9, -1.9, 1.9, 0.05, 0.8, mat="trim", off=0.06)
    s.band(3.3, 7.7, -2.3, 2.3, 0.05, 0.8, mat="trim", off=0.06)
    for pu in (-4.2, -0.8, 2.6):                          # pilings under nave (photo)
        for pv in (-3.3, 3.3):
            s.box(pu - 0.12, pu + 0.12, pv - 0.12, pv + 0.12, 0, 0.6, "accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Nave eave 3.8 m / high cross 9.6 m from Photo p.1 proportion; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge; name-matched, footprint wrong-shape"}))
