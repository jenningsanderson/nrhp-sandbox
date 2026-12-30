#!/usr/bin/env python3
"""Ketchikan Federal Building (05000897). Evidence: nomination Section 7 +
Photos p.1 (north elevation). Six-story L-shaped cast-concrete Modern Movement
block (1937-38), main section 50x117 ft, single-story 49x51 ft wing on NW side
of facade, flat roof, plane surfaces, large punched windows. Name-matched
Overture footprint is ~2x the documented area (merged apron/parking), so the
documented L is modelled inside it, flagged too-big. Sculpt origin =
footprint ring vertex-mean anchor. No arguments; writes candidate.gltf."""
import math, sys
from pathlib import Path

REF = "05000897"; NAME = 'Ketchikan Federal Building'
GERS = "8658e703-6b58-4de4-ba97-8ed414c2a7cd"
ANG = 109; EAVE = 19.0; TOTAL = 19.8
WALL = [0.82, 0.8, 0.74, 1]; ROOF = [0.42, 0.43, 0.44, 1]; ACCENT = [0.15, 0.17, 0.19, 1]; TEXTURE = "stucco"
ANCHOR = (-131.64277828333334, 55.341506591666665)
WKB = "0103000000010000000d000000a3d4b9fd8d7460c0a7d887abb9ab4b40aaaa86b3917460c00e7162fec0ab4b40b25b15f2927460c093d1b7bbbdab4b4020347161937460c02350583dbbab4b404968cbb9947460c0fb52e4b5b7ab4b40ea37b819937460c0626c7c81b4ab4b400529c297937460c05191f936b3ab4b40fda8e1b6917460c0c42a3982afab4b4048c5ff1d917460c0abe23213b1ab4b409b3924b5907460c0110a0044b0ab4b40d5d6e3198f7460c0bb6fc67ab4ab4b404ee72f998f7460c091329875b5ab4b40a3d4b9fd8d7460c0a7d887abb9ab4b40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '8658e703-6b58-4de4-ba97-8ed414c2a7cd', 'version': 2, 'outline': [[-131.6423329, 55.3416037], [-131.6427858, 55.3418272], [-131.6429377, 55.3417277], [-131.6429908, 55.3416516], [-131.643155, 55.3415439], [-131.6429566, 55.3414461], [-131.6430167, 55.3414067], [-131.6427874, 55.3412936], [-131.6427145, 55.3413414], [-131.6426645, 55.3413167], [-131.6424684, 55.3414453], [-131.6425291, 55.3414752], [-131.6423329, 55.3416037]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model, P)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)



install_panelization(Builder, [True, 1.7])  # stage 5: panelized walls

