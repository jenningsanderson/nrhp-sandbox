#!/usr/bin/env python3
"""Anchorage Hotel Annex, Anchorage (99000443). Evidence: 50x130ft 3-story slot building, retail ground floor, hotel rooms above, corner of 4th Ave and E St Photos: Art Deco/Moderne facade with vertical piers/fins, regular upper windows, storefronts with awnings, corner tower element
Match: candidate 1 (563m2/38.8x15.3m) at 11.8m chosen over 2783m2 merged candidate 0; documented 50x130ft slot building dimensions converge. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "99000443"; NAME = 'Anchorage Hotel Annex'
GERS = "a14c79b4-2777-424c-913a-a36ae4de1232"
ANG = 89.6; EAVE = 11.0; TOTAL = 12.8
WALL = [0.78, 0.72, 0.64, 1]; ROOF = [0.46, 0.44, 0.42, 1]; ACCENT = [0.24, 0.26, 0.28, 1]; TEXTURE = "stucco"
ANCHOR = (-149.89181939411765, 61.21885143529412)
WKB = "01030000000100000012000000aae8b4138abc62c014f6a397079c4e403079a8128abc62c00335c698059c4e40073f16478abc62c06e75ef97059c4e40218fe0468abc62c0fe91335e049c4e40630b410e8abc62c0fe91335e049c4e407e5b0b0e8abc62c05853fe5a039c4e40d19e81478abc62c05853fe5a039c4e40ecee4b478abc62c05973db19019c4e403fa88b148abc62c05973db19019c4e40754820148abc62c0780888eefe9b4e401e81e4428abc62c0780888eefe9b4e4039d1ae428abc62c0916a33a9fc9b4e40a015bdf887bc62c0252a0aaafc9b4e40ba6587f887bc62c069b8b711059c4e405e5441fb87bc62c04332891f089c4e407b7b212e8abc62c0c6b4801a089c4e40b01bb62d8abc62c07f36cd96079c4e40aae8b4138abc62c014f6a397079c4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'a14c79b4-2777-424c-913a-a36ae4de1232', 'version': 1, 'outline': [[-149.8918551, 61.2189817], [-149.8918546, 61.2189208], [-149.8918796, 61.2189207], [-149.8918795, 61.2188833], [-149.8918525, 61.2188833], [-149.8918524, 61.2188524], [-149.8918798, 61.2188524], [-149.8918797, 61.2187836], [-149.8918555, 61.2187836], [-149.8918553, 61.2187174], [-149.8918776, 61.2187174], [-149.8918775, 61.2186481], [-149.8915981, 61.2186482], [-149.891598, 61.2189047], [-149.8915993, 61.2189979], [-149.8918677, 61.2189973], [-149.8918675, 61.2189816], [-149.8918551, 61.2189817]]}]
U0, U1, V0, V1 = -19.5, 15.5, -11.0, 3.0  # main block, footprint UV metres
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

def proud_windows(s, centre=(0, 0)):
    """Stage-5 lesson: openings as shallow proud boxes offset outward;
    flat polys were diagonal-clipped by centroid-sorted renderers."""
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
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w / 2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win


install_panelization(Builder, [True, 1.7])  # panelized walls (painter-sort)


def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s)
    # === stage 1: footprint lock + massing ===
    seg_walls(s, -19.5, 15.5, -11.0, 3.0, 0, 11.0)
    s.box(-19.75,15.75,-11.25,3.25,11.0,11.9,'roof')
    # === stage 2: openings/features ===
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(((U0,V1),(U1,V1)),t,1.0,4.6,6.3,'rect')
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(((U1,V0),(U0,V0)),t,1.0,4.6,6.3,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,4.6,6.3,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,4.6,6.3,'rect')
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(((U0,V1),(U1,V1)),t,1.0,8.0,9.7,'rect')
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(((U1,V0),(U0,V0)),t,1.0,8.0,9.7,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,8.0,9.7,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,8.0,9.7,'rect')
    # === stage 3: materials/refinement ===
    [s.box(u-0.42,u+0.42,V1-0.05,V1+0.34,0,11.0,'wall') for u in (-17,-12.5,-8,-3.5,1,5.5,10,14.5)]  # fins end at parapet; [s.win(((U0,V1),(U1,V1)),t,2.1,0.85,3.4) for t in (0.14,0.3,0.5,0.7,0.86)]; s.win(((U0,V1),(U1,V1)),0.5,1.6,0.1,3.4,'door'); s.box(13.8,16.2,V1-3.4,V1+0.4,0,12.8,'wall'); s.band(U0,U1,V0,V1,3.65,3.95,mat='accent',off=0.10)
    # === stage 5: judge fix (97ac642f) ===
    # stepped Deco fin tops terminating IN the parapet (no stubs above roof)
    for u in (-17,-12.5,-8,-3.5,1,5.5,10,14.5):
        s.box(u-0.34,u+0.34,V1-0.05,V1+0.3,11.0,11.45,'wall')
        s.box(u-0.22,u+0.22,V1-0.05,V1+0.26,11.45,11.85,'accent')
    s.band(U0,U1,V0,V1,10.85,11.15,mat='accent',off=0.1)  # parapet cap band
    # storefront awnings, stepped slope over each retail bay
    for u in (-14.6,-9.0,5.0,10.6):
        for k in range(3):
            s.box(u-1.35,u+1.35,V1+0.12+k*0.4,V1+0.52+k*0.4,3.68-k*0.22,3.84-k*0.22,'accent')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
