#!/usr/bin/env python3
"""Richmond Congregational Church (01000326), Richmond, Chittenden County, VT.
Evidence: Richmond Congregational Church, Colonial Revival, clapboard/vinyl + green shingle tower, bell tower with open 3rd-story colonnade and finial, pedimented entry porch, 3-sided apse, stained glass, office extension south 4-bay 2-story, hipped wing.
Match: Chosen 10989a9a score 51.7, dist 13.3m, area 582m2, named 'Richmond Congregational Church'; evidence ['dist 13.3m', "name-sim 1.00 'Richmond Congregational Church'"]. Rejected neighbours: 9c6f34a8 (39, 1m), 3670e30c (34, 6m).
Footprint problem: named footprint; church+apse+office extension merged in outline, modelled as main mass with tower
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 143 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="01000326"; NAME='Richmond Congregational Church'; GERS="10989a9a-9597-4d54-9cda-bfdf44bebda0"
ANG=143; EAVE=6.2; TOTAL=15.2
WALL=[0.95, 0.94, 0.9]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.22, 0.45, 0.32]; TEXTURE="clapboard"
ANCHOR=(-72.99526130833333, 44.403690675)
FOOTPRINTS=[{'gersId': '10989a9a-9597-4d54-9cda-bfdf44bebda0', 'version': 2, 'outline': [[-72.9954013, 44.4038182], [-72.9955457, 44.4036832], [-72.9952311, 44.4035116], [-72.9950967, 44.4036375], [-72.9951257, 44.4036533], [-72.9950979, 44.4036794], [-72.9951918, 44.4037306], [-72.9952123, 44.4037114], [-72.9952424, 44.4037278], [-72.9953418, 44.4036841], [-72.9953588, 44.4036934], [-72.9952902, 44.4037576], [-72.9954013, 44.4038182]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000005679a7a7b43f52c0ca439550b033464019cb4f05b73f52c0eaf81ee4ab334640939dc8ddb13f52c040c7a244a6334640e2b611aaaf3f52c038f8c264aa3346402f3ab423b03f52c014364de9aa3346405f341aafaf3f52c0d2883ec4ab334640d58ff238b13f52c07eb2bd71ad334640ed44ee8eb13f52c0dd02aed0ac334640ece52d0db23f52c036be405aad334640e0d517aeb33f52c025b5abebab3346404b7265f5b33f52c0374eaf39ac334640e0c1aad5b23f52c077c13b54ae3346405679a7a7b43f52c0ca439550b0334640",-72.99526130833333,44.403690675)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(10.5, 6.5)  # outward-normal centre = main block (offset in merged outline)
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
    # church + apse + office extension + hipped wing in bounds u -14..17.6, v -6.9..14.4; front = +u
    blk(4, 17, 0, 13, EAVE, 10.5)
    s.prism([(4, 3.5), (1.2, 5.2), (1.2, 8.8), (4, 10.5)], 0, 5.4, cap="roof")  # 3-sided apse
    blk(-13, 2, -6, 4, 6.4, 9.4)                       # office extension, 4-bay
    blk(-6, 4, 6, 14, 5.5, 8.0, roof="hip")             # hipped wing
    s.band(4, 17, 0, 13, EAVE-0.4, EAVE, mat="trim", off=0.12)
    # green-shingle bell tower, open colonnade stage, finial
    tower(15.4, 11.2, 1.9, 12.4, 15.2, cap="pyramid", mat="accent", capmat="accent", winmat="trim")
    for du in (-1.75, 1.75):
        for dv in (-1.75, 1.75): s.column(15.4+du, 11.2+dv, 9.6, 12.4, r=0.16)
    # large arched front stained-glass window into the gable
    front = ((17, 0), (17, 13))
    s.win(front, 0.42, 2.9, 2.2, 8.0, "arch")
    s.win(front, 0.42, 1.5, 0.15, 2.0, "door")
    # pedimented entry porch (columns + gable pediment, not a slab)
    porch_u(3.2, 7.6, 17, 1, 0.35, 3.4, cols=3)
    s.roof_gable(16.9, 19.2, 3.0, 7.8, 3.7, 5.1, axis="u")
    W(((4, 13), (17, 13)), ts(4), 1.3, 1.3, 5.6, "arch")
    W(((17, 0), (4, 0)), ts(4), 1.3, 1.3, 5.6, "arch")
    W(((-13, -6), (2, -6)), ts(4), 1.2, 1.1, 5.7)
    W(((-13, 4), (-13, -6)), ts(2), 1.15, 1.1, 5.7)
    W(((-6, 14), (4, 14)), ts(3), 1.15, 1.1, 4.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/total 15.2m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
