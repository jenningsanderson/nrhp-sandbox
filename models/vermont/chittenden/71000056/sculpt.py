#!/usr/bin/env python3
"""Ethan Allen Engine company No. 4 (71000056), Burlington, Chittenden County, VT.
Evidence: 1887 Ethan Allen Engine Company No.4, Richardsonian/19th-century commercial, red sandstone + brick, 3.5 floors + basement, 85ft hose tower open belfry, Church St front, segmental-arch openings, slate/metal roof.
Match: Chosen 893d8d6f score 115.0, dist 0.0m, area 288m2, named 'Ethan Allen Engine company No. 4'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Ethan Allen Engine company No. 4'"]. Rejected neighbours: 903df508 (34, 6m), 449cbfa8 (29, 11m).
Footprint problem: none; named point-in footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="71000056"; NAME='Ethan Allen Engine company No. 4'; GERS="893d8d6f-6d4e-46b0-bc75-51eb1fb7423f"
ANG=3; EAVE=11.6; TOTAL=26.0
WALL=[0.56, 0.3, 0.24]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="ashlar"
ANCHOR=(-73.212833375, 44.4766073)
FOOTPRINTS=[{'gersId': '893d8d6f-6d4e-46b0-bc75-51eb1fb7423f', 'version': 1, 'outline': [[-73.2130122, 44.4765565], [-73.2126487, 44.4765687], [-73.2126546, 44.476658], [-73.213018, 44.476646], [-73.2130122, 44.4765565]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000008929ecfda14d52c01e19abcdff3c46405d024b099c4d52c00c660234003d464003160a229c4d52c03ab01c21033d464066dd3f16a24d52c076e272bc023d46408929ecfda14d52c01e19abcdff3c4640",-73.212833375,44.4766073)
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
    # hip-roofed engine house u -14.5..14.5, v -5..5; front = +v; hose tower at +u end
    blk(-14.4, 14.4, -5.0, 5.0, EAVE, TOTAL, roof="hip")
    s.band(-14.4, 14.4, -5.0, 5.0, EAVE-0.5, EAVE, mat="trim", off=0.13)
    tower(11.2, 0, 2.1, 21.0, 26.0, cap="pyramid")       # 85 ft hose tower, open belfry
    front = ((-14.4, 5.0), (14.4, 5.0))
    s.win(front, 0.32, 3.6, 0.2, 5.4, "arch")            # apparatus opening
    for h0, h1 in [(6.2, 8.8), (9.4, 11.3)]:
        W(front, ts(6), 1.35, h0, h1, "arch")
    W(front, [0.08, 0.62, 0.82], 1.35, 1.2, 5.2, "arch")
    s.win(front, 0.5, 1.5, 0.15, 3.2, "door")
    for h0, h1 in [(1.2, 4.6), (5.6, 8.8), (9.4, 11.3)]:  # side elevations filled
        W(((14.4, -5.0), (-14.4, -5.0)), ts(7), 1.35, h0, h1, "arch")
        W(((-14.4, -5.0), (-14.4, 5.0)), ts(2), 1.3, h0, h1, "arch")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.6m/total 26.0m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
