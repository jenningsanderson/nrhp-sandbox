#!/usr/bin/env python3
"""LeFarriere House (07000499), Burlington, Chittenden County, VT.
Evidence: c.1888 LeFerriere House, 2.5-story Queen Anne ell-plan apartment house, two east gable wings, 2-story polygonal tower with cap/finial, polygonal entrance porch, slate roof, vinyl over clapboard, c.1990 rear wing.
Match: Chosen 17ca14b4 score 22.4, dist 17.6m, area 143m2; evidence ['dist 17.6m']. Rejected neighbours: d8384626 (20, 20m), ce3e345b (19, 21m).
Footprint problem: assumptive in Intervale cluster by house-number order 171-173 between Normand/Mintzer; rear wing merged in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 148 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="07000499"; NAME='LeFarriere House'; GERS="17ca14b4-58e9-418e-8294-172073b5b10f"
ANG=148; EAVE=6.8; TOTAL=11.4
WALL=[0.92, 0.88, 0.78]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="clapboard"
ANCHOR=(-73.21054341666667, 44.48902386666666)
FOOTPRINTS=[{'gersId': '17ca14b4-58e9-418e-8294-172073b5b10f', 'version': 1, 'outline': [[-73.2104505, 44.4889385], [-73.2103945, 44.4890021], [-73.2106119, 44.4890994], [-73.2106409, 44.4890664], [-73.2105679, 44.4890337], [-73.2105948, 44.4890031], [-73.2104505, 44.4889385]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000051bb5f05784d52c0aea06989953e464088307e1a774d52c07196ed9e973e464080a955aa7a4d52c022bf23cf9a3e4640cd2cf8237b4d52c046c950ba993e46409805c9f1794d52c0291202a8983e46404aad9c627a4d52c0411251a7973e464051bb5f05784d52c0aea06989953e4640",-73.21054341666667,44.48902386666666)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(0, 0)  # outward-normal centre = main block (offset in merged outline)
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
    # main block u -6..6, v -4..4 (front/east = +u); two east gable wings
    blk(-6, 6, -4, 4, EAVE, TOTAL)
    blk(6, 9.5, -4, -0.3, 6.4, 9.6)
    blk(6, 9.5, 0.3, 4, 6.4, 9.6)
    blk(-11.2, -6, -3, 3, 5.5, 8.0)                     # rear wing differentiated
    # 2-story polygonal tower with cap + finial
    s.cyl(8.6, 3.4, 1.75, 0, 8.8, mat="wall", seg=10)
    s.cone(8.6, 3.4, 2.15, 8.8, 11.4, mat="roof", seg=10)
    s.cyl(8.6, 3.4, 0.09, 11.3, 11.95, mat="trim", seg=8)
    W(((10.35, 2.6), (10.35, 4.2)), [0.5], 0.8, 4.4, 6.4)
    W(((10.35, 2.6), (10.35, 4.2)), [0.5], 0.8, 1.2, 3.0)
    # polygonal entrance porch between the wings
    s.cyl(9.6, 0, 1.55, 0, 3.1, mat="trim", seg=10)
    s.cone(9.6, 0, 1.95, 3.1, 4.5, mat="roof", seg=10)
    s.win(((11.15, -0.7), (11.15, 0.7)), 0.5, 1.3, 0.15, 2.8, "door")
    for h0, h1 in [(1.0, 3.0), (4.1, 6.1)]:
        W(((9.5, -4), (9.5, -0.3)), [0.5], 1.2, h0, h1)
        W(((9.5, 0.3), (9.5, 4)), [0.3], 1.2, h0, h1)
        W(((-6, 4), (6, 4)), ts(4), 1.15, h0, h1)
        W(((6, -4), (-6, -4)), ts(4), 1.15, h0, h1)
    porch_v(-4, 2, -4, -1, 0.35, 3.3, cols=4)           # 2-story porch/balcony, both levels
    porch_v(-4, 2, -4, -1, 3.6, 6.4, cols=4)
    s.chimney(0, 0, 9.4, 11.2, w=0.62, mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 11.4m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
