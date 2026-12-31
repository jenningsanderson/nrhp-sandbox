#!/usr/bin/env python3
"""Old Red Mill and Mill House (72000113), Jericho, Chittenden County, VT.
Evidence: 1856/1885 Old Red Mill, main block + ell 3 stories, wheel house 1-story shed, central cupola + 2 more cupolas, stone first floor, diamond stamped-metal upper walls/roof, board-and-batten ell, 12/12 sash.
Match: Chosen c04c3a04 score 90.0, dist 0.0m, area 497m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 586f5630 (13, 27m), f0505177 (6, 34m).
Footprint problem: none; point-in footprint, ell/wheel house merged in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 85 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="72000113"; NAME='Old Red Mill and Mill House'; GERS="c04c3a04-422a-4ae9-a057-f3ceb4cc794b"
ANG=85; EAVE=9.4; TOTAL=15.8
WALL=[0.52, 0.2, 0.16]; ROOF=[0.52, 0.2, 0.16]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="board"
ANCHOR=(-72.99949849375, 44.504691825)
FOOTPRINTS=[{'gersId': 'c04c3a04-422a-4ae9-a057-f3ceb4cc794b', 'version': 1, 'outline': [[-72.9995191, 44.504587], [-72.9994564, 44.5045822], [-72.9994523, 44.5046123], [-72.999377, 44.5046071], [-72.9993593, 44.5047378], [-72.9994347, 44.504743], [-72.999431, 44.5047698], [-72.9994525, 44.5047703], [-72.9994337, 44.5048927], [-72.9995786, 44.5049022], [-72.9995976, 44.5047631], [-72.9995824, 44.504762], [-72.9995978, 44.504593], [-72.9995903, 44.5045924], [-72.9995922, 44.5045799], [-72.999521, 44.5045744], [-72.9995191, 44.504587]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000110000008d8ef51ef83f52c04e7e8b4e96404640c9f1f917f73f52c066924726964046405e9ac706f73f52c065d4c62297404640f9d7f2caf53f52c02aea27f796404640059db580f53f52c00a078c3f9b40464034bff5bcf63f52c045f12a6b9b404640f3e670adf63f52c01581fb4b9c404640f3599e07f73f52c0fd3e2d509c4046404c01c4b8f63f52c09c3ef152a040464004328518f93f52c0d756a2a2a04046403f4a3668f93f52c0215dc7139c4046400f6a7528f93f52c0bc218d0a9c404640d4090d69f93f52c03065e0809640464086f99749f93f52c0b3e7d77b964046408c159051f93f52c0075cfc129640464093aaed26f83f52c00d33d9e4954046408d8ef51ef83f52c04e7e8b4e96404640",-72.99949849375,44.504691825)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(10, 1)  # outward-normal centre = main block (offset in merged outline)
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
    # main block u 2..18, v -6..8 (front = +v); ell and wheel house differentiated
    blk(2, 18, -6, 8, EAVE, TOTAL)
    blk(-12, 2, -8, 2, 7.5, 10.5)                       # ell
    blk(12, 22.4, -10.4, -4, 4.5, 5.8, roof="shed_v")   # wheel house
    s.band(2, 18, -6, 8, 0, 3.2, mat="trim", off=0.13)  # stone first floor
    s.band(-12, 2, -8, 2, 0, 2.6, mat="trim", off=0.11)
    for h0, h1 in [(3.9, 6.4), (7.2, 9.1)]:
        W(((2, 8), (18, 8)), ts(6), 1.25, h0, h1)
        W(((18, -6), (2, -6)), ts(6), 1.25, h0, h1)
    W(((2, 8), (18, 8)), ts(6), 1.25, 1.1, 2.9)
    for h0, h1 in [(1.1, 3.4), (4.3, 6.9)]:
        W(((-12, 2), (2, 2)), ts(5), 1.15, h0, h1)
        W(((2, -8), (-12, -8)), ts(5), 1.15, h0, h1)
    W(((12, -10.4), (22.4, -10.4)), ts(3), 1.3, 1.0, 3.9)
    s.win(((2, 8), (18, 8)), 0.5, 1.7, 0.15, 3.1, "door")
    for cu, cv, base, hh in [(10, 1, 12.8, 1.5), (5.5, 1, 12.2, 1.2), (-5, -3, 9.8, 1.5)]:
        s.walls(cu-1.15, cu+1.15, cv-1.15, cv+1.15, base, base+hh, mat="wall")  # cupolas x3
        W(((cu-1.15, cv+1.15), (cu+1.15, cv+1.15)), ts(2), 0.65, base+0.35, base+hh-0.3)
        s.roof_hip(cu-1.35, cu+1.35, cv-1.35, cv+1.35, base+hh, base+hh+1.05, inset=0.95)
        s.cyl(cu, cv, 0.08, base+hh+0.95, base+hh+1.5, mat="trim", seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.4m/total 15.8m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
