#!/usr/bin/env python3
"""House at 44 Front Street (08000997), Burlington, Chittenden County, VT.
Evidence: Early 1860s/c.1892 House at 44 Front St, 1.5-story wood-frame vernacular Queen Anne, sidehall L-plan cross-gable roof, front/side porches turned posts/scrolled brackets, bay window, 1-story rear ell shed roof.
Match: Chosen 0deec674 score 90.0, dist 0.0m, area 128m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 14a0214b (31, 9m), 2c661170 (30, 10m).
Footprint problem: none; point-in footprint, ell merged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="08000997"; NAME='House at 44 Front Street'; GERS="0deec674-4568-4d79-9b33-67dc04bf10d9"
ANG=3; EAVE=4.6; TOTAL=8.2
WALL=[0.95, 0.94, 0.9]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="clapboard"
ANCHOR=(-73.22031534999999, 44.483008)
FOOTPRINTS=[{'gersId': '0deec674-4568-4d79-9b33-67dc04bf10d9', 'version': 1, 'outline': [[-73.2202253, 44.4829694], [-73.2202304, 44.4830521], [-73.2204054, 44.4830466], [-73.2204003, 44.4829639], [-73.2202253, 44.4829694]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000001d50db2b184e52c000fcf8f0d13d464071653f41184e52c0cfe1b5a6d43d46402837401f1b4e52c0d5b89278d43d4640d421dc091b4e52c006d3d5c2d13d46401d50db2b184e52c000fcf8f0d13d4640",-73.22031534999999,44.483008)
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
    # L-plan: main u -1..7, v -4.6..1.5 (front = +u); cross-gable wing; rear ell
    blk(-1, 7, -4.6, 1.5, EAVE, TOTAL)
    blk(-7, 0, -1, 3.7, 4.4, 7.6, roof="gable_v")
    blk(-7, -3, -4.6, -1, 3.5, 4.6, roof="shed_v")
    front = ((7, -4.6), (7, 1.5))
    W(front, [0.25, 0.75], 1.15, 1.0, 3.1)
    s.win(front, 0.5, 1.35, 0.15, 2.9, "door")
    s.win(front, 0.5, 0.9, 5.2, 6.8)                    # gable window
    W(((7, 1.5), (-1, 1.5)), ts(3), 1.1, 1.0, 3.4)
    W(((-1, -4.6), (7, -4.6)), ts(3), 1.1, 1.0, 3.4)
    W(((-7, 3.7), (0, 3.7)), ts(3), 1.1, 1.0, 3.4)
    W(((-7, -1), (-7, 3.7)), ts(2), 1.1, 1.0, 3.4)
    # bay window on the wing front, glazed three faces
    s.box(-4.6, -2.4, 3.7, 4.6, 0.4, 3.3, mat="wall")
    s.roof_hip(-4.8, -2.2, 3.6, 4.75, 3.3, 4.1, inset=0.55)
    W(((-4.6, 4.6), (-2.4, 4.6)), ts(2), 0.85, 0.9, 3.0)
    W(((-2.4, 4.6), (-2.4, 3.7)), [0.5], 0.65, 0.9, 3.0)
    porch_u(-4.6, 1.5, 7, 1, 0.35, 3.25, cols=4)        # front porch
    porch_v(-1, 5.5, -4.6, -1, 0.35, 3.25, cols=4)      # side porch
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 8.2m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
