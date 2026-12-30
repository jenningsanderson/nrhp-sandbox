#!/usr/bin/env python3
"""Gilmore Building, Ketchikan (89001415). Evidence: Section 7 + Photos
p.1 (Front St facade). Three-story reinforced-concrete hotel (1926-27) on a
reversed-L plan, 71 ft wide x 91'-4" deep, three storefronts under an
overhanging canopy with transoms, three sets of four double-hung windows on
floors 2-3, bracketed metal cornice with Spanish tile rows, stepped central
parapet reading GILMORE BUILDING. Point-in-footprint match. Origin =
footprint ring vertex-mean anchor."""
import math, sys
from pathlib import Path

REF = "89001415"; NAME = 'Gilmore Building'
GERS = "f2977f47-e9cf-48d4-9678-6f7d2c47a24c"
ANG = 32; EAVE = 11.0; TOTAL = 12.4
WALL = [0.78, 0.74, 0.68, 1]; ROOF = [0.45, 0.32, 0.26, 1]; ACCENT = [0.18, 0.2, 0.22, 1]; TEXTURE = "stucco"
ANCHOR = (-131.64770636666665, 55.342383649999995)
WKB = "010300000001000000070000007e175badb87460c0dae55b1fd6ab4b4003d3c496b97460c0b19af8b4d4ab4b406ecb3626ba7460c0806c4892d6ab4b40b10408d5bc7460c0fa804067d2ab4b4088748934bb7460c0f0749dfcccab4b40c07f4e9cb77460c0356bdf92d2ab4b407e175badb87460c0dae55b1fd6ab4b40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'f2977f47-e9cf-48d4-9678-6f7d2c47a24c', 'version': 2, 'outline': [[-131.6475436, 55.342472], [-131.6476549, 55.3424288], [-131.6477233, 55.3424857], [-131.6480508, 55.3423585], [-131.6478522, 55.3421932], [-131.6474134, 55.3423637], [-131.6475436, 55.342472]]},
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(-5, -2))
    # === stage 5 judge fix: rescaled 71ft x 91'-4" reversed L, front SW ===
    # ANG=32: -u = SW (Front Street facade), +u = NE (depth), +v = NW (left
    # when facing the facade), -v = SE (right). Documented plan: shallow
    # tailor+lobby leg NW (7.3m wide x 9.7m deep), deep store+restaurant
    # leg SE (14.3m wide x 27.2m deep); total facade 21.6m at u=-19.
    s.walls(-19, 8.2, -12.8, 1.5, 0, EAVE)                            # deep leg
    s.box(-19.3, 8.5, -13.1, 1.8, EAVE, 11.5, "wall")                 # parapet roof (asphalt tone via wall)
    s.walls(-19, -9.3, 1.5, 8.8, 0, EAVE, sides="NEW")                # shallow leg
    s.box(-19.3, -9.0, 1.5, 9.1, EAVE, 11.5, "wall")
    # Front Street facade (u=-19), left(+v) to right(-v): tailor storefront,
    # lobby entry, store, restaurant (Section 7 widths)
    front = ((-19, 8.8), (-19, -12.8))
    def fv(v): return (8.8 - v) / 21.6
    s.win(front, fv(6.9), 3.2, 0.4, 3.6)                              # tailor shop
    s.win(front, fv(6.9), 3.2, 3.8, 4.5)                              # transom
    s.win(front, fv(3.4), 1.8, 0.2, 3.6, "door")                      # hotel lobby entry
    s.win(front, fv(-2.1), 6.4, 0.4, 3.6)                             # store
    s.win(front, fv(-2.1), 6.4, 3.8, 4.5)
    s.win(front, fv(-9.2), 6.0, 0.4, 3.6)                             # restaurant
    s.win(front, fv(-9.2), 6.0, 3.8, 4.5)
    for f in (5.6, 8.9):                                              # floors 2 and 3
        for c in (5.2, -2.0, -9.2):                                   # three sets of four
            for k in (-2.0, -0.67, 0.67, 2.0):
                s.win(front, fv(c + k), 1.0, f, f + 1.9)
    # Deep-leg SE side + rear, shallow-leg NW side: regular sash rhythm
    side = ((-19, -12.8), (8.2, -12.8))
    for f in (2.2, 5.6, 8.9):
        for u in (-15, -10, -5, 0, 5):
            s.win(side, (u + 19) / 27.2, 1.1, f, f + 1.8)
    rear = ((8.2, -12.8), (8.2, 1.5))
    for f in (2.2, 5.6, 8.9):
        for v in (-9, -5, -1):
            s.win(rear, (v + 12.8) / 14.3, 1.1, f, f + 1.8)
    nw = ((-9.3, 8.8), (-19, 8.8))
    for f in (5.6, 8.9):
        for u in (-16, -12):
            s.win(nw, (-9.3 - u) / 9.7, 1.1, f, f + 1.8)
    # === stage 3: canopy/cornice/parapet; tile confined to cornice+caps,
    # undocumented chimney removed, sign flush on the stepped parapet ===
    s.box(-20.6, -19.0, -12.8, 8.8, 4.55, 4.85, "accent")             # storefront canopy
    for v in range(-12, 9, 2):
        s.box(-19.35, -19.05, v - 0.09, v + 0.09, 4.13, 4.55, "trim")  # canopy brackets
    s.box(-19.45, -18.85, -13.0, 9.0, 10.35, 11.0, "roof")            # tile cornice band (front)
    for v in range(-12, 9, 2):
        s.box(-19.4, -19.1, v - 0.09, v + 0.09, 9.93, 10.35, "trim")   # cornice brackets
    s.box(-19.35, -18.7, -5.6, 1.6, 11.5, TOTAL, "wall")              # stepped central parapet
    s.box(-19.5, -19.35, -5.2, 1.2, 11.75, 12.2, "accent")            # GILMORE BUILDING sign, flush
    s.box(-19.45, -18.65, -5.7, 1.7, TOTAL - 0.12, TOTAL, "roof")     # terra-cotta parapet cap
    s.band(-19, 8.2, -12.8, 1.5, 0, 0.7, mat="accent", off=0.06)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Three stories: eave 11m, parapet/stepped center to 12.4m (Photo p.1). No Overture height.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))
