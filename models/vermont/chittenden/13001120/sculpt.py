#!/usr/bin/env python3
"""Roberge--Desautels Apartment House (13001120), Burlington, Chittenden County, VT.
Evidence: c.1900 Roberge-Desautels Apartment House, tall 2.5-story gable-front wood frame, clapboard, slate scalloped bands, tall 3-story front bay window gable-topped, south bay windows, twin entries, shed dormers. Photos PDF not digitized.
Match: Chosen 32a2a6c3 score 31.4, dist 8.6m, area 295m2; evidence ['dist 8.6m']. Rejected neighbours: 71a4cd17 (28, 12m), b1a7e92f (27, 13m).
Footprint problem: assumptive nearest 9m; rear addition merged in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 147 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="13001120"; NAME='Roberge--Desautels Apartment House'; GERS="32a2a6c3-ecf8-4d3f-8d7f-95f438054244"
ANG=147; EAVE=7.2; TOTAL=11.2
WALL=[0.95, 0.94, 0.9]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="clapboard"
ANCHOR=(-73.21261246666667, 44.486601175000004)
FOOTPRINTS=[{'gersId': '32a2a6c3-ecf8-4d3f-8d7f-95f438054244', 'version': 1, 'outline': [[-73.2125849, 44.4864517], [-73.2124989, 44.4865451], [-73.2125395, 44.4865641], [-73.2124988, 44.4866084], [-73.2125685, 44.4866411], [-73.2125411, 44.4866708], [-73.2126898, 44.4867405], [-73.2127145, 44.4867137], [-73.2126186, 44.4866687], [-73.2127174, 44.4865615], [-73.2126734, 44.4865409], [-73.2127042, 44.4865076], [-73.2125849, 44.4864517]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000e647b2fd9a4d52c0b44a9f0c443e4640e77bfc94994d52c0b8431e1c473e4640ed66463f9a4d52c02f7480bb473e46401d1c9194994d52c0bdfa1d2f493e46403aeae8b89a4d52c0dab16c414a3e46409363fc459a4d52c086f5903a4b3e464057ccadb59c4d52c0c19140834d3e4640a438471d9d4d52c0f10170a24c3e46405d610b8b9b4d52c0513ef3284b3e4640921271299d4d52c011ffb0a5473e4640aa6ee4709c4d52c04dd5e2f8463e464033ae13f29c4d52c0b3a08be1453e4640e647b2fd9a4d52c0b44a9f0c443e4640",-73.21261246666667,44.486601175000004)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(4, 0)  # outward-normal centre = main block (offset in merged outline)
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
    # main block u -2..10, v -5..5 (front = +u); rear addition behind
    blk(-2, 10, -5, 5, EAVE, TOTAL)
    blk(-10.8, -2, -4, 6, 6.0, 8.8, mat="trim")          # rear addition differentiated
    # tall 3-story gable-topped front bay window
    s.walls(10, 12.3, -2.1, 2.1, 0, 9.4, mat="wall")
    s.roof_gable(10, 12.3, -2.1, 2.1, 9.4, 11.0, axis="u")
    for h0, h1 in [(1.0, 3.1), (4.1, 6.3), (7.3, 9.1)]:
        W(((12.3, -2.1), (12.3, 2.1)), ts(2), 1.25, h0, h1)
        W(((12.3, 2.1), (10, 2.1)), [0.5], 1.1, h0, h1)
        W(((10, -2.1), (12.3, -2.1)), [0.5], 1.1, h0, h1)
    front = ((10, -5), (10, 5))
    for h0, h1 in [(1.0, 3.1), (4.1, 6.3)]:
        W(front, [0.14, 0.86], 1.15, h0, h1)
        W(((-2, 5), (10, 5)), ts(5), 1.1, h0, h1)
        W(((10, -5), (-2, -5)), ts(5), 1.1, h0, h1)
    s.win(front, 0.14, 1.35, 0.15, 2.9, "door")          # twin entries flanking the bay
    s.win(front, 0.86, 1.35, 0.15, 2.9, "door")
    for uc in (1.5, 6.5):                                # south bay windows
        s.box(uc-1.3, uc+1.3, -5.9, -5.0, 0.4, 3.5, mat="wall")
        s.roof_hip(uc-1.5, uc+1.5, -6.05, -4.9, 3.5, 4.35, inset=0.55)
        W(((uc+1.3, -5.9), (uc-1.3, -5.9)), ts(2), 0.95, 0.9, 3.2)
    for uu in (1.0, 4.5, 8.0):                           # shed dormers
        s.dormer(uu, -4.3, "S", EAVE+0.1, w=1.5, h=1.5, depth=1.7)
        s.dormer(uu, 4.3, "N", EAVE+0.1, w=1.5, h=1.5, depth=1.7)
    W(((-10.8, 6), (-2, 6)), ts(3), 1.1, 1.0, 5.4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/total 11.2m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
