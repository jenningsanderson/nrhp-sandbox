#!/usr/bin/env python3
"""Alaskan Hotel, Juneau (78000526). Evidence: Section 7 + Photos p.1.
Free-standing frame three-story hotel (1912), stucco front, wood/sheet-metal
sides, 48x90 ft upper floors, two massive bay windows from roof eaves to the
entrance overhang grouping 16 front windows on floors 2-3, flat tar roof,
wooden awning, enclosed entry airlock. NRHP point is ~6.5km off so the matcher
found no candidates; footprint recovered by exact name from the same Overture
release pool. Origin = footprint anchor.Stage 5 fix: genuinely projecting trapezoidal bay windows (documented 16), stucco front vs wood/sheet-metal sides, annex subordinated; proud openings, wall baseColorFactor. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "78000526"; NAME = 'Alaskan Hotel'
GERS = "e8fbc61e-ff5e-409b-83c4-e1e482f262d5"
ANG = 28; EAVE = 10.2; TOTAL = 11.0
WALL = [0.78, 0.72, 0.64, 1]; ROOF = [0.34, 0.33, 0.32, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "stucco"
ANCHOR = (-134.40471997272726, 58.30038431818182)
WKB = "0103000000010000000c0000001ba6118ef4cc60c0d0d1aa9674264d4046cec29ef6cc60c013cda89e71264d40f73fc05af5cc60c0e6400fb56d264d4051a80249f3cc60c0a34511ad70264d40d7f6764bf2cc60c0f50f221972264d409002fa33f2cc60c0f5b3fdd071264d40e490c316f1cc60c0ade75a6a73264d402bdec83cf2cc60c0942353f476264d40bfdf1e3af3cc60c0d618198975264d4087037c12f3cc60c0f4d59f0e75264d40fdd41d30f4cc60c03ca2427573264d401ba6118ef4cc60c0d0d1aa9674264d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'e8fbc61e-ff5e-409b-83c4-e1e482f262d5', 'version': 1, 'outline': [[-134.4048529, 58.300433], [-134.405105, 58.3003424], [-134.4049505, 58.300223], [-134.4046979, 58.3003136], [-134.404577, 58.300357], [-134.4045658, 58.3003484], [-134.4044298, 58.3003972], [-134.40457, 58.3005052], [-134.4046908, 58.3004619], [-134.4046719, 58.3004473], [-134.4048081, 58.3003985], [-134.4048529, 58.300433]]},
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(-8, -1))
    # Documented main block 48x90 ft (14.6x27.4 m) inside footprint
    # u[-22.1,15.7] v[-9.4,8.4]; east annex (undocumented, in footprint)
    # kept subordinate and materially distinct.
    seg_walls(s, -21.5, 5.8, -8.6, 6.0, 0, EAVE, sides="N", mat="wall")   # stucco front
    seg_walls(s, -21.5, 5.8, -8.6, 6.0, 0, EAVE, sides="ESW", mat="trim")  # wood/sheet-metal sides+back
    s.box(-21.8, 6.1, -8.9, 6.3, EAVE, TOTAL, "roof")            # flat tar roof/parapet
    seg_walls(s, 5.8, 15.2, -6.6, 7.4, 0, 6.8, sides="NES", mat="trim")  # annex, lowered
    s.box(5.8, 15.5, -6.9, 7.7, 6.8, 7.4, "roof")
    front = ((-21.5, 6.0), (5.8, 6.0))                            # S. Franklin front
    # Stage 5: two MASSIVE PROJECTING bay windows, eaves to entrance
    # overhang - trapezoidal bays jutting 1.7 m, angled side lights.
    # 4 windows per bay per floor x 2 bays x 2 floors = documented 16.
    for c in (-15.5, -2.5):
        bay = [(c - 3.4, 6.0), (c - 2.3, 7.7), (c + 2.3, 7.7), (c + 3.4, 6.0)]
        s.prism(bay, 3.6, EAVE, mat="wall")
        s.prism([(c - 3.7, 5.9), (c - 2.55, 8.0), (c + 2.55, 8.0), (c + 3.7, 5.9)],
                EAVE, EAVE + 0.45, mat="roof", cap="roof")       # bay cap at eaves
        s.prism([(c - 3.55, 5.95), (c - 2.42, 7.85), (c + 2.42, 7.85), (c + 3.55, 5.95)],
                3.35, 3.65, mat="trim", cap="trim")               # bay sill / overhang
        for f in (4.3, 7.6):
            for tt in (0.28, 0.72):                               # bay front pair
                s.win(((c - 2.3, 7.7), (c + 2.3, 7.7)), tt, 1.15, f, f + 2.0)
            s.win(((c - 3.4, 6.0), (c - 2.3, 7.7)), 0.5, 0.95, f, f + 2.0)  # angled light
            s.win(((c + 2.3, 7.7), (c + 3.4, 6.0)), 0.5, 0.95, f, f + 2.0)
        s.brackets(((c - 3.2, 7.0), (c + 3.2, 7.0)), 3.35, n=5)  # bay brackets
    for f in (4.3, 7.6):
        for tt in (0.06, 0.50, 0.94):
            s.win(front, tt, 1.05, f, f + 2.0)
    for tt in (0.14, 0.86):
        s.win(front, tt, 3.6, 0.5, 3.3)                           # plate glass
    s.win(front, 0.5, 2.2, 0.2, 3.4, "door")                      # enclosed entry
    s.win(front, 0.30, 1.4, 0.2, 3.2, "door")                     # second main entrance
    back = ((5.8, -8.6), (-21.5, -8.6))
    for f in (1.4, 4.6, 7.8):
        for tt in (0.10, 0.27, 0.44, 0.61, 0.78, 0.92):
            s.win(back, tt, 1.05, f, f + 1.9)
    for f in (1.4, 4.6, 7.8):
        for tt in (0.22, 0.5, 0.78):
            s.win(((-21.5, -8.6), (-21.5, 6.0)), tt, 1.05, f, f + 1.9)
    for f in (1.4, 4.4):
        for tt in (0.2, 0.45, 0.7, 0.9):
            s.win(((5.8, 7.4), (15.2, 7.4)), tt, 1.05, f, f + 1.9)
        for tt in (0.3, 0.7):
            s.win(((15.2, 7.4), (15.2, -6.6)), tt, 1.05, f, f + 1.9)
    s.box(-21.5, 5.8, 6.0, 7.6, 3.35, 3.6, "accent")              # wooden awning
    s.box(-11.5, -6.5, 6.05, 6.35, 3.75, 4.85, "accent")          # ALASKAN sign band
    s.band(-21.5, 5.8, -8.6, 6.0, 0, 0.8, mat="accent", off=0.07)  # cement foundation
    s.box(-12, -7, -4, 0, TOTAL, TOTAL + 1.0, "wall")             # roof vent housing
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Three stories + attic: eave 10.2m, parapet 11.0m. No Overture height.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint wrong-shape"}))
