#!/usr/bin/env python3
"""The Star, 5 Creek St, Ketchikan (93000336). Evidence: Section 7 +
Photos p.1 (creek view). Large two-story shiplap building 62x30 ft on pilings
over Ketchikan Creek: original 21x30 ft gabled block, two-story flat-roofed
south addition (1910-13), hipped roof added late 1920s, umbrage porch under
addition second floor. Nearest footprint is the merged Creek St boardwalk
block (1,609m2), so the documented building is modelled at the NRHP-point end
of it, flagged too-big. Origin = footprint ring vertex-mean anchor."""
import math, sys
from pathlib import Path

REF = "93000336"; NAME = 'The Star'
GERS = "bcc92b9f-41bc-41e2-aa6e-3ebc93dd0ab8"
ANG = 152; EAVE = 6.2; TOTAL = 9.4
WALL = [0.72, 0.66, 0.58, 1]; ROOF = [0.34, 0.3, 0.27, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-131.64118485454546, 55.34272755454546)
WKB = "0103000000010000000c0000007801405f847460c049da8d3ee6ab4b4079454b79887460c0879455c7e0ab4b4044abeeec867460c04314ddc4daab4b4027f49fda857460c066bcadf4daab4b4033fe7dc6857460c0b5a7e49cd8ab4b4027e03202857460c0a5a487a1d5ab4b40114eb0a4817460c0fc67171ddaab4b40fb13a639837460c01697f441e0ab4b4049cb924a827460c004f8b880e1ab4b406121ce1e837460c0859c52b9e4ab4b40a5bf97c2837460c05c0938dfe3ab4b407801405f847460c049da8d3ee6ab4b40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'bcc92b9f-41bc-41e2-aa6e-3ebc93dd0ab8', 'version': 1, 'outline': [[-131.6411587, 55.342964], [-131.6416594, 55.3427972], [-131.6414704, 55.3426138], [-131.6413396, 55.3426195], [-131.64133, 55.342548], [-131.6412364, 55.342457], [-131.6408256, 55.3425938], [-131.6410187, 55.3427813], [-131.6409047, 55.3428193], [-131.6410059, 55.3429176], [-131.641084, 55.3428916], [-131.6411587, 55.342964]]},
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(-15, -4.5))
    # === stage 5 judge fix: recessed WEST umbrage porch, per-elevation sash ===
    # ANG=152: -u = NW (original/north end), +u = SE (addition/south end),
    # +v = SSW (west long elevation), -v = NNE (east long elevation).
    # Upper story full 18.9x9.1m; addition GROUND floor set back 2.6m from
    # the west face, second floor over it = recessed umbrage porch (Sec.7).
    s.walls(-24.5, -18.1, -9.0, 0.1, 0.8, EAVE)                       # original block
    s.walls(-18.1, -5.6, -9.0, -2.5, 0.8, 3.5, sides="NES")           # addition ground, set back
    s.walls(-18.1, -5.6, -9.0, 0.1, 3.5, EAVE, sides="NES")           # addition second floor over porch
    s.box(-18.1, -5.6, -2.5, 0.1, 3.3, 3.5, "wall")                   # porch ceiling/upper floor edge
    s.roof_hip(-24.5, -5.6, -9.0, 0.1, EAVE, TOTAL, inset=3.6, over=0.5)  # steeper hip (1992 photo)
    # West elevation (+v): original pair over pair; porch columns + recessed door
    west_orig = ((-24.5, 0.1), (-18.1, 0.1))
    for t in (0.32, 0.68):
        s.win(west_orig, t, 1.0, 4.3, 6.0)
        s.win(west_orig, t, 1.0, 1.6, 3.4)
    west_up = ((-18.1, 0.1), (-5.6, 0.1))
    for t in (0.30, 0.72):
        s.win(west_up, t, 1.0, 4.3, 6.0)
    recessed = ((-18.1, -2.5), (-5.6, -2.5))                          # porch back wall
    s.win(recessed, 0.35, 1.05, 0.9, 3.2, "door")                     # door under second floor
    s.win(recessed, 0.68, 1.0, 1.6, 3.3)
    for u in (-17.6, -14.5, -11.4, -8.3, -6.0):                       # porch columns at west edge
        s.column(u, -0.15, 0.8, 3.35, r=0.09)
    s.box(-18.1, -5.6, -2.5, 0.1, 0.65, 0.85, "trim")                 # porch deck
    # Gable return on west elevation at the original block (Section 7)
    s.box(-24.6, -18.0, 0.1, 0.55, 5.9, 6.15, "trim")
    # South elevation (+u end): pair left (+v) + single right, both floors
    south = ((-5.6, 0.1), (-5.6, -9.0))
    for t in (0.20, 0.36, 0.78):
        s.win(south, t, 1.0, 4.3, 6.0)
        s.win(south, t, 1.0, 1.6, 3.4)
    # North elevation (-u end): small single, pair, two singles (Sec.7 cont.)
    north = ((-24.5, -9.0), (-24.5, 0.1))
    for t, w in ((0.12, 0.7), (0.34, 0.9), (0.47, 0.9), (0.68, 0.9), (0.88, 0.9)):
        s.win(north, t, w, 4.3, 5.9)
    for t in (0.35, 0.7):
        s.win(north, t, 1.0, 1.6, 3.4)
    # East elevation (-v): original pair over door/window + bathroom ext.,
    # addition second-floor pair at thirds, ground pair+single+doors
    east = ((-5.6, -9.0), (-24.5, -9.0))
    def eu(u): return (-5.6 - u) / 18.9
    for u in (-22.4, -20.2):                                          # original gable pair
        s.win(east, eu(u), 0.95, 4.3, 6.0)
    for u in (-14.0, -9.8):                                           # addition upper, thirds
        s.win(east, eu(u), 1.0, 4.3, 6.0)
    s.win(east, eu(-12.6), 1.0, 3.6, 5.9, "door")                     # upper boardwalk door
    s.box(-13.4, -11.8, -10.0, -9.0, 6.0, 6.15, "roof")               # bracket shed porch over it
    s.win(east, eu(-17.2), 1.05, 0.9, 3.2, "door")                    # ground door by original
    for u in (-15.4, -14.1, -10.8):                                   # pair + single left of door
        s.win(east, eu(u), 1.0, 1.6, 3.4)
    s.win(east, eu(-19.6), 1.0, 1.6, 3.4)                             # original window
    s.win(east, eu(-21.3), 1.05, 0.9, 3.2, "door")                    # original door
    s.box(-22.1, -20.5, -10.0, -9.0, 3.3, 3.45, "roof")               # shed porch over original door
    # Bathroom extension, east, right-hand (north) half of original block
    s.walls(-24.3, -22.6, -9.9, -9.0, 0.8, 3.1, sides="ESW")
    s.roof_gable(-24.3, -22.6, -9.9, -9.0, 3.1, 3.9, axis="v", over=0.15)
    s.win(((-22.6, -9.9), (-24.3, -9.9)), 0.5, 0.7, 1.7, 2.7)
    # === stage 3: pilings, skirt; chimneys on ridge (creek photo shows two) ===
    for u in (-24.0, -20.5, -17.0, -13.5, -10.0, -6.2):
        for v in (-8.6, -4.5, -0.3):
            s.box(u - 0.16, u + 0.16, v - 0.16, v + 0.16, 0, 0.9, "accent")
    s.band(-24.5, -5.6, -9.0, 0.1, 0.8, 1.15, mat="trim", off=0.05)
    s.chimney(-20.0, -4.45, 8.6, 10.1, 0.6, mat="accent")
    s.chimney(-10.0, -4.45, 8.6, 10.1, 0.6, mat="accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Two stories on pilings: eave 6.2m, hipped ridge 9.4m (stage-5 steepened; ridge chimneys to 10.1m in creek photo) (Section 7 form + Photo p.1). No Overture height.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))
