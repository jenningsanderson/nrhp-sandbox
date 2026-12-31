#!/usr/bin/env python3
"""Moran Municipal Generation Station (10001041), Burlington, Chittenden County, VT.
Evidence: 1954 Moran Municipal Generating Station, stepped rectangular flat-roof red-brick industrial units rising S to N, common bond soldier-course copings, steel-sash window banks, SW entrance pavilion, chrome lettering (plain band), steel boiler/conveyor frame north. Photos PDF not digitized.
Match: Chosen f8dc23a2 score 0.0, dist 0.0m, area 1550m2, named 'Moran Frame'; evidence ["reassigned named 'Moran Frame' footprint; top candidate is O'Brien Water Treatment Facility rejected; frame/plant mass merged, sluiceways not modelled"]. Rejected neighbours: 7956eb80 (26, 14m), 928a543a (9, 31m), bacb4024 (6, 34m).
Footprint problem: reassigned named 'Moran Frame' footprint; top candidate is O'Brien Water Treatment Facility rejected; frame/plant mass merged, sluiceways not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 8 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="10001041"; NAME='Moran Municipal Generation Station'; GERS="f8dc23a2-98d3-4f62-8d83-c374125b9f93"
ANG=8; EAVE=11.5; TOTAL=15.4
WALL=[0.58, 0.29, 0.21]; ROOF=[0.25, 0.25, 0.27]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="brick"
ANCHOR=(-73.22413915555555, 44.48214877777778)
FOOTPRINTS=[{'gersId': 'f8dc23a2-98d3-4f62-8d83-c374125b9f93', 'version': 2, 'outline': [[-73.2243618, 44.4819977], [-73.2243496, 44.4819373], [-73.2238108, 44.4819925], [-73.2238566, 44.4822201], [-73.2238961, 44.482216], [-73.2239192, 44.4823307], [-73.224341, 44.4822875], [-73.2243199, 44.4821826], [-73.2243974, 44.4821746], [-73.2243618, 44.4819977]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000a000000305e98f15b4e52c0a51fc319b23d4640b9b76cbe5b4e52c07c1c171fb03d4640769f88ea524e52c0693524eeb13d46409affa1aa534e52c0a77c6363b93d4640edcc4e50544e52c0d1cdfe40b93d4640933c32b1544e52c0ab2d2b03bd3d4640b9895a9a5b4e52c082e2c798bb3d4640e395da415b4e52c0a2d9d028b83d4640ad93e9865c4e52c01ffbb4e5b73d4640305e98f15b4e52c0a51fc319b23d4640",-73.22413915555555,44.48214877777778)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(2, -7)  # outward-normal centre = main block (offset in merged outline)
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
    # stepped units rising -v (south) to +v (north) in bounds u -19.9..23.4, v -20.8..17.5
    blk(-18, 22, -20.5, -7, 7.0, 7.8, roof="flat")
    blk(-18, 22, -7, 6, 9.5, 10.3, roof="flat")
    blk(-13, 20, 6, 17.2, EAVE, TOTAL-2.8, roof="flat")
    for (a, b, c, d, h) in [(-18, 22, -20.5, -7, 7.0), (-18, 22, -7, 6, 9.5), (-13, 20, 6, 17.2, EAVE)]:
        s.band(a, b, c, d, h-0.95, h-0.62, mat="wall", off=0.14)   # soldier-course coping
    blk(-19.5, -13, -21.5, -15, 5.0, 5.7, roof="flat")  # SW entrance pavilion
    s.win(((-13, -21.5), (-19.5, -21.5)), 0.5, 1.8, 0.15, 3.2, "door")
    s.box(-10, 14, -20.75, -20.45, 5.9, 6.55, mat="trim")          # lettering band (plain)
    # steel-sash window banks, wide and regular
    W(((22, -20.5), (-18, -20.5)), ts(8), 2.6, 1.4, 5.6)
    W(((22, -7), (-18, -7)), ts(8), 2.6, 7.6, 9.2)      # step face
    W(((20, 6), (-13, 6)), ts(7), 2.6, 10.2, 11.3)
    W(((-18, -20.5), (-18, 6)), ts(6), 2.4, 1.4, 8.8)
    W(((22, 6), (22, -20.5)), ts(6), 2.4, 1.4, 8.8)
    W(((-13, 17.2), (20, 17.2)), ts(7), 2.6, 1.6, 10.8)
    # steel boiler/conveyor frame at the north end
    for u in (-8, -2, 4, 10, 16):
        s.column(u, 16.4, TOTAL-2.8, TOTAL, r=0.16, mat="accent")
        s.column(u, 12.5, TOTAL-2.8, TOTAL-0.8, r=0.16, mat="accent")
    s.box(-9, 17, 16.25, 16.55, TOTAL-0.35, TOTAL, mat="accent")
    s.box(-9, 17, 12.35, 12.65, TOTAL-1.15, TOTAL-0.8, mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.5m/total 15.4m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
