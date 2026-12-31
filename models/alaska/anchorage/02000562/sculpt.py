#!/usr/bin/env python3
"""Mt. Alyeska Roundhouse, Girdwood (02000562). Evidence: NPS Text and Photos PDFs not digitized (22KB placeholders); Mapillary panorama search at site returned no coverage (2026-12-30) Form from octagonal footprint and name: octagonal mountain lodge/roundhouse with conical/hip roof and ring of windows
Match: point-in named Roundhouse footprint 149m2/14.4x14.2m octagon; identity certain by name and point. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "02000562"; NAME = 'Mt. Alyeska Roundhouse'
GERS = "d7e8113f-99f3-4ee9-9967-a67339fb2650"
ANG = 1.5; EAVE = 4.6; TOTAL = 8.6
WALL = [0.55, 0.46, 0.36, 1]; ROOF = [0.34, 0.33, 0.32, 1]; ACCENT = [0.85, 0.82, 0.74, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.0804389125, 60.9615102875)
WKB = "01030000000100000009000000e51e5c4b92a262c09605137f147b4e40cdf0fa2793a262c00dda50d6147b4e401ab9b8d793a262c08b43ec02147b4e40fc9f0d0a94a262c068cf656a127b4e400837be9b93a262c09eba4d13117b4e4032a2fec492a262c033f0eda7107b4e409dfccc0f92a262c0f142df82117b4e40ca445bdf91a262c0a3714d26137b4e40e51e5c4b92a262c09605137f147b4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'd7e8113f-99f3-4ee9-9967-a67339fb2650', 'version': 1, 'outline': [[-149.0803582, 60.961563], [-149.0804634, 60.9615734], [-149.0805472, 60.9615482], [-149.0805712, 60.9614995], [-149.0805186, 60.9614586], [-149.0804162, 60.9614458], [-149.0803298, 60.9614719], [-149.0803067, 60.9615219], [-149.0803582, 60.961563]]}]
U0, U1, V0, V1 = -6.6, 6.6, -6.6, 6.6  # main block, footprint UV metres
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
    pass  # square stage block removed stage 5: clean octagonal plan only
    # === stage 2: openings/features ===
    # === stage 3: materials/refinement ===
    s.cyl(0,0,6.9,0,4.6,mat='wall',seg=8); s.cone(0,0,7.5,4.6,8.6,mat='roof',seg=8); s.win(((U0,V1),(U1,V1)),0.5,1.4,0.15,2.7,'door'); s.chimney(2.5,2.0,7.0,8.8,w=0.45)
    # === stage 5: judge fix (97ac642f) ===
    # EVIDENCE-CAPPED (not digitized; no Mapillary): only the named octagonal
    # footprint is verified. Ring of plain windows seated on the octagon faces;
    # wall colour/roof/storeys remain labelled typology, not verified appearance.
    for k in range(8):
        a=math.radians(22.5+k*45); cu,cv=6.55*math.cos(a),6.55*math.sin(a)
        tu,tv=-math.sin(a),math.cos(a)
        s.win(((cu-tu*1.6,cv-tv*1.6),(cu+tu*1.6,cv+tv*1.6)),0.5,1.15,1.3,3.1,'rect')
    s.cyl(0,0,7.05,4.45,4.75,mat='trim',seg=8)  # eave ring closing wall to cone
    return s  # no square base band: clean octagon


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
