#!/usr/bin/env python3
"""Valentine Building, Juneau (85001275). Evidence: Section 7 + Photos
p.1. Ornate irregular two-story wood-frame commercial building (1904, enlarged
1912), five bays/100 ft on Seward St facade, four bays/51.5 ft on Front St,
vertical shiplap with applied wooden ornament, fluted pilasters, corbels,
dentils, pronounced cornice, flat roof, wooden awnings. Point-in footprint is
a 48m2 fragment; chosen 423m2 footprint matches documented area. Origin =
footprint anchor.Stage 5 fix: legible applied ornament - two dentil runs, fluted pilasters with capitals, swag garlands both facades; proud openings, wall baseColorFactor. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "85001275"; NAME = 'Valentine Building'
GERS = "e899a2c7-341f-4ed0-8973-8aa2b14fdf2b"
ANG = 134; EAVE = 8.2; TOTAL = 9.0
WALL = [0.8, 0.75, 0.66, 1]; ROOF = [0.36, 0.34, 0.33, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-134.406007925, 58.3006666)
WKB = "01030000000100000005000000b52ca924fccc60c04aad9c627a264d40d63b37c8ffcc60c06aef9de282264d404ba654d3ffcc60c02ddca8047a264d4085d61e51fccc60c0e08618af79264d40b52ca924fccc60c04aad9c627a264d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'e899a2c7-341f-4ed0-8973-8aa2b14fdf2b', 'version': 1, 'outline': [[-134.4057792, 58.3006099], [-134.4062234, 58.3008693], [-134.4062287, 58.3005987], [-134.4058004, 58.3005885], [-134.4057792, 58.3006099]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model, P)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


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


install_panelization(Builder, [True, 1.7])  # stage 5: panelized walls (painter-sort)

def proud_windows(s, centre=(0, 0)):
    """Stage 5: openings as shallow proud boxes offset outward; flat polys
    were diagonal-clipped by centroid-sorted (painter) renderers."""
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door", "gothic"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        L = math.hypot(du, dv) or 1; tu, tv = du / L, dv / L
        nu, nv = tv, -tu
        if (cu - centre[0]) * nu + (cv - centre[1]) * nv < 0: nu, nv = -nu, -nv
        def bx(half_w, off, half_d, a, b, m):
            pts = [(cu + nu * (off + sn * half_d) + tu * st * half_w,
                    cv + nv * (off + sn * half_d) + tv * st * half_w)
                   for sn in (-1, 1) for st in (-1, 1)]
            c = [(pts[0], a), (pts[1], a), (pts[3], a), (pts[2], a),
                 (pts[0], b), (pts[1], b), (pts[3], b), (pts[2], b)]
            for f in ((3, 2, 6, 7), (1, 0, 4, 5), (2, 0, 4, 6), (1, 3, 7, 5), (7, 6, 5, 4)):
                s.B.g.quad(m, *[P(s.T(*c[i][0]), c[i][1]) for i in f])
        if kind == "gothic":
            bx(w / 2 + 0.14, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
            bx(w / 2, 0.09, 0.09, h0, h1 - w * 0.5, mat)
            bx(0.035, 0.17, 0.03, h0, h1 - w * 0.35, "trim")
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
            for half, off, hh, m in ((w/2+0.14, 0.12, h1+0.07, "trim"), (w/2, 0.18, h1, mat)):
                a = (cu - tu*half + nu*off, cv - tv*half + nv*off)
                b = (cu + tu*half + nu*off, cv + tv*half + nv*off)
                cc = (cu + nu*off, cv + nv*off)
                s.B.g.triangle(m, P(s.T(*a), h1 - w*0.5), P(s.T(*b), h1 - w*0.5), P(s.T(*cc), hh))
            return
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")  # surround
        bx(w / 2, 0.09, 0.09, h0, h1, mat)                          # sash/leaf
        bx(0.035, 0.17, 0.03, h0, h1, "trim")                       # mullion/stile
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win


def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(0, 2))
    # === stage 1: footprint lock + massing ===
    # Block inside footprint u[-14.6,24.9] v[-6.5,14.5] (ang134 frame).
    seg_walls(s, -13.5, 13.5, -5.5, 9.5, 0, EAVE)
    s.box(-13.8, 13.8, -5.8, 9.8, EAVE, TOTAL, "roof")            # flat roof/parapet
    # === stage 2: openings/features ===
    seward = ((-13.5, 9.5), (13.5, 9.5))                          # five retail bays
    for t in (0.12, 0.31, 0.50, 0.69, 0.88):
        s.win(seward, t, 3.4, 0.4, 3.5)                           # storefront plate glass
        s.win(seward, t, 3.4, 3.7, 4.4)                           # transom
        s.win(seward, t, 1.15, 5.4, 7.6)                          # second-floor sash
        s.win(seward, t - 0.045, 1.0, 5.4, 7.6)
        s.win(seward, t + 0.045, 1.0, 5.4, 7.6)
    s.win(seward, 0.405, 1.4, 0.2, 3.5, "door")                   # enclosed stair entry
    front = ((13.5, 9.5), (13.5, -5.5))                           # Front St, four bays
    for t in (0.16, 0.40, 0.64, 0.88):
        s.win(front, t, 2.2, 0.4, 3.5)
        s.win(front, t, 1.15, 5.4, 7.6)
    back = ((13.5, -5.5), (-13.5, -5.5))
    for t in (0.18, 0.42, 0.66, 0.88):
        s.win(back, t, 1.1, 1.4, 3.4)
        s.win(back, t, 1.1, 5.4, 7.6)
    for t in (0.3, 0.55, 0.8):
        s.win(((-13.5, -5.5), (-13.5, 9.5)), t, 1.1, 1.4, 3.4)
        s.win(((-13.5, -5.5), (-13.5, 9.5)), t, 1.1, 5.4, 7.6)
    # === stage 3: materials/refinement ===
    # Stage 5: applied ornament at legible scale - pronounced cornice,
    # TWO dentil runs at different scales, corbels, fluted pilasters with
    # capitals, swag garlands between pilasters (Section 7 identity).
    s.band(-13.5, 13.5, -5.5, 9.5, 7.7, 8.2, mat="trim", off=0.2)   # pronounced cornice
    s.band(-13.5, 13.5, -5.5, 9.5, 7.45, 7.7, mat="trim", off=0.12)
    s.brackets(seward, 7.45, n=44)                                # fine dentil run
    s.brackets(front, 7.45, n=24)
    s.brackets(((-13.5, 9.85), (13.5, 9.85)), 7.05, n=22)         # coarse dentil run
    s.brackets(((13.85, 9.5), (13.85, -5.5)), 7.05, n=12)
    for u in (-13.5, -8.1, -2.7, 2.7, 8.1, 13.5):                 # fluted pilasters, Seward
        s.box(u - 0.24, u + 0.24, 9.5, 9.8, 0, 7.45, "trim")
        for k in (-0.12, 0.0, 0.12):                              # fluting grooves
            s.box(u + k - 0.025, u + k + 0.025, 9.8, 9.84, 0.4, 7.0, "accent")
        s.box(u - 0.36, u + 0.36, 9.5, 9.92, 7.0, 7.45, "trim")  # capital
        s.box(u - 0.34, u + 0.34, 9.5, 9.9, 0, 0.45, "trim")     # base
    for v in (-5.5, -1.75, 2.0, 5.75, 9.5):                       # pilasters, Front St
        s.box(13.5, 13.8, v - 0.24, v + 0.24, 0, 7.45, "trim")
        s.box(13.5, 13.92, v - 0.36, v + 0.36, 7.0, 7.45, "trim")
    for c in (-10.8, -5.4, 0.0, 5.4, 10.8):                       # swag garlands, Seward
        for i in range(9):
            tt = i / 8; uu = c - 1.9 + tt * 3.8
            hh = 6.95 - 0.55 * (1 - (2 * tt - 1) ** 2)            # catenary sag
            s.box(uu - 0.16, uu + 0.16, 9.62, 9.82, hh - 0.13, hh + 0.13, "trim")
    for c in (-3.6, 0.1, 3.9):                                    # swags, Front St
        for i in range(7):
            tt = i / 6; vv = c - 1.3 + tt * 2.6
            hh = 6.95 - 0.45 * (1 - (2 * tt - 1) ** 2)
            s.box(13.62, 13.82, vv - 0.16, vv + 0.16, hh - 0.13, hh + 0.13, "trim")
    s.box(-13.5, 13.5, 9.5, 11.0, 4.5, 4.75, "accent")            # wooden awning
    s.box(13.5, 15.0, -5.5, 9.5, 4.5, 4.75, "accent")
    s.band(-13.5, 13.5, -5.5, 9.5, 0, 0.65, mat="accent", off=0.06)
    s.chimney(-8.0, 0.0, TOTAL, 10.6, 0.85, mat="accent")         # flat-roof chimney stack
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Two stories + mezzanine: eave 8.2m, parapet 9.0m (Photo p.1). No Overture height.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint wrong-shape"}))
