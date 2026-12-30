#!/usr/bin/env python3
"""Rose Building, Fairbanks (92000444). Evidence: Three-story log 50ft long (E/W) x 36ft wide, steep gable third story under roof, exposed rafters, shiplap gable ends; 12x36ft two-story flat-roof east addition, lean-to corrugated roof; lot 75x50ft
Match: nearest footprint 1034.2m2/45.7x32.6m h~19.2 at 5.2m merged with adjacent high-rise; documented three-story log building 50x36ft + 12x36ft addition modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "92000444"; NAME = 'Rose Building'
GERS = "411054d9-95fe-44fe-ae47-51b404879e46"
ANG = 108.8; EAVE = 7.2; TOTAL = 11.4
WALL = [0.45, 0.36, 0.26, 1]; ROOF = [0.38, 0.34, 0.3, 1]; ACCENT = [0.16, 0.13, 0.1, 1]; TEXTURE = "log"
ANCHOR = (-147.72116846086956, 64.84586324347826)
WKB = "010300000001000000180000002f0384c5177762c0ffc3a74a2536504044094499177762c0350bb43b24365040862c1c52167762c067bb9dd81e36504040868e1d147762c09dce5f321f3650405bed612f147762c0de4724c01f365040eadb93d1127762c0a2e7bb002036504002356bdf127762c072bf4351203650401d71c806127762c061b0766f2036504059445e20127762c08ab95add2036504062122ee4117762c0e3d3ade820365040a934bd1f127762c0f4f34b6922365040d9e66b3b127762c0c5b4caa7223650402c2ae274127762c018e137cf22365040d382bcc3127762c0539dc4d6223650400b8ad5d5137762c0595d9896223650401c0cd011147762c00cbdb49723365040462f59cb137762c0acb47ba8233650408202efe4137762c05940571124365040d046ae9b127762c0478dae77243650406479b2f6127762c0bd19355f25365040cfcaac94147762c011ea7d3e253650409c07663b157762c08e507d3125365040e312ec64157762c0b13d6997253650402f0384c5177762c0ffc3a74a25365040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '411054d9-95fe-44fe-ae47-51b404879e46', 'version': 2, 'outline': [[-147.7216518, 64.8460261], [-147.7216307, 64.8459615], [-147.7214747, 64.8456327], [-147.7212055, 64.8456541], [-147.721214, 64.8456879], [-147.7210472, 64.8457033], [-147.7210538, 64.8457225], [-147.7209505, 64.8457297], [-147.7209627, 64.8457559], [-147.720934, 64.8457586], [-147.7209624, 64.8458503], [-147.7209756, 64.8458652], [-147.721003, 64.8458746], [-147.7210406, 64.8458764], [-147.7211713, 64.8458611], [-147.7211999, 64.8459224], [-147.7211663, 64.8459264], [-147.7211785, 64.8459514], [-147.7210215, 64.8459758], [-147.7210649, 64.846031], [-147.7212623, 64.8460232], [-147.7213418, 64.8460201], [-147.7213616, 64.8460444], [-147.7216518, 64.8460261]]},
]
U0, U1, V0, V1 = -7.6, 7.6, -5.5, 5.5  # main block, footprint UV metres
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
    seg_walls(s, -7.6, 7.6, -5.5, 5.5, 0, 7.2)
    s.roof_gable(-7.6,7.6,-5.5,5.5,7.2,11.4,axis='u',over=0.35)
    seg_walls(s, 7.6, 11.3, -5.5, 5.5, 0, 6.0, mat='trim')  # stage5: shiplap lean-to distinct from log
    s.box(7.35,11.55,-5.75,5.75,6.0,6.4,'roof')
    # === stage 2: openings/features ===
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U1,V1)),t,1.0,1.5,3.2,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U1,V0),(U0,V0)),t,1.0,1.5,3.2,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,1.5,3.2,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,1.5,3.2,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U1,V1)),t,1.0,4.7,6.4,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U1,V0),(U0,V0)),t,1.0,4.7,6.4,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,4.7,6.4,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,4.7,6.4,'rect')
    # === stage 3: materials/refinement ===
    s.brackets(((-7.6,5.5),(7.6,5.5)),7.15,n=10); s.brackets(((-7.6,-5.5),(7.6,-5.5)),7.15,n=10); [s.dormer(u,3.2,'N',7.6,w=1.3,h=1.5,depth=1.3) for u in (-4.5,0,4.5)]; s.win(((-7.6,5.5),(7.6,5.5)),0.5,1.3,0.1,2.7,'door'); s.chimney(-5.5,0,10.2,12.2,w=0.65,mat='accent'); s.box(-7.6,7.6,5.5,7.4,2.9,3.15,'roof'); [s.column(u,7.2,0,2.9,r=0.10) for u in (-7.2,-3.6,0,3.6,7.2)]

    # stage 5: shiplap gable ends (stepped pale panels + siding lines)
    # and exposed rafter tails under both eaves (text)
    for su in (-1,1):
        for hw0,hw1,h0,h1 in ((5.45,4.0,7.2,8.3),(4.0,2.55,8.3,9.4),(2.55,1.25,9.4,10.4)):
            s.B.g.quad('trim',P(s.T(su*7.72,-hw0),h0),P(s.T(su*7.72,hw0),h0),P(s.T(su*7.72,hw1),h1),P(s.T(su*7.72,-hw1),h1))
        s.B.g.triangle('trim',P(s.T(su*7.72,-1.25),10.4),P(s.T(su*7.72,1.25),10.4),P(s.T(su*7.72,0),11.35))
    for u in [x*1.22-7.3 for x in range(13)]:
        s.box(u-0.09,u+0.09,5.35,6.05,6.82,7.02,'wall')
        s.box(u-0.09,u+0.09,-6.05,-5.35,6.82,7.02,'wall')
    [s.band(U0,U1,V0,V1,h,h+0.08,mat='accent',off=0.04) for h in (1.2,2.4,3.6,4.8,6.0)]
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 19.23433494567871.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
