#!/usr/bin/env python3
"""Fitzgerald, William, Block (12000293), Burlington, Chittenden County, VT.
Evidence: William Fitzgerald Block, 6x4-bay flat-roof 2-story wood-frame commercial/residential block, clapboard, parapet paired brackets/drop spindles, storefront SE corner with transom/display windows, brick north wall. Photos PDF not digitized.
Match: Chosen fc70eabb score 37.4, dist 2.6m, area 94m2; evidence ['dist 2.6m']. Rejected neighbours: 894d862f (36, 4m), 29b469b9 (31, 9m).
Footprint problem: matched score>=34 but footprint split into fc70+894d fragments; modelled front fragment mass, full block extends into adjacent fragment
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="12000293"; NAME='Fitzgerald, William, Block'; GERS="fc70eabb-b4df-48cd-b693-0eb3fb9835ce"
ANG=3; EAVE=7.0; TOTAL=7.8
WALL=[0.92, 0.88, 0.78]; ROOF=[0.25, 0.25, 0.27]; ACCENT=[0.45, 0.3, 0.26]; TEXTURE="clapboard"
ANCHOR=(-73.21745053333333, 44.48426213333334)
FOOTPRINTS=[{'gersId': 'fc70eabb-b4df-48cd-b693-0eb3fb9835ce', 'version': 1, 'outline': [[-73.2175505, 44.4842979], [-73.2175462, 44.4842322], [-73.217426, 44.4842362], [-73.217427, 44.4842506], [-73.2173751, 44.4842523], [-73.2173784, 44.4843036], [-73.2175505, 44.4842979]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000009faeee58ec4d52c0c0023d79fd3d46409f97e546ec4d52c0c7551b52fb3d464035d3bd4eea4d52c00845a973fb3d46401d91ef52ea4d52c0c10875ecfb3d4640be5d4079e94d52c0a3c1b7fafb3d4640d6b61787e94d52c0e3aa0da9fd3d46409faeee58ec4d52c0c0023d79fd3d4640",-73.21745053333333,44.48426213333334)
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
    # commercial block u -7.7..5.9, v -2.9..4.3; front/storefront = -v side, SE = +u end
    blk(-7.7, 5.9, -2.9, 4.3, EAVE, TOTAL, roof="flat")
    s.brackets(((5.9, -3.08), (-7.7, -3.08)), EAVE-0.05, n=16)  # parapet paired brackets
    for i in range(9):                                            # drop spindles
        u = -7.0 + i*1.55
        s.cyl(u, -3.12, 0.055, EAVE-0.85, EAVE-0.35, mat="trim", seg=6)
    s.box(-7.7, 5.9, 4.3, 4.52, 0, EAVE, mat="accent")            # brick north wall differentiated
    front = ((5.9, -2.9), (-7.7, -2.9))
    W(front, [0.1, 0.26], 2.3, 0.45, 3.2)                         # SE display windows
    W(front, [0.1, 0.26], 2.3, 3.35, 3.85)                       # transom band
    s.win(front, 0.42, 1.5, 0.15, 2.95, "door")                   # recessed entrance
    W(front, [0.62, 0.8, 0.94], 1.15, 0.9, 3.2)
    W(front, ts(6), 1.15, 4.4, 6.5)
    W(((5.9, 4.3), (5.9, -2.9)), ts(4), 1.1, 1.0, 6.5)
    W(((-7.7, -2.9), (-7.7, 4.3)), ts(4), 1.1, 1.0, 6.5)
    W(((-7.7, 4.52), (5.9, 4.52)), ts(5), 1.1, 4.4, 6.5)
    s.steps(front, 0.42, w=2.2, top=0.3, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/total 7.8m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
