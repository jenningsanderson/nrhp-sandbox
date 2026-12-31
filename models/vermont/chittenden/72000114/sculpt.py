#!/usr/bin/env python3
"""U.S. Post Office and Customhouse (72000114), Burlington, Chittenden County, VT.
Evidence: U.S. Post Office and Customhouse, 3-story marble/granite Beaux-Arts, U-plan upper floors, flat roof parapet balustrade, 2-story portico double columns Main St front, large windows, brick rear walls.
Match: Chosen 3cda94d9 score 38.1, dist 1.9m, area 1005m2, named 'Chittenden County Courthouse'; evidence ['dist 1.9m']. Rejected neighbours: f6d1b8e6 (10, 30m), f74e1028 (4, 36m).
Footprint problem: matched 1.9m but Overture name 'Chittenden County Courthouse' is wrong (courthouse demolished, separate ref); U-plan approximated as main mass
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="72000114"; NAME='U.S. Post Office and Customhouse'; GERS="3cda94d9-f7e9-4e8f-b9ae-b903533236b7"
ANG=3; EAVE=12.8; TOTAL=15.4
WALL=[0.84, 0.84, 0.82]; ROOF=[0.25, 0.25, 0.27]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="ashlar"
ANCHOR=(-73.21197649999999, 44.47556375)
FOOTPRINTS=[{'gersId': '3cda94d9-f7e9-4e8f-b9ae-b903533236b7', 'version': 1, 'outline': [[-73.2117848, 44.475758], [-73.2122064, 44.4757431], [-73.2121907, 44.4755174], [-73.2120949, 44.4755208], [-73.2120898, 44.4754486], [-73.2118356, 44.4754576], [-73.2118407, 44.475531], [-73.2117691, 44.4755335], [-73.2117848, 44.475758]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000008e72d5e18d4d52c0ba675da3e53c46401f0027ca944d52c01ae65f26e53c4640fb404d88944d52c0e8d610c1dd3c46407fc97cf6924d52c0ac4896dddd3c46402cb418e1924d52c0e9f6ed7fdb3c46403a88e7b68e4d52c03c516dcbdb3c46408d9d4bcc8e4d52c0f99d2633de3c46406ab3fb9f8d4d52c082531f48de3c46408e72d5e18d4d52c0ba675da3e53c4640",-73.21197649999999,44.47556375)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(0, 16)  # outward-normal centre = main block (offset in merged outline)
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
    # ground floor full; upper U: front bar (+v) + side wings, courtyard open to -v
    blk(-17.2, 16.2, -2, 20.7, 4.6, 5.2, roof="flat")
    blk(-17.2, 16.2, 12, 20.7, EAVE, TOTAL, roof="flat")          # front bar
    blk(-17.2, -9, -2, 12, EAVE, TOTAL, roof="flat")              # west wing
    blk(8, 16.2, -2, 12, EAVE, TOTAL, roof="flat")                # east wing
    blk(-9, 10, -12.2, -2, 8.5, 9.2, roof="flat", mat="trim")   # brick rear stem differentiated
    s.band(-17.2, 16.2, 12, 20.7, EAVE-0.55, EAVE, mat="trim", off=0.14)
    front = ((-17.2, 20.7), (16.2, 20.7))
    for h0, h1 in [(1.0, 4.2), (5.4, 8.6), (9.6, 12.3)]:
        W(front, ts(9), 1.7, h0, h1)
        W(((-17.2, -2), (-17.2, 20.7)), ts(6), 1.55, h0, h1)
        W(((16.2, 20.7), (16.2, -2)), ts(6), 1.55, h0, h1)
    W(((-9, -2), (-9, 12)), ts(4), 1.4, 5.4, 12.3)                # courtyard faces
    W(((8, 12), (8, -2)), ts(4), 1.4, 5.4, 12.3)
    W(((-9, -12.2), (10, -12.2)), ts(5), 1.4, 1.2, 7.9)
    # 2-story double-column Main St portico
    s.box(-9.5, 9.5, 20.7, 23.2, 0.1, 0.5, mat="trim")
    for i in range(7):
        u = -8.4 + i*2.8
        s.column(u-0.42, 22.75, 0.5, 6.4, r=0.27)
        s.column(u+0.42, 22.75, 0.5, 6.4, r=0.27)
        s.column(u-0.42, 22.75, 6.9, 12.5, r=0.25)
        s.column(u+0.42, 22.75, 6.9, 12.5, r=0.25)
    s.box(-9.7, 9.7, 20.6, 23.35, 6.4, 6.9, mat="trim")           # balcony/entablature
    s.rail(((-9.5, 23.15), (9.5, 23.15)), 6.9, 7.75, n=20)
    s.box(-9.9, 9.9, 20.5, 23.5, 12.5, 13.15, mat="trim")
    s.roof_hip(-9.9, 9.9, 20.5, 23.5, 13.15, 14.6, inset=1.3)
    s.win(front, 0.5, 2.2, 0.15, 4.0, "door")
    # parapet balustrade, front and sides
    s.rail(((-17.0, 20.55), (16.0, 20.55)), 14.6, 15.35, n=34)
    s.rail(((-17.05, -1.8), (-17.05, 20.55)), 14.6, 15.35, n=22)
    s.rail(((16.05, 20.55), (16.05, -1.8)), 14.6, 15.35, n=22)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.8m/total 15.4m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
