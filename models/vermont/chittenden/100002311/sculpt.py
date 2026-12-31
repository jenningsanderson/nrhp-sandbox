#!/usr/bin/env python3
"""District No.5 Schoolhouse (100002311), Underhill, Chittenden County, VT.
Evidence: 1861 District No.5 Schoolhouse, 2-story 3x6-bay gable-front Greek Revival frame, clapboard, standing-seam metal roof, corbelled brick chimney, cornice returns, centered paneled entry. Photos PDF not digitized.
Match: Chosen 5400c200 score 112.2, dist 0.0m, area 95m2, named 'District No. 5 School'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.89 'District No. 5 School'"]. Rejected neighbours: a5c06f0b (6, 34m), 6f57d534 (0, 290m).
Footprint problem: none; named point-in footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 129 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="100002311"; NAME='District No.5 Schoolhouse'; GERS="5400c200-baaf-4963-ae4b-bbecdfc8c4c5"
ANG=129; EAVE=6.2; TOTAL=9.9
WALL=[0.95, 0.94, 0.9]; ROOF=[0.55, 0.57, 0.58]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="clapboard"
ANCHOR=(-72.8954294, 44.50882995)
FOOTPRINTS=[{'gersId': '5400c200-baaf-4963-ae4b-bbecdfc8c4c5', 'version': 1, 'outline': [[-72.8955154, 44.508848], [-72.8954228, 44.5087662], [-72.8953434, 44.5088119], [-72.895436, 44.5088937], [-72.8955154, 44.508848]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000001e04d31f503952c0485167ee21414640f0856e9b4e3952c0b42737401f414640206c674e4d3952c0662893bf204146404feacbd24e3952c0fa51c36d234146401e04d31f503952c0485167ee21414640",-72.8954294,44.50882995)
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
    # gable-front schoolhouse u -5.85..5.85, v -4.05..4.05; front = +u, 3 bays; sides 6 bays
    blk(-5.8, 5.8, -4.0, 4.0, EAVE, TOTAL)
    s.band(-5.8, 5.8, -4.0, 4.0, EAVE-0.38, EAVE, mat="trim", off=0.12)
    for vv in (-4.0, 4.0):                              # cornice returns
        s.box(4.9, 5.95, vv-0.16, vv+0.16, EAVE-0.38, EAVE, mat="trim")
    front = ((5.8, -4.0), (5.8, 4.0))
    for h0, h1 in [(1.0, 3.0), (4.1, 5.9)]:
        W(front, [0.17, 0.83], 1.15, h0, h1)
        if h0 > 2: s.win(front, 0.5, 1.1, h0, h1)
    s.win(front, 0.5, 1.45, 0.15, 2.9, "door")          # centred paneled entry
    for vv in (-1.05, 1.05): s.box(5.8, 6.05, vv-0.16, vv+0.16, 0, 3.3, mat="trim")
    s.box(5.8, 6.1, -1.35, 1.35, 3.3, 3.68, mat="trim") # entry entablature
    for h0, h1 in [(1.0, 3.0), (4.1, 5.9)]:             # 6-bay sides
        W(((-5.8, 4.0), (5.8, 4.0)), ts(6), 0.92, h0, h1)
        W(((5.8, -4.0), (-5.8, -4.0)), ts(6), 0.92, h0, h1)
    W(((-5.8, 4.0), (-5.8, -4.0)), ts(3), 1.1, 1.0, 5.9)
    s.chimney(3.4, 0, 8.4, 9.9, w=0.58, mat="trim")      # corbelled chimney, seated
    s.box(3.02, 3.78, -0.38, 0.38, 9.45, 9.72, mat="trim")
    s.steps(front, 0.5, w=2.2, top=0.35, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/total 9.9m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
