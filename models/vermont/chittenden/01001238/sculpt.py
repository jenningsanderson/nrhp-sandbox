#!/usr/bin/env python3
"""Saltus Grocery Store (01001238), Burlington, Chittenden County, VT.
Evidence: 1897 Saltus Grocery Store, 2-story flat-roof wood-frame clapboard corner store, truncated triangular plan c.24x24x29ft, 3-bay sides, bracketed cornice, storefront windows/recessed entrance, 2-story rear addition.
Match: Chosen 336ca6d8 score 35.8, dist 29.2m, area 99m2, named 'Saltus Grocery Store'; evidence ["name-sim 1.00 'Saltus Grocery Store'"]. Rejected neighbours: 4dae9657 (34, 6m), 666ebcf3 (29, 11m).
Footprint problem: named footprint 29m from point (point in street); triangular plan approximated in rectangular frame bounds
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 101 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="01001238"; NAME='Saltus Grocery Store'; GERS="336ca6d8-8699-4d2c-aa65-fb467c0e1472"
ANG=101; EAVE=6.8; TOTAL=6.8
WALL=[0.92, 0.88, 0.78]; ROOF=[0.25, 0.25, 0.27]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="clapboard"
ANCHOR=(-73.20787922, 44.4881504)
FOOTPRINTS=[{'gersId': '336ca6d8-8699-4d2c-aa65-fb467c0e1472', 'version': 1, 'outline': [[-73.2078713, 44.4882078], [-73.2079457, 44.4881992], [-73.2079156, 44.4880901], [-73.2078706, 44.4880935], [-73.2077929, 44.4881614], [-73.2078713, 44.4882078]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000006000000bad16cc34d4d52c07853db977d3e464001367bfb4e4d52c078f7b64f7d3e464002953b7d4e4d52c02d8084bc793e464032337dc04d4d52c0f1f109d9793e4640d375977a4c4d52c0b515a0127c3e4640bad16cc34d4d52c07853db977d3e4640",-73.20787922,44.4881504)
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
    # truncated triangular corner-store plan = footprint outline in frame coords
    pts = [(-6.2, 4.1), (6.2, 4.1), (6.2, -0.5), (2.6, -6.6), (0.4, -6.9), (-3.4, -2.2), (-6.2, 0.8)]
    s.prism(pts, 0, EAVE, cap="roof")
    s.band(-6.2, 6.2, -6.9, 4.1, EAVE-0.45, EAVE, mat="trim", off=0.1)  # bracketed cornice band
    s.brackets(((-6.2, 4.25), (6.2, 4.25)), EAVE-0.05, n=12)
    s.brackets(((6.35, 4.1), (6.35, -0.5)), EAVE-0.05, n=5)
    blk(-5.5, 1.5, 4.1, 7.6, 6.0, 6.7, roof="flat")     # 2-story rear addition
    # storefront: display windows + transom + recessed entrance on the truncated corner
    corner = ((2.6, -6.6), (0.4, -6.9))
    s.win(corner, 0.5, 1.5, 0.15, 2.9, "door")
    for seg in [((6.2, -0.5), (2.6, -6.6)), ((0.4, -6.9), (-3.4, -2.2))]:
        W(seg, [0.28, 0.72], 1.9, 0.45, 3.1)
        W(seg, [0.28, 0.72], 1.9, 3.25, 3.75)           # transom lights
        W(seg, ts(3), 1.15, 4.3, 6.3)                   # upper 3-bay sides
    W(((-6.2, 4.1), (6.2, 4.1)), ts(3), 1.15, 4.3, 6.3)
    W(((6.2, 4.1), (6.2, -0.5)), ts(2), 1.15, 1.0, 6.3)
    s.steps(corner, 0.5, w=2.0, top=0.3, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 6.8m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
