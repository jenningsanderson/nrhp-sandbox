#!/usr/bin/env python3
"""First Lutheran Church, Ketchikan (87000716). Evidence: Section 7 +
Photos p.1 (from west). Two-story wood-frame Gothic church on concrete
foundation: single nave under simple gable roof, east-west transept at north
end under projecting gables, three-story SW tower with spire and cross, tall
lancet windows in groups of two and three, 6-inch siding. Name-matched
footprint (652m2) is the church+parish complex outline, wrong-shape in
detail. Origin = footprint ring vertex-mean anchor."""
import math, sys
from pathlib import Path

REF = "87000716"; NAME = 'First Lutheran Church'
GERS = "f4e41ff9-a4b1-476a-b1d2-b3029c88b9a4"
ANG = 78; EAVE = 7.0; TOTAL = 18.0
WALL = [0.9, 0.89, 0.85, 1]; ROOF = [0.3, 0.3, 0.32, 1]; ACCENT = [0.2, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-131.65719753000002, 55.34528047)
WKB = "0103000000010000000b000000356502d9067560c06adc9bdf30ac4b40a73a89ad057560c0ea74c53137ac4b40dedf4504087560c00097b66e39ac4b40fe5f75e4087560c07af365b334ac4b40ba1dd088087560c0031f285c34ac4b40fe2ec786097560c0470cf1fe2eac4b4011fc146c087560c07d53fdef2dac4b40e11b542c087560c0dc27ec472fac4b40fff27ffd067560c048f883262eac4b4074bc5d8a067560c017821c9430ac4b40356502d9067560c06adc9bdf30ac4b40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'f4e41ff9-a4b1-476a-b1d2-b3029c88b9a4', 'version': 1, 'outline': [[-131.6570859, 55.3452415], [-131.6569431, 55.3454344], [-131.6572286, 55.3455027], [-131.6573355, 55.3453583], [-131.6572918, 55.3453479], [-131.6574129, 55.3451842], [-131.6572781, 55.3451519], [-131.6572477, 55.3451929], [-131.6571033, 55.3451584], [-131.6570484, 55.3452325], [-131.6570859, 55.3452415]]},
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
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.7); proud_windows(s, centre=(2, 0))
    # === stage 5 judge fix: tower mirrored to SW, lancets in 2s and 3s ===
    # ANG=78: +u = NNE (north/transept end), +v = WNW (west), -v = ESE (east).
    # SW corner = -u/+v. Transept narrowed 19m -> 16m toward Photo p.1.
    s.walls(-11, 13, -6, 6, 0, EAVE)                                  # nave, 2 stories
    s.roof_gable(-11, 13, -6, 6, EAVE, 11.5, axis="u", over=0.45)
    s.walls(13, 19.5, -8, 8, 0, EAVE, sides="NES")                    # transept, north end
    s.roof_gable(13, 19.5, -8, 8, EAVE, 11.0, axis="v", over=0.45)
    s.walls(-14.6, -11, 6, 9.6, 0, 12.6)                              # SW tower (mirrored)
    s.pyramid(-12.8, 7.8, 2.1, 2.1, 12.6, 17.2)                       # spire
    # Nave sides: lancets in groups of two and three, ground triple-hung
    # windows in the same grouping (Section 7), rectangular tracery frames
    groups = (-7.6, -6.2, 0.8, 2.2, 3.6, 8.6, 10.0)                   # pair + triple + pair
    for seg in (((-11, -6), (13, -6)), ((13, 6), (-11, 6))):
        for u in groups:
            t = (u + 11) / 24 if seg[0][0] == -11 else (13 - u) / 24
            s.win(seg, t, 1.0, 3.9, 6.8, "gothic")
            s.win(seg, t, 1.0, 0.9, 3.1)
    # Transept ends (east/west gables): triple lancet group + ground pair
    for seg in (((13, -8), (19.5, -8)), ((19.5, 8), (13, 8))):
        for du in (-1.4, 0, 1.4):
            s.win(seg, 0.5 + du / 6.5, 0.95, 3.9, 6.8, "gothic")
        for du in (-0.8, 0.8):
            s.win(seg, 0.5 + du / 6.5, 0.95, 0.9, 3.1)
    s.win(((19.5, 8), (19.5, -8)), 0.5, 2.4, 3.6, 7.4, "gothic")      # north end stained glass
    s.win(((-11, 2), (-11, -6)), 0.5, 2.2, 3.8, 7.4, "gothic")        # south nave end, E of tower
    # Tower: arched entry on west (+v) face, lancets west + south
    s.win(((-11, 9.6), (-14.6, 9.6)), 0.5, 1.6, 0.2, 3.2, "door")
    s.win(((-11, 9.6), (-14.6, 9.6)), 0.5, 0.9, 5.2, 7.6, "gothic")
    s.win(((-11, 9.6), (-14.6, 9.6)), 0.5, 0.9, 9.2, 11.6, "gothic")
    s.win(((-14.6, 9.6), (-14.6, 6)), 0.5, 0.9, 5.2, 7.6, "gothic")
    s.win(((-14.6, 9.6), (-14.6, 6)), 0.5, 0.9, 9.2, 11.6, "gothic")
    # === stage 3 materials/refinement ===
    s.band(-11, 13, -6, 6, 0, 0.8, mat="accent", off=0.07)            # concrete foundation
    s.band(13, 19.5, -8, 8, 0, 0.8, mat="accent", off=0.07)
    s.band(-14.6, -11, 6, 9.6, 12.25, 12.6, mat="trim", off=0.1)      # tower cornice
    s.box(-12.9, -12.7, 7.7, 7.9, 17.2, TOTAL, "trim")                # cross, vertical
    s.box(-13.15, -12.45, 7.73, 7.87, 17.45, 17.62, "trim")           # cross, bar
    s.steps(((-11, 9.6), (-14.6, 9.6)), 0.5, w=2.0, top=0.5, n=3)
    # Tall chimney mass beside the transept gable (Photo p.1, left) -
    # replaces the small token chimney on the transept roof
    s.box(15.4, 16.4, 8.0, 9.0, 0, 12.9, "accent")
    s.box(15.3, 16.5, 7.9, 9.1, 12.75, 12.95, "trim")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Two-story nave eave 7m, ridge 11.5m; SW tower spire to 18m (Photo p.1 proportion). No Overture height.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))