def proud_windows(s, centre=(0, 0)):
    # stage 5: openings as shallow proud boxes offset outward - flat polys
    # were diagonal-clipped by centroid-sorted (painter) renderers
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door", "gothic"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        vert = abs(du) < abs(dv)
        ru, rv = cu - centre[0], cv - centre[1]
        nu, nv = (dv, -du) if (dv * ru - du * rv) > 0 else (-dv, du)
        L = (nu * nu + nv * nv) ** 0.5 or 1; nu, nv = nu / L, nv / L
        def bx(half_w, off, half_d, a, b, m):
            ou, ov = cu + nu * off, cv + nv * off
            if vert: s.box(ou - half_d, ou + half_d, ov - half_w, ov + half_w, a, b, m)
            else: s.box(ou - half_w, ou + half_w, ov - half_d, ov + half_d, a, b, m)
        if kind == "gothic":
            # rectangular tracery frame (trim) + lancet sash + pointed head
            bx(w / 2 + 0.14, 0.08, 0.09, h0 - 0.07, h1 + 0.07, "trim")
            bx(w / 2, 0.20, 0.09, h0, h1 - w * 0.5, mat)
            bx(0.035, 0.30, 0.03, h0, h1 - w * 0.35, "trim")
            tu, tv = -nv, nu  # along-wall unit
            for half, off, hh, m in ((w/2+0.14, 0.24, h1+0.07, "trim"), (w/2, 0.30, h1, mat)):
                a = (cu - tu*half + nu*off, cv - tv*half + nv*off)
                b = (cu + tu*half + nu*off, cv + tv*half + nv*off)
                c = (cu + nu*off, cv + nv*off)
                s.B.g.triangle(m, P(s.T(*a), h1 - w*0.5), P(s.T(*b), h1 - w*0.5), P(s.T(*c), hh))
            return
        bx(w / 2 + 0.09, 0.08, 0.09, h0 - 0.07, h1 + 0.07, "trim")  # surround
        bx(w / 2, 0.20, 0.09, h0, h1, mat)                          # sash/leaf
        bx(0.035, 0.30, 0.03, h0, h1, "trim")                       # mullion/stile
        if kind == "rect":
            bx(w / 2, 0.30, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win




def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(0, -2))
    # === stage 5 judge fix: front reassigned to the NORTH SHORT END ===
    # ANG=109: +u = NNW (north front), +v = WSW (west side), -v = ENE (east).
    # Main 15.2 wide (v) x 35.7 deep (u); 1-story wing on the WEST (+v) side
    # at the NORTH (+u) end, extending west as in Photo p.1 (viewer right).
    s.walls(-18, 17.7, -14, 1.2, 0, EAVE)                             # main block
    s.box(-18.3, 18.0, -14.3, 1.5, EAVE, TOTAL, "roof")               # flat roof/parapet
    s.walls(2.2, 17.7, 1.2, 16.1, 0, 4.2, sides="NEW")                # NW 1-story wing
    s.box(1.9, 18.0, 1.2, 16.4, 4.2, 4.7, "roof")
    # North front (short end, u=17.7): pair/single/single/pair x 6 floors.
    front = ((17.7, -14), (17.7, 1.2))
    for f in range(6):
        h0 = 1.0 + f * 3.1
        for v in (-11.6, -10.3, -7.5, -5.3, -2.5, -1.2):
            if f == 0 and v in (-7.5, -5.3):
                continue  # central entry replaces ground-floor singles
            s.win(front, (v + 14) / 15.2, 1.05, h0, h0 + 1.9)
    # recessed central entry: dark proud leaf in a trim surround, no canopy
    s.box(17.55, 17.85, -7.9, -4.9, 0, 3.7, "trim")
    s.win(front, 0.5, 2.2, 0.15, 3.4, "door")
    s.steps(((17.7, -10), (17.7, -2.8)), 0.5, w=4.0, top=0.4, n=3)
    # Long east side (-v): regular punched bays along the 35.7m depth
    east = ((-18, -14), (17.7, -14))
    for f in range(6):
        h0 = 1.0 + f * 3.1
        for u in (-15, -11, -7, -3, 1, 5, 9, 13):
            s.win(east, (u + 18) / 35.7, 1.4, h0, h0 + 1.9)
    # Long west side (+v): bays south of the wing, wing covers north part
    west = ((17.7, 1.2), (-18, 1.2))
    for f in range(6):
        h0 = 1.0 + f * 3.1
        for u in (-15, -11, -7, -3):
            if f == 0 and u == -3:
                continue
            s.win(west, (17.7 - u) / 35.7, 1.4, h0, h0 + 1.9)
    # South short end: pair/single/single/pair, mirroring the front rhythm
    back = ((-18, 1.2), (-18, -14))
    for f in range(6):
        h0 = 1.0 + f * 3.1
        for v in (-11.6, -10.3, -7.5, -5.3, -2.5, -1.2):
            s.win(back, (1.2 - v) / 15.2, 1.05, h0, h0 + 1.9)
    # Wing: windows on its west and north faces, door on west face
    wing_west = ((17.7, 16.1), (2.2, 16.1))
    for u in (5.5, 9.5, 13.5):
        s.win(wing_west, (17.7 - u) / 15.5, 1.7, 1.0, 3.2)
    s.win(wing_west, (17.7 - 16.2) / 15.5, 1.1, 0.15, 3.0, "door")
    wing_north = ((17.7, 1.2), (17.7, 16.1))
    for v in (5.5, 9.5, 13.5):
        s.win(wing_north, (v - 1.2) / 14.9, 1.7, 1.0, 3.2)
    # === stage 3 materials kept; penthouses + canopy REMOVED (undocumented) ===
    s.band(-18, 17.7, -14, 1.2, 0, 0.9, mat="accent", off=0.07)       # stone base
    s.band(-18, 17.7, -14, 1.2, 18.2, 19.0, mat="trim", off=0.09)     # cornice band
    s.band(2.2, 17.7, 1.2, 16.1, 0, 0.9, mat="accent", off=0.07)
    s.cyl(22.5, -1.0, 0.07, 0, 11.0, mat="trim", seg=6)               # flagpole, N front (photo)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Six stories at ~3.1m floor-to-floor = 19m eave/parapet; 1-story wing 4.2m. No Overture height.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))
