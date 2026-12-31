#!/usr/bin/env python3
"""Normand House (07000497), Burlington, Chittenden County, VT.
Evidence: 1869 Normand House, 2-story 4x3-bay late Italianate/Queen Anne wood-frame apartment house, shed roof sloping from bracketed front cornice/frieze, clapboard, 2-story recessed front porch turned posts, rear wings.
Match: Chosen 19c4b67f score 24.0, dist 16.0m, area 218m2; evidence ['dist 16.0m']. Rejected neighbours: d8384626 (31, 9m), 361ebdc3 (24, 16m).
Footprint problem: reassigned within Intervale cluster: top 62m2 is rear wing fragment; chosen 218m2 main-block footprint south, house-number order 163-165 south of 171/175
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 58 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="07000497"; NAME='Normand House'; GERS="19c4b67f-db77-4e8c-9cc8-f48cc08dd70c"
ANG=58; EAVE=6.6; TOTAL=7.8
WALL=[0.92, 0.88, 0.78]; ROOF=[0.25, 0.25, 0.27]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="clapboard"
ANCHOR=(-73.21032238333333, 44.4885663)
FOOTPRINTS=[{'gersId': '19c4b67f-db77-4e8c-9cc8-f48cc08dd70c', 'version': 1, 'outline': [[-73.2103399, 44.488464], [-73.2102571, 44.4885594], [-73.2102794, 44.4885693], [-73.2102379, 44.4886171], [-73.2103479, 44.4886656], [-73.2104721, 44.4885224], [-73.2103399, 44.488464]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000cfe27b35764d52c0fda204fd853e46401e1032da744d52c0a2934a1d893e46407181ba37754d52c031aa5670893e46404d38aa89744d52c0186250018b3e464011d20957764d52c0115729988c3e46401c8ef85f784d52c085aee9e6873e4640cfe27b35764d52c0fda204fd853e4640",-73.21032238333333,44.4885663)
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
    # main block u -8..7, v -2..6.5 (front = +v); shed roof rises to front cornice
    blk(-8, 7, -2, 6.5, 6.1, TOTAL, roof="shed_v")
    blk(-10.2, -4, -4.7, -2, 5.0, 7.0)                  # rear wings differentiated
    blk(2, 8.2, -4.7, -2, 5.0, 7.0)
    s.band(-8, 7, -2, 6.5, 6.9, 7.55, mat="trim", off=0.14)      # bracketed cornice/frieze
    s.brackets(((-8, 6.68), (7, 6.68)), 7.5, n=14)
    front = ((-8, 6.5), (7, 6.5))
    for h0, h1 in [(1.0, 3.0), (4.1, 6.2)]:
        W(front, ts(4), 1.2, h0, h1)
    s.win(front, 0.375, 1.4, 0.15, 2.9, "door")
    W(((7, 6.5), (7, -2)), ts(3), 1.15, 1.0, 6.1)
    W(((-8, -2), (-8, 6.5)), ts(3), 1.15, 1.0, 6.1)
    W(((-10.2, -4.7), (-4, -4.7)), ts(2), 1.1, 1.0, 4.4)
    W(((8.2, -4.7), (2, -4.7)), ts(2), 1.1, 1.0, 4.4)
    # 2-story recessed front porch, both levels
    porch_v(-6.5, 5.5, 6.5, 1, 0.35, 3.35, cols=6)
    porch_v(-6.5, 5.5, 6.5, 1, 3.65, 6.55, cols=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/total 7.8m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
