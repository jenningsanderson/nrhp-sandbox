#!/usr/bin/env python3
"""Dumas Tenements (11000928), Winooski, Chittenden County, VT.
Evidence: Dumas Tenements, 8x4-bay 2-story flat-roof tenement, vinyl over clapboard, parapet, paired scrolled bracket cornice/belt course, symmetrical 1/1 windows, 2-story 3x1-bay hip-roof front porch, stone foundation. Photos PDF not digitized; two tenement buildings in listing.
Match: Chosen b0b665f5 score 23.9, dist 16.1m, area 250m2; evidence ['dist 16.1m']. Rejected neighbours: 6aa3f971 (22, 18m), 189adca4 (17, 23m).
Footprint problem: assumptive nearest 16m; modelled one tenement block, second tenement is adjacent footprint not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 6 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="11000928"; NAME='Dumas Tenements'; GERS="b0b665f5-223e-4520-92d2-83ef31bdab70"
ANG=6; EAVE=6.8; TOTAL=7.6
WALL=[0.92, 0.88, 0.78]; ROOF=[0.25, 0.25, 0.27]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="clapboard"
ANCHOR=(-73.191377575, 44.49099995)
FOOTPRINTS=[{'gersId': 'b0b665f5-223e-4520-92d2-83ef31bdab70', 'version': 1, 'outline': [[-73.1912753, 44.4910709], [-73.1914973, 44.4910553], [-73.1914799, 44.490929], [-73.1912578, 44.4909446], [-73.1912753, 44.4910709]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000001682c1da3d4c52c036c24769db3e46406d31e47d414c52c084036be6da3e4640d915e934414c52c039d4efc2d63e4640b7065b913d4c52c0eb92cc45d73e46401682c1da3d4c52c036c24769db3e4640",-73.191377575,44.49099995)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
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
    # tenement block u -8.9..8.9, v -7.1..7.1; front = +v, 8 bays
    blk(-8.8, 8.8, -7.0, 7.0, EAVE, TOTAL, roof="flat")
    s.band(-8.8, 8.8, -7.0, 7.0, EAVE-0.95, EAVE-0.6, mat="trim", off=0.12)  # belt course
    s.brackets(((-8.8, 7.18), (8.8, 7.18)), EAVE-0.05, n=18)   # paired bracket cornice
    front = ((-8.8, 7.0), (8.8, 7.0))
    for h0, h1 in [(1.0, 3.1), (4.1, 6.2)]:
        W(front, ts(8), 1.15, h0, h1)
        W(((8.8, -7.0), (-8.8, -7.0)), ts(8), 1.1, h0, h1)
        W(((8.8, 7.0), (8.8, -7.0)), ts(4), 1.1, h0, h1)
        W(((-8.8, -7.0), (-8.8, 7.0)), ts(4), 1.1, h0, h1)
    s.win(front, 0.4375, 1.4, 0.15, 2.9, "door")
    s.win(front, 0.5625, 1.4, 0.15, 2.9, "door")
    porch_v(-3.4, 3.4, 7.0, 1, 0.35, 3.35, cols=4, hip=True)   # 2-story 3-bay hip porch
    porch_v(-3.4, 3.4, 7.0, 1, 3.65, 6.55, cols=4, hip=True)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 7.6m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
