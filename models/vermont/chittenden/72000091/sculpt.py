#!/usr/bin/env python3
"""Follett House (72000091), Burlington, Chittenden County, VT.
Evidence: 1810 Follett House, Greek Revival brick, basement + 2.5 stories, 5-bay west front, slate gable roof, gable dormers N/S, 4 interior end chimneys, large Ionic portico colonnade + balcony, central flat-roof cupola.
Match: Chosen 1cc22a92 score 90.0, dist 0.0m, area 304m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 41f4cf63 (16, 104m), 117a419a (11, 29m).
Footprint problem: none; point-in footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="72000091"; NAME='Follett House'; GERS="1cc22a92-023c-4566-b388-7a92a2a46604"
ANG=3; EAVE=7.6; TOTAL=12.9
WALL=[0.58, 0.29, 0.21]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="brick"
ANCHOR=(-73.21747375, 44.4766934)
FOOTPRINTS=[{'gersId': '1cc22a92-023c-4566-b388-7a92a2a46604', 'version': 1, 'outline': [[-73.2173361, 44.4766333], [-73.217344, 44.4767619], [-73.2176114, 44.4767534], [-73.2176035, 44.476625], [-73.2173361, 44.4766333]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000005f6facd5e84d52c0a0d7e951023d4640d6fecef6e84d52c04a3db088063d4640278f5d58ed4d52c0dfa06241063d4640b0ff3a37ed4d52c05eba490c023d46405f6facd5e84d52c0a0d7e951023d4640",-73.21747375,44.4766934)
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
    # main block u -7..10.5, v -7.2..7.2; documented west front = -u end, portico in front
    blk(-7, 10.5, -7.2, 7.2, EAVE, TOTAL)
    s.band(-7, 10.5, -7.2, 7.2, EAVE-0.45, EAVE, mat="trim", off=0.13)
    west = ((-7, 7.2), (-7, -7.2))
    for h0, h1 in [(2.8, 5.1), (5.8, 7.35)]:
        W(west, ts(5), 1.2, h0, h1)
        W(((-7, 7.2), (10.5, 7.2)), ts(5), 1.15, h0, h1)
        W(((10.5, -7.2), (-7, -7.2)), ts(5), 1.15, h0, h1)
    s.win(west, 0.5, 1.6, 0.4, 3.1, "door")
    # Ionic portico colonnade + balcony + pediment
    s.box(-10.6, -7, -5.2, 5.2, 0.1, 0.45, mat="trim")
    for i in range(6):
        s.column(-10.15, -5.0+i*2.0, 0.45, 7.5, r=0.26)
    s.box(-10.6, -7, -5.2, 5.2, 3.55, 3.85, mat="trim")  # balcony slab
    s.rail(((-10.45, -5.1), (-10.45, 5.1)), 3.85, 4.7, n=12)
    s.box(-10.75, -6.9, -5.45, 5.45, 7.5, 8.0, mat="trim")  # entablature
    s.roof_gable(-10.75, -6.9, -5.45, 5.45, 8.0, 10.1, axis="u")  # pediment
    # oblong central cupola, glazed, flat cap
    s.walls(-0.2, 3.4, -1.25, 1.25, TOTAL-0.5, 12.55, mat="wall")
    W(((-0.2, 1.25), (3.4, 1.25)), ts(3), 0.8, 11.35, 12.35)
    W(((3.4, -1.25), (-0.2, -1.25)), ts(3), 0.8, 11.35, 12.35)
    s.box(-0.45, 3.65, -1.5, 1.5, 12.55, 12.9, mat="roof")
    for uu in (-3.5, 1.5, 6.5):                          # enlarged gable dormers N/S
        s.dormer(uu, -6.4, "S", EAVE+0.1, w=1.35, h=1.7, depth=1.6)
        s.dormer(uu, 6.4, "N", EAVE+0.1, w=1.35, h=1.7, depth=1.6)
    for cu, cv in [(-4.5, -3.4), (-4.5, 3.4), (8.0, -3.4), (8.0, 3.4)]:  # 4 interior chimneys
        s.chimney(cu, cv, 9.8, 11.9, w=0.62, mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/total 12.9m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
