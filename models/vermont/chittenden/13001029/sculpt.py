#!/usr/bin/env python3
"""Duplex at 73-75 Sherman Street (13001029), Burlington, Chittenden County, VT.
Evidence: Duplex 73-75 Sherman St, 2.5-story 4x5-bay gable-front Colonial Revival wood frame, clapboard, slate roof scalloped bands, twin ridge chimneys, 2-story 3-bay front porch Doric columns, bay windows. Photos PDF not digitized.
Match: Chosen 78edaf98 score 90.0, dist 0.0m, area 205m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: d4939bb9 (33, 7m), 347217ff (30, 10m).
Footprint problem: none; point-in footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 1 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="13001029"; NAME='Duplex at 73-75 Sherman Street'; GERS="78edaf98-6e9d-4a1e-bafd-558ac1e64353"
ANG=1; EAVE=7.0; TOTAL=11.0
WALL=[0.95, 0.94, 0.9]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="clapboard"
ANCHOR=(-73.2181459, 44.483738349999996)
FOOTPRINTS=[{'gersId': '78edaf98-6e9d-4a1e-bafd-558ac1e64353', 'version': 1, 'outline': [[-73.2180458, 44.4836807], [-73.2180481, 44.483798], [-73.218246, 44.483796], [-73.2182437, 44.4836787], [-73.2180458, 44.4836807]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ee015f76f44d52c06b1aca3fe93d46401e9d0480f44d52c063efc517ed3d4640e61e12bef74d52c0c2f7fe06ed3d4640b7836cb4f74d52c0ca22032fe93d4640ee015f76f44d52c06b1aca3fe93d4640",-73.2181459,44.483738349999996)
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
    # duplex u -7.9..5.5, v -6.5..6.5 (front = +u); porch in front of the gable
    blk(-7.9, 5.5, -6.5, 6.5, EAVE, TOTAL)
    front = ((5.5, -6.5), (5.5, 6.5))
    for h0, h1 in [(1.0, 3.1), (4.1, 6.3)]:
        W(front, [0.14, 0.38, 0.62, 0.86], 1.15, h0, h1)
        W(((-7.9, 6.5), (5.5, 6.5)), ts(5), 1.1, h0, h1)
        W(((5.5, -6.5), (-7.9, -6.5)), ts(5), 1.1, h0, h1)
    s.win(front, 0.26, 1.4, 0.15, 2.9, "door")
    s.win(front, 0.74, 1.4, 0.15, 2.9, "door")
    for k, h in enumerate((7.5, 8.5, 9.5)):              # scalloped slate bands, front gable
        wdt = 4.9 - k*1.3
        s.box(5.42, 5.62, -wdt, wdt, h, h+0.32, mat="trim")
    porch_u(-5.2, 5.2, 5.5, 1, 0.35, 3.45, cols=4)      # 2-story Doric porch, both levels
    porch_u(-5.2, 5.2, 5.5, 1, 3.75, 6.75, cols=4)
    for sgn in (1, -1):                                  # bay windows both sides
        va, vb = (6.5, 7.4) if sgn > 0 else (-7.4, -6.5)
        s.box(-2.2, 0.6, va, vb, 0.4, 3.4, mat="wall")
        s.roof_hip(-2.4, 0.8, va-0.12, vb+0.12, 3.4, 4.25, inset=0.55)
        W(((-2.2, vb if sgn > 0 else va), (0.6, vb if sgn > 0 else va)), ts(2), 0.95, 0.9, 3.1)
    s.chimney(-4.5, 0, 9.6, 11.3, w=0.6, mat="trim")     # twin ridge chimneys, equal/seated
    s.chimney(2.0, 0, 9.6, 11.3, w=0.6, mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/total 11.0m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
