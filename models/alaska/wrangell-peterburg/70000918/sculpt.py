#!/usr/bin/env python3
"""Chief Shakes Historic Site, Wrangell (70000918). Evidence read/seen:
nomination description + Photos pp.1,3,5 (front facade/site; painted
raven screen with oval door). 1940 CCC replica Tlingit community house:
massive posts/beams, cedar shake roof with smoke hole, heavy adz-hewn
plank facade, stylized raven painted on front screen. Nine totem poles
around the house are site features, flagged not modelled. Footprint
13.9x13.2 m near-square matches clan-house plan. Sculpt origin =
footprint ring vertex-mean anchor. No arguments."""
import math, sys
from pathlib import Path

REF = "70000918"; NAME = "Chief Shakes Historic Site"
GERS = "9891ced2-ff20-4d3d-892a-070df3155444"
ANG = -50.6; EAVE = 3.4; TOTAL = 11.0  # tallest totem pole
WALL = [0.43, 0.33, 0.24, 1]; ROOF = [0.37, 0.31, 0.25, 1]  # weathered cedar plank/shake
ACCENT = [0.3, 0.16, 0.12, 1]; TEXTURE = "shingle-wall"
ANCHOR = (-132.380783825, 56.465683525)
WKB = "01030000000100000005000000dc27ec472f8c60c0f6bd3c539e3b4c4082d94ea5308c60c0ec7717de9b3b4c40387e4d7b2f8c60c0760b6eb5983b4c40ad1cb51d2e8c60c016116a2b9b3b4c40dc27ec472f8c60c0f6bd3c539e3b4c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '9891ced2-ff20-4d3d-892a-070df3155444', 'version': 1, 'outline': [[-132.380772, 56.465769], [-132.380938, 56.465694], [-132.380796, 56.465598], [-132.380629, 56.465673], [-132.380772, 56.465769]]},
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


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.7); proud_windows(s)
    # Massing: near-square clan house, gable ridge front-to-back, plank walls
    s.walls(-6.6, 6.6, -6.3, 6.3, 0, EAVE)
    s.roof_gable(-6.6, 6.6, -6.3, 6.3, EAVE, 5.2, axis="v", over=0.45)  # low clan-house roof
    # === stage 2: openings/features ===
    # stage 5: identity facade - painted/carved screen, oval mouth door,
    # formline eye/ovoid motifs (representative, photo p.5), totem poles
    s.box(-3.4, 3.4, -6.62, -6.3, 0, 4.9, "accent")       # front screen panel
    seg = ((-3.4, -6.62), (3.4, -6.62))
    for wid, mat, off in ((1.6, "trim", 0.1), (1.3, "accent", 0.16)):
        o = [(0.5 * math.cos(2 * math.pi * i / 20),
              1.45 + 1.3 * math.sin(2 * math.pi * i / 20)) for i in range(20)]
        s.B.poly(s.T(*seg[0]), s.T(*seg[1]), 0.5, wid, o, mat, off)  # oval door
    for t in (0.32, 0.68):                                # screen eyes
        s.win(seg, t, 0.85, 3.7, 4.55, "disc", mat="trim")
        s.win(seg, t, 0.4, 3.92, 4.32, "disc")
    for t in (0.13, 0.87):                                # side ovoids
        s.win(seg, t, 0.7, 1.9, 2.6, "disc", mat="trim")
    for t in (0.3, 0.7):
        s.win(seg, t, 0.55, 0.45, 1.0, "disc", mat="trim")
    s.box(-3.4, 3.4, -6.7, -6.62, 4.62, 4.9, "trim")      # screen brow band
    for pu in (-3.85, 3.85):                              # carved houseposts flanking screen
        s.box(pu - 0.3, pu + 0.3, -6.85, -6.35, 0, 5.2, "accent")
        s.win(((pu - 0.3, -6.85), (pu + 0.3, -6.85)), 0.5, 0.45, 3.9, 4.35, "disc", mat="trim")
        s.win(((pu - 0.3, -6.85), (pu + 0.3, -6.85)), 0.5, 0.45, 2.4, 2.85, "disc", mat="trim")
    for pu in (-6.6, 6.6):                                # massive corner posts
        for pv in (-6.3, 6.3):
            s.box(pu - 0.22, pu + 0.22, pv - 0.22, pv + 0.22, 0, EAVE, "accent")
    s.box(-6.85, 6.85, -6.55, -6.3, 3.15, 3.45, "accent")  # front beam
    # === stage 3: materials/refinement ===
    s.box(-1.0, 1.0, -1.0, 1.0, 4.95, 5.3, "accent")      # smoke-hole curb on ridge
    s.box(-0.75, 0.75, -0.75, 0.75, 5.3, 5.38, "trim")    # smoke-hole opening rim
    for pu in (-5.5, -4.4, 4.4, 5.5):                     # facade plank battens
        s.box(pu - 0.09, pu + 0.09, -6.42, -6.3, 0, EAVE, "accent")
    for pv in (-4.2, -2.1, 0, 2.1, 4.2):                  # side plank battens
        for pu in (-6.6, 6.6):
            s.box(pu - 0.09, pu + 0.09, pv - 0.09, pv + 0.09, 0, EAVE, "accent")
    # nine totem poles around the house (text): representative site
    # components in front, stacked figure segments + wing crossbars
    poles = [(-12, -8.5, 6.5), (-9, -9.5, 8), (-6, -8.8, 5.5), (-3.2, -10, 11),
             (3.2, -10, 6), (6, -8.8, 9), (9, -9.5, 6.5), (12, -8.5, 8), (0, -12.5, 7)]
    for i, (pu, pv, ph) in enumerate(poles):
        s.cyl(pu, pv, 0.28, 0, ph, "accent", seg=10)
        h = 0.4
        while h < ph - 0.8:
            s.box(pu - 0.36, pu + 0.36, pv - 0.18, pv + 0.18, h, h + 0.6,
                  "trim" if int(h * 2) % 3 == 0 else "accent")
            h += 1.35
        if i % 3 == 0:
            s.box(pu - 1.1, pu + 1.1, pv - 0.14, pv + 0.14, ph - 0.7, ph - 0.35, "accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.4 m / ridge 5.6 m from Photos pp.3,5 proportion; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge; totem poles modelled as representative site components; footprint one-of-several"}))
