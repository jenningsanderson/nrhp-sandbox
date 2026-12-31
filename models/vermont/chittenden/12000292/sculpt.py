#!/usr/bin/env python3
"""Duplex at 22--26 Johnson Street (12000292), Burlington, Chittenden County, VT.
Evidence: c.1888 Duplex 22-26 Johnson St, 2.5-story 4x3-bay gable-front wood frame, clapboard, slate roof scalloped shingle bands, 1-story entry porches both sides, rear addition wrapping sides. Photos PDF not digitized.
Match: Chosen bbf2925e score 90.0, dist 0.0m, area 1673m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 29b469b9 (15, 25m), cf9d82db (15, 25m).
Footprint problem: SHARED/MERGED: point-in 1673m2 footprint also contains Robarge duplex and neighbours; modelled main duplex mass within merged outline, anchor unverified
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 93 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="12000292"; NAME='Duplex at 22--26 Johnson Street'; GERS="bbf2925e-3710-46fe-96a6-b87b2ef050b1"
ANG=93; EAVE=6.6; TOTAL=10.2
WALL=[0.95, 0.94, 0.9]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="clapboard"
ANCHOR=(-73.21675709444445, 44.4841043)
FOOTPRINTS=[{'gersId': 'bbf2925e-3710-46fe-96a6-b87b2ef050b1', 'version': 1, 'outline': [[-73.2166525, 44.4844285], [-73.2166534, 44.4844416], [-73.2167392, 44.4844387], [-73.2167383, 44.4844251], [-73.216807, 44.4844227], [-73.2168063, 44.4844123], [-73.2169548, 44.4844072], [-73.2169204, 44.4839001], [-73.2168591, 44.4839022], [-73.2168573, 44.4838747], [-73.2168353, 44.4838755], [-73.2168288, 44.4837778], [-73.2167504, 44.4837805], [-73.2167521, 44.4838068], [-73.2166157, 44.4838114], [-73.2166197, 44.4838713], [-73.2166004, 44.483872], [-73.216637, 44.484429], [-73.2166525, 44.4844285]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000130000002f8672a2dd4d52c00b60cac0013e46404de438a6dd4d52c03469ae2e023e4640b8f0170edf4d52c058b55a16023e46409a92510adf4d52c047ee44a4013e4640cfa2772ae04d52c053f82290013e464046048827e04d52c0dc23e538013e464074ad6296e24d52c035f91c0e013e464075f51906e24d52c0fc034070f03d4640c295fd04e14d52c032bbdd81f03d464087d970fde04d52c050ee2d9bef3d464093872aa1e04d52c0f7eae3a1ef3d46402e35e785e04d52c0f2c3526eec3d464046d9113ddf4d52c0a5f8f884ec3d4640b7353344df4d52c08dca9761ed3d464036d31808dd4d52c04b372e88ed3d4640d6cadf18dd4d52c08b7ca87eef3d46403c93ecc7dc4d52c09db98784ef3d4640a1866f61dd4d52c0f31dfcc4013e46402f8672a2dd4d52c00b60cac0013e4640",-73.21675709444445,44.4841043)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(-8.5, 0)  # outward-normal centre = main block (offset in merged outline)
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
    # duplex at documented scale inside shared outline; front = +u end of this block
    blk(-15, -2, -6, 6, EAVE, TOTAL)
    front = ((-2, -6), (-2, 6))
    for h0, h1 in [(1.0, 3.0), (4.1, 6.0)]:
        W(front, [0.14, 0.38, 0.62, 0.86], 1.15, h0, h1)
        W(((-15, 6), (-2, 6)), ts(3), 1.1, h0, h1)
        W(((-2, -6), (-15, -6)), ts(3), 1.1, h0, h1)
    for k, h in enumerate((7.0, 7.9, 8.8)):              # scalloped slate bands, front gable
        wdt = 4.6 - k*1.15
        s.box(-2.14, -1.94, -wdt, wdt, h, h+0.3, mat="trim")
    s.band(-15, -2, -6, 6, EAVE-0.35, EAVE, mat="trim", off=0.11)
    s.win(((-15, 6), (-2, 6)), 0.72, 1.35, 0.15, 2.85, "door")
    s.win(((-2, -6), (-15, -6)), 0.28, 1.35, 0.15, 2.85, "door")
    porch_v(-6.5, -1.5, 6, 1, 0.35, 3.3, cols=3, hip=True)     # entry porches both sides
    porch_v(-6.5, -1.5, -6, -1, 0.35, 3.3, cols=3, hip=True)
    s.chimney(-8.5, 0, 9.0, 10.8, w=0.62, mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/total 10.2m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
