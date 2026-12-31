#!/usr/bin/env python3
"""Saint Philip's Episcopal Church, Wrangell (87000654). Evidence
read/seen: nomination Section 7 + Photos #2-3 (entry/fishscale pediment,
exterior). Built 1903, single story 50x30 ft, T plan, cross-gable roof,
white 8-inch drop siding, dark brown sash/trim, front facade three bays
with four-cornered arch recessed double door, gabled pediment with
fish-scale shingles and cross, octagonal bell tower with arched openings
and tall shingled cap on roof intersection, three arched stained-glass
windows rear gable (1939). Assumptive match 14.5 m; footprint outline is a
merged complex (25x13.9 m), model to nomination dims inside it.
Sculpt origin = footprint ring vertex-mean anchor. No arguments."""
import math, sys
from pathlib import Path

REF = "87000654"; NAME = "Saint Philip's Episcopal Church"
GERS = "34b49708-5fd6-46c1-b190-9e6ab33dc48d"
ANG = 155.9; EAVE = 3.6; TOTAL = 10.0
WALL = [0.96, 0.95, 0.91, 1]; ROOF = [0.32, 0.28, 0.25, 1]  # white siding / dark shingle
ACCENT = [0.16, 0.13, 0.11, 1]; TEXTURE = "clapboard"
ANCHOR = (-132.37994995833333, 56.47254265)
WKB = "0103000000010000000d00000083bef4f6278c60c032c7f2ae7a3c4c4030f14751278c60c0aa59b1097a3c4c406fec7eba268c60c0736891ed7c3c4c40931e8656278c60c0969a98897d3c4c407bc5ae48278c60c0ae388bcd7d3c4c4056702eb4298c60c09504f236803c4c40617770662a8c60c09cb92ccb7c3c4c40bbd97ae1298c60c0c07ba2467c3c4c40d6404ef3298c60c04aa764ef7b3c4c408c417111298c60c0e557bd0d7b3c4c40cadde7f8288c60c0085cb2857b3c4c40f41a16fe278c60c0c758b78b7a3c4c4083bef4f6278c60c032c7f2ae7a3c4c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '34b49708-5fd6-46c1-b190-9e6ab33dc48d', 'version': 1, 'outline': [[-132.379878, 56.472494], [-132.379799, 56.472474], [-132.379728, 56.472563], [-132.379802, 56.472581], [-132.379795, 56.472589], [-132.380091, 56.472663], [-132.380176, 56.472558], [-132.380112, 56.472543], [-132.380121, 56.472532], [-132.380013, 56.472505], [-132.380001, 56.47252], [-132.379882, 56.47249], [-132.379878, 56.472494]]},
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


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.7); proud_windows(s)
    # stage 5: documented 50x30 ft T plan inside merged-complex footprint:
    # nave 15.24 m long, total depth incl. front cross-arm 9.2 m (30 ft)
    s.walls(-7.62, 7.62, -3.8, 3.8, 0, EAVE)              # nave block
    s.roof_gable(-7.62, 7.62, -3.8, 3.8, EAVE, 5.7, axis="u", over=0.4)
    s.walls(-2.2, 2.2, 3.8, 5.4, 0, EAVE)               # front cross-arm of T
    s.roof_gable(-2.2, 2.2, 3.4, 5.4, EAVE, 5.5, axis="v", over=0.3)
    # fish-scale pediment tympanum: stepped shingle courses on front gable
    for i, (hw, hh) in enumerate(((2.0, 3.85), (1.6, 4.3), (1.2, 4.75), (0.8, 5.15))):
        s.box(-hw, hw, 5.4, 5.52, hh, hh + 0.22, "trim")
    s.cyl(0, 2.2, 0.95, 4.9, 6.9, "wall", seg=8)         # octagonal bell tower barrel
    s.cone(0, 2.2, 1.28, 6.9, 9.3, "roof", seg=8)        # tall shingled cap
    for a in (0, 90, 180, 270):                           # arched tower openings
        du, dv = 0.93 * math.cos(math.radians(a)), 0.93 * math.sin(math.radians(a))
        s.box(du - 0.2, du + 0.2, 2.2 + dv - 0.2, 2.2 + dv + 0.2, 5.65, 6.6, "accent")
    # three-bay front: centre four-cornered arch + recessed double door,
    # single 2-over-2 windows in first/third bays (text)
    s.win(((2.2, 5.4), (-2.2, 5.4)), 0.5, 1.85, 0.3, 3.15, "arch")
    s.win(((2.2, 5.4), (-2.2, 5.4)), 0.5, 1.3, 0.3, 2.5, "rect")
    s.steps(((2.2, 5.4), (-2.2, 5.4)), 0.5, w=2.3, top=0.35, n=3)
    front = ((7.62, 3.8), (-7.62, 3.8))
    for t in (0.16, 0.84):                                # front side bays
        s.win(front, t, 1.0, 1.25, 2.95)
    for t in (0.32, 0.68):                                # nave windows flanking arm
        s.win(front, t, 0.95, 1.25, 2.95)
    north = ((-7.62, -3.8), (7.62, -3.8))
    for t in (0.16, 0.39, 0.61, 0.84):                    # regular 2-over-2 row
        s.win(north, t, 0.95, 1.25, 2.95)
    rear = ((7.62, -3.8), (7.62, 3.8))                    # 3 arched stained-glass (1939)
    for t in (0.25, 0.5, 0.75):
        s.win(rear, t, 0.8, 1.35, 3.3, "gothic")
    s.win(((-7.62, 3.8), (-7.62, -3.8)), 0.5, 1.0, 1.25, 2.95)
    s.band(-7.62, 7.62, -3.8, 3.8, 0, 0.45, mat="trim", off=0.06)   # light foundation
    s.band(-2.2, 2.2, 3.8, 5.4, 0, 0.45, mat="trim", off=0.06)
    cross(s, 0, 5.15, 5.4, 6.2)                          # cross on pediment ridge
    cross(s, 0, 2.2, 9.25, 10.0)                         # spire cross
    s.chimney(-5.6, -1.2, 5.0, 6.4, 0.55, mat="accent")    # chimney (photo)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.6 m / spire cross 10.3 m from Photo #3 proportion; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge; assumptive match, footprint one-of-several (merged complex)"}))
