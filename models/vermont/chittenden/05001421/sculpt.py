#!/usr/bin/env python3
"""Ruggles, Lucy, House (05001421), Burlington, Chittenden County, VT.
Evidence: 1857 Lucy Ruggles House, 2.5-story 3x2-bay brick Italianate eaves-front main block, 3.5-story bellcast Mansard tower, paired bracket cornice, splayed brick lintels, 3-story center ell + new rear/north additions differentiated weatherboard.
Match: Chosen e7f6cab9 score 28.8, dist 24.1m, area 342m2, named 'Clement House'; evidence ['dist 24.1m', "name-sim 0.52 'Clement House'"]. Rejected neighbours: 8b4f97ce (19, 21m), 9713cd49 (15, 246m).
Footprint problem: assumptive nearest named 'Clement House' 24m; merged main+tower+ells/additions in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 91 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="05001421"; NAME='Ruggles, Lucy, House'; GERS="e7f6cab9-e39e-43ab-861e-b3244b14fe23"
ANG=91; EAVE=7.4; TOTAL=14.2
WALL=[0.58, 0.29, 0.21]; ROOF=[0.25, 0.25, 0.27]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="brick"
ANCHOR=(-73.20013487727273, 44.47497853181818)
FOOTPRINTS=[{'gersId': 'e7f6cab9-e39e-43ab-861e-b3244b14fe23', 'version': 2, 'outline': [[-73.2002399, 44.474925], [-73.2002387, 44.4748775], [-73.2002313, 44.4748776], [-73.2002307, 44.4748543], [-73.2000542, 44.4748566], [-73.2000562, 44.4749368], [-73.2000918, 44.4749363], [-73.2000934, 44.4749984], [-73.200022, 44.4749994], [-73.200022, 44.4750027], [-73.1999984, 44.475003], [-73.2, 44.4750686], [-73.200022, 44.4750683], [-73.2000221, 44.4750713], [-73.2001129, 44.4750701], [-73.2001127, 44.4750623], [-73.2001972, 44.4750611], [-73.2001958, 44.4750063], [-73.2002419, 44.4750057], [-73.2002408, 44.4749611], [-73.2002721, 44.4749607], [-73.2002712, 44.4749246], [-73.2002399, 44.474925]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000017000000ad7603bbd04c52c0c286a757ca3c464030f9fab5d04c52c0990d32c9c83c4640ad48f196d04c52c02ecd08cac83c4640ef096d94d04c52c0b76e9406c83c46405b9b21b0cd4c52c017a5df19c83c46402c1785b8cd4c52c05dd5a3baca3c4640a84cd64dce4c52c0751772b6ca3c46404f498c54ce4c52c07fd360bfcc3c4640c11e1329cd4c52c0504fc4c7cc3c4640c11e1329cd4c52c07f0173e3cc3c464026d016c6cc4c52c03e40f7e5cc3c4640cdcccccccc4c52c0a22d420ccf3c4640c11e1329cd4c52c0e3eebd09cf3c46408b7e7e29cd4c52c05562e822cf3c46407e4056a6ce4c52c05b67d718cf3c4640ea807fa5ce4c52c0010869d7ce3c46400db0ea07d04c52c0070d58cdce3c4640fb720b02d04c52c06df2a501cd3c46407df266c3d04c52c0f0749dfccc3c4640cbd4c9bed04c52c0a4af7b86cb3c464048f31142d14c52c050b12083cb3c46402a954b3ed14c52c06f884c54ca3c4640ad7603bbd04c52c0c286a757ca3c4640",-73.20013487727273,44.47497853181818)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(-1, -1.5)  # outward-normal centre = main block (offset in merged outline)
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
    # main block u -7..5, v -6..3 (front = -v); ell + additions behind/side
    blk(-7, 5, -6, 3, EAVE, TOTAL)
    blk(-4, 2, 3, 10.5, 8.4, 10.8)                      # 3-story centre ell
    blk(-13, -7, -2, 8, 6.0, 8.6, mat="trim")           # weatherboard additions differentiated
    s.band(-7, 5, -6, 3, EAVE-0.45, EAVE, mat="trim", off=0.13)
    s.brackets(((5, -6.15), (-7, -6.15)), EAVE-0.05, n=12)      # paired bracket cornice
    # 3.5-story bellcast Mansard tower at the front corner
    tower(4.6, -5.2, 2.3, 11.2, 13.4, cap="pyramid", capmat="roof")
    s.pyramid(4.6, -5.2, 1.55, 1.55, 13.0, 14.2, mat="roof")     # bellcast second stage
    front = ((5, -6), (-7, -6))
    for h0, h1 in [(1.0, 3.2), (4.3, 6.6)]:
        W(front, [0.18, 0.5, 0.82], 1.25, h0, h1)
        for t in (0.18, 0.5, 0.82):                              # splayed lintels
            u = 5 - t*12
            s.box(u-0.85, u+0.85, -6.22, -6.02, h1+0.05, h1+0.32, mat="trim")
    s.win(front, 0.5, 1.5, 0.15, 2.9, "door")
    W(((5, -6), (5, 3)), ts(2), 1.2, 1.1, 6.6)
    W(((-4, 10.5), (2, 10.5)), ts(2), 1.15, 1.1, 7.6)
    W(((-13, 8), (-7, 8)), ts(2), 1.1, 1.1, 5.4)
    porch_v(-4, 2, -6, -1, 0.35, 3.3, cols=3)
    s.chimney(-4, -1.5, 9.4, 11.2, w=0.65, mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/total 14.2m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
