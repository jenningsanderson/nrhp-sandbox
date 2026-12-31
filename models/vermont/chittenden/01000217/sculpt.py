#!/usr/bin/env python3
"""First Baptist Church (01000217), Burlington, Chittenden County, VT.
Evidence: First Baptist Church, brick Italianate/Romanesque, 2-story 6-bay main block, projecting entry tower with 110ft copper steeple (green patina), stone lintels, brick belt course/buttresses, slate gable roof, 1984 3-story north addition, arched windows.
Match: Chosen 350c3d3d score 21.9, dist 18.1m, area 781m2; evidence ['dist 18.1m']. Rejected neighbours: c0509c60 (29, 11m), aad94a8b (27, 13m).
Footprint problem: reassigned by size/form: top candidates are 101/86m2 fragments; chosen 781m2 brick church footprint 18m from point, main block+addition merged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 30 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="01000217"; NAME='First Baptist Church'; GERS="350c3d3d-e254-40ad-9a53-d4e8d1ebfb15"
ANG=30; EAVE=8.2; TOTAL=33.5
WALL=[0.58, 0.29, 0.21]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.25, 0.55, 0.48]; TEXTURE="brick"
ANCHOR=(-73.22265915, 44.484359875)
FOOTPRINTS=[{'gersId': '350c3d3d-e254-40ad-9a53-d4e8d1ebfb15', 'version': 1, 'outline': [[-73.2229038, 44.4843955], [-73.222736, 44.4841904], [-73.2224145, 44.4843242], [-73.2225823, 44.4845294], [-73.2229038, 44.4843955]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ddc94c0e444e52c02f6af7ab003e464014e97e4e414e52c0c28476f3f93d4640ffe9060a3c4e52c0a8d4db55fe3d4640c8cad4c93e4e52c0aa79330f053e4640ddc94c0e444e52c02f6af7ab003e4640",-73.22265915,44.484359875)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(3, 0)  # outward-normal centre = main block (offset in merged outline)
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
    # main gabled brick church within merged bounds u -14.9..14.9, v -13.2..13.2; front = +u
    blk(-6, 12, -7, 7, EAVE, 13.0)
    blk(-8, 8, 7, 13, 9.5, 10.3, roof="flat")          # 1984 3-story north addition
    blk(-10, 4, -13, -7, 6.0, 8.2, roof="hip")          # lower south wing
    s.band(-6, 12, -7, 7, 4.35, 4.65, mat="trim", off=0.1)   # brick belt course (stone read)
    s.band(-6, 12, -7, 7, EAVE-0.45, EAVE, mat="trim", off=0.13)
    # projecting entry tower, open belfry stage, 110 ft copper-patina steeple
    tower(12.7, 0, 2.2, 17.0, 33.5, cap="cone", capmat="accent")
    s.win(((14.9, -2.2), (14.9, 2.2)), 0.5, 1.6, 0.15, 3.6, "arch")  # entry arch
    # six tall arched side windows + buttresses between bays
    W(((-6, 7), (12, 7)), ts(6), 1.35, 1.2, 7.5, "arch")
    W(((12, -7), (-6, -7)), ts(6), 1.35, 1.2, 7.5, "arch")
    for i in range(7):
        u = -6 + i*3.0
        s.box(u-0.32, u+0.32, 6.9, 7.55, 0, 6.4, mat="wall")
        s.box(u-0.32, u+0.32, -7.55, -6.9, 0, 6.4, mat="wall")
    W(((12, -7), (12, 7)), [0.16, 0.84], 1.3, 1.4, 7.4, "arch")   # front flanking windows
    W(((-8, 13), (8, 13)), ts(5), 1.2, 1.2, 8.6, "arch")          # addition windows
    W(((4, -13), (-10, -13)), ts(4), 1.15, 1.2, 5.2, "arch")
    s.steps(((14.9, -2.2), (14.9, 2.2)), 0.5, w=2.6, top=0.4, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m/total 33.5m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
