#!/usr/bin/env python3
"""Peck, Cicero Goddard, House (10000890), Hinesburg, Chittenden County, VT.
Evidence: Cicero Goddard Peck House, 2.5-story pedimented gable-front Queen Anne wood frame, 3x2-bay ell east + shed rear, polygonal NW tower decorative slate roof/ball finial, Palladian pediment window, bay window, clapboard, standing-seam roof ex-slate, porch across ell. Photos PDF not digitized.
Match: Chosen 8f048ae4 score 38.3, dist 1.7m, area 227m2; evidence ['dist 1.7m']. Rejected neighbours: 6fcfe675 (16, 24m), b193e79c (9, 31m).
Footprint problem: matched score>=34, 1.7m; ell/shed merged in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 38 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="10000890"; NAME='Peck, Cicero Goddard, House'; GERS="8f048ae4-058c-46ea-98a0-3253e30bf02c"
ANG=38; EAVE=6.8; TOTAL=13.6
WALL=[0.95, 0.94, 0.9]; ROOF=[0.55, 0.57, 0.58]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="clapboard"
ANCHOR=(-73.110042025, 44.3318972125)
FOOTPRINTS=[{'gersId': '8f048ae4-058c-46ea-98a0-3253e30bf02c', 'version': 1, 'outline': [[-73.1100994, 44.331932], [-73.1101124, 44.331943], [-73.1102094, 44.331888], [-73.1101254, 44.3318119], [-73.1099784, 44.331895], [-73.1099264, 44.331848], [-73.1098804, 44.3318739], [-73.1100044, 44.3319859], [-73.1100994, 44.331932]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000ca935ade0b4752c0793f6ebf7c2a46409538e1140c4752c06d91b41b7d2a46408e2dbaab0d4752c0a9f7544e7b2a46405fdd674b0c4752c03976f5cf782a46400dd1d7e2094752c05c5a0d897b2a4640e43dbd08094752c01b9fc9fe792a46402b1ecd47084752c0af720dd87a2a4640a11ae54f0a4752c0d79d93837e2a4640ca935ade0b4752c0793f6ebf7c2a4640",-73.110042025,44.3318972125)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(4.25, 0)  # outward-normal centre = main block (offset in merged outline)
    def blk(u0, u1, v0, v1, eave, ridge, roof="gable_u", mat="wall"):
        s.walls(u0, u1, v0, v1, 0, eave, mat=mat)
        if roof == "gable_u": s.roof_gable(u0, u1, v0, v1, eave, ridge, axis="u")
        elif roof == "gable_v": s.roof_gable(u0, u1, v0, v1, eave, ridge, axis="v")
        elif roof == "hip": s.roof_hip(u0, u1, v0, v1, eave, ridge, inset=min(u1-u0, v1-v0)*0.42)
        elif roof == "flat":
            s.box(u0-0.12, u1+0.12, v0-0.12, v1+0.12, eave, ridge, mat="roof")
            s.band(u0, u1, v0, v1, eave-0.42, eave, mat="trim", off=0.1)
        elif roof == "shed_v": s.roof_shed_v(u0, u1, v0, v1, eave, ridge)
        elif roof == "shed_u": s.roof_shed_u(u0, u1, v0, v1, eave, ridge)
        s.band(u0, u1, v0, v1, 0, 0.55, mat="trim", off=0.07)  # stone foundation
    def W(seg, ts, w, h0, h1, kind="rect", mat="accent"):
        for t in ts: s.win(seg, t, w, h0, h1, kind, mat=mat)
    def ts(n): return [(i+0.5)/n for i in range(n)]
    def porch_v(u0, u1, v, sgn, deck, roofh, cols=4, hip=False):
        d = 1.9; va, vb = min(v, v+sgn*d), max(v, v+sgn*d)
        s.box(u0, u1, va, vb, deck-0.3, deck, mat="trim")
        if hip: s.roof_hip(u0-0.15, u1+0.15, min(v-0.1, v+sgn*(d+0.25)), max(v+0.1, v+sgn*(d+0.25)), roofh, roofh+0.85, inset=0.9)
        else:
            s.box(u0-0.15, u1+0.15, min(v-0.1, v+sgn*(d+0.25)), max(v+0.1, v+sgn*(d+0.25)), roofh, roofh+0.3, mat="roof")
            s.box(u0-0.15, u1+0.15, min(v+sgn*(d-0.05), v+sgn*(d+0.25)), max(v+sgn*(d-0.05), v+sgn*(d+0.25)), roofh-0.34, roofh, mat="trim")
        for i in range(cols): s.column(u0+(u1-u0)*i/max(1, cols-1), v+sgn*(d-0.28), deck, roofh, r=0.17)
        s.rail(((u0, v+sgn*(d-0.14)), (u1, v+sgn*(d-0.14))), deck, deck+0.85, n=max(5, int((u1-u0)//0.9)))
        s.brackets(((u0, v+sgn*(d-0.02)), (u1, v+sgn*(d-0.02))), roofh, n=cols*2)
    def porch_u(v0, v1, u, sgn, deck, roofh, cols=4, hip=False):
        d = 1.9; ua, ub = min(u, u+sgn*d), max(u, u+sgn*d)
        s.box(ua, ub, v0, v1, deck-0.3, deck, mat="trim")
        if hip: s.roof_hip(min(u-0.1, u+sgn*(d+0.25)), max(u+0.1, u+sgn*(d+0.25)), v0-0.15, v1+0.15, roofh, roofh+0.85, inset=0.9)
        else:
            s.box(min(u-0.1, u+sgn*(d+0.25)), max(u+0.1, u+sgn*(d+0.25)), v0-0.15, v1+0.15, roofh, roofh+0.3, mat="roof")
            s.box(min(u+sgn*(d-0.05), u+sgn*(d+0.25)), max(u+sgn*(d-0.05), u+sgn*(d+0.25)), v0-0.15, v1+0.15, roofh-0.34, roofh, mat="trim")
        for i in range(cols): s.column(u+sgn*(d-0.28), v0+(v1-v0)*i/max(1, cols-1), deck, roofh, r=0.17)
        s.rail(((u+sgn*(d-0.14), v0), (u+sgn*(d-0.14), v1)), deck, deck+0.85, n=max(5, int((v1-v0)//0.9)))
        s.brackets(((u+sgn*(d-0.02), v0), (u+sgn*(d-0.02), v1)), roofh, n=cols*2)
    def tower(cu, cv, half, h, cap_h, cap="pyramid", mat="wall", capmat="roof", kind="arch", winmat="accent"):
        s.walls(cu-half, cu+half, cv-half, cv+half, 0, h, mat=mat)
        s.band(cu-half, cu+half, cv-half, cv+half, h-0.5, h, mat="trim", off=0.12)
        for seg in [((cu-half, cv+half), (cu+half, cv+half)), ((cu+half, cv+half), (cu+half, cv-half)),
                    ((cu+half, cv-half), (cu-half, cv-half)), ((cu-half, cv-half), (cu-half, cv+half))]:
            W(seg, [0.3, 0.7], 0.62, h-2.3, h-0.65, kind, mat=winmat)
        if cap == "pyramid": s.pyramid(cu, cv, half+0.35, half+0.35, h, cap_h, mat=capmat)
        elif cap == "cone": s.cone(cu, cv, half*1.28, h, cap_h, mat=capmat, seg=8)
        s.cyl(cu, cv, 0.09, cap_h-0.1, cap_h+0.55, mat="trim", seg=8)  # finial
    # main block u 0..8.5, v -4..4 (front = +u); ell and shed behind
    blk(0, 8.5, -4, 4, EAVE, TOTAL)
    blk(-6, 0, 1, 7.2, 5.8, 8.4)                        # ell
    blk(-11, -6, -3, 4, 4.0, 5.2, roof="shed_u")        # rear shed
    s.band(0, 8.5, -4, 4, EAVE-0.4, EAVE, mat="trim", off=0.13)  # pediment band
    front = ((8.5, -4), (8.5, 4))
    s.win(front, 0.5, 1.5, 7.0, 9.3, "arch")             # Palladian pediment window
    W(front, [0.32, 0.68], 0.8, 7.1, 8.7)
    s.win(front, 0.5, 1.1, 9.55, 10.3, "disc")
    for h0, h1 in [(1.0, 3.1), (4.1, 6.2)]:
        W(front, [0.2, 0.5, 0.8], 1.2, h0, h1)
        W(((0, 4), (8.5, 4)), ts(3), 1.15, h0, h1)
        W(((8.5, -4), (0, -4)), ts(3), 1.15, h0, h1)
    s.win(front, 0.5, 1.45, 0.15, 2.9, "door")
    # polygonal tower, decorative slate cone, ball finial
    s.cyl(7.6, 4.6, 1.85, 0, 9.9, mat="wall", seg=10)
    s.cone(7.6, 4.6, 2.3, 9.9, 13.2, mat="roof", seg=10)
    s.cyl(7.6, 4.6, 0.32, 13.2, 13.6, mat="trim", seg=10)
    W(((9.45, 3.9), (9.45, 5.3)), [0.5], 0.85, 4.4, 6.5)
    W(((9.45, 3.9), (9.45, 5.3)), [0.5], 0.85, 1.2, 3.1)
    # bay window on the south side
    s.box(2.8, 5.2, -4.9, -4.0, 0.4, 3.4, mat="wall")
    s.roof_hip(2.6, 5.4, -5.1, -3.9, 3.4, 4.2, inset=0.55)
    W(((5.2, -4.9), (2.8, -4.9)), ts(2), 0.9, 0.9, 3.1)
    W(((-6, 7.2), (0, 7.2)), ts(2), 1.1, 1.0, 5.2)
    porch_v(-5.5, 0, 7.2, 1, 0.35, 3.3, cols=4)         # porch across the ell
    s.chimney(3.6, 0, 9.6, 11.4, w=0.62, mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 13.6m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
