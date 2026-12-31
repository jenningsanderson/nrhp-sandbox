#!/usr/bin/env python3
"""Apartment Building at 27 and 31 Peru Street and 29 Johnson Street (13001119), Burlington, Chittenden County, VT.
Evidence: Apartment Building 27/31 Peru + 29 Johnson, 3x6-bay 2.5-story gable-roof wood frame, clapboard, slate scalloped bands, cross-gable east, center ridge chimney, redstone foundation, front/rear porches. Photos PDF not digitized.
Match: Chosen ad9bddb7 score 90.0, dist 0.0m, area 106m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: a2a918be (36, 4m), dae605dc (30, 10m).
Footprint problem: point-in but footprint split with adjacent fragment; modelled main front block
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 2 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="13001119"; NAME='Apartment Building at 27 and 31 Peru Street and 29 Johnson Street'; GERS="ad9bddb7-ad87-4912-b094-f244d3634f54"
ANG=2; EAVE=6.8; TOTAL=10.4
WALL=[0.92, 0.88, 0.78]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="clapboard"
ANCHOR=(-73.2157838, 44.48443196666667)
FOOTPRINTS=[{'gersId': 'ad9bddb7-ad87-4912-b094-f244d3634f54', 'version': 1, 'outline': [[-73.2158959, 44.4844618], [-73.2158927, 44.4843906], [-73.2157153, 44.4843946], [-73.2157173, 44.48444], [-73.2157402, 44.4844395], [-73.2157414, 44.4844653], [-73.2158959, 44.4844618]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000cb75093dd14d52c0a59421d8023e46407d7c9d2fd14d52c0b2bedc82003e4640ccaf8b47ce4d52c0f4ad6aa4003e46409c2bef4fce4d52c0e76f4221023e4640aedbfbafce4d52c0ffb1101d023e46402b5904b5ce4d52c0fec57df5023e4640cb75093dd14d52c0a59421d8023e4640",-73.2157838,44.48443196666667)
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
    # main block u -3..8.8, v -3.6..4.3 (front/east = +u); cross-gable front block
    blk(-3, 8.8, -3.6, 4.3, EAVE, TOTAL)
    blk(5.2, 8.8, -4.3, 4.3, EAVE, 9.9, roof="gable_v")  # cross-gable east
    front = ((8.8, -4.3), (8.8, 4.3))
    for h0, h1 in [(1.0, 3.0), (4.1, 6.1)]:
        W(front, ts(3), 1.15, h0, h1)
        W(((-3, 4.3), (8.8, 4.3)), ts(6), 1.05, h0, h1)
        W(((8.8, -3.6), (-3, -3.6)), ts(6), 1.05, h0, h1)
    s.win(front, 0.5, 1.4, 0.15, 2.9, "door")
    for k, h in enumerate((7.3, 8.2, 9.1)):              # scalloped slate bands, cross gable
        wdt = 3.4 - k*0.95
        s.box(8.72, 8.92, -wdt, wdt, h, h+0.3, mat="trim")
    porch_u(-3.6, 3.6, 8.8, 1, 0.35, 3.3, cols=4)       # front porch
    porch_u(-3.2, 3.2, -3, -1, 0.35, 3.3, cols=4)       # rear porch
    s.chimney(2.8, 0.3, 9.2, 10.9, w=0.6, mat="trim")    # centre ridge chimney, seated
    s.band(-3, 8.8, -3.6, 4.3, 0, 0.6, mat="accent", off=0.09)  # redstone foundation read
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 10.4m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
