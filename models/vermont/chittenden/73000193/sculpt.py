#!/usr/bin/env python3
"""Grassemount (73000193), Burlington, Chittenden County, VT.
Evidence: Grassemount, 2-story brick painted pink, white trim, 52x44ft main block, low hip roof balustrade, oblong cupola center, 5-bay north front, Ionic pilasters, Doric portico + side porches, louvered shutters, 2-story brick rear service wing.
Match: Chosen adc57e37 score 23.9, dist 101.3m, area 547m2, named 'Grasse Mount'; evidence ["name-sim 0.96 'Grasse Mount'"]. Rejected neighbours: 598b5193 (25, 15m), 34d1dbc4 (10, 30m).
Footprint problem: reassigned named 'Grasse Mount' 101m from offset point; top candidate 396 Main rejected; service wing merged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 69 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="73000193"; NAME='Grassemount'; GERS="adc57e37-fb63-4700-a81d-a07728bbf9e3"
ANG=69; EAVE=7.4; TOTAL=12.1
WALL=[0.8, 0.58, 0.52]; ROOF=[0.72, 0.72, 0.7]; ACCENT=[0.2, 0.26, 0.24]; TEXTURE="brick"
ANCHOR=(-73.20302679666666, 44.475661116666664)
FOOTPRINTS=[{'gersId': 'adc57e37-fb63-4700-a81d-a07728bbf9e3', 'version': 1, 'outline': [[-73.2031005, 44.475764], [-73.2031319, 44.4757638], [-73.2031301, 44.475645], [-73.2031345, 44.4756449], [-73.2031341, 44.4756172], [-73.203197, 44.4756167], [-73.203223, 44.475598], [-73.2032226, 44.475572], [-73.203196, 44.4755529], [-73.2031331, 44.4755533], [-73.2031327, 44.4755254], [-73.2030142, 44.4755263], [-73.2030142, 44.4755293], [-73.2029919, 44.4755294], [-73.2029925, 44.4755693], [-73.2029423, 44.4755697], [-73.2029432, 44.475625], [-73.2028926, 44.4756254], [-73.2028932, 44.475667], [-73.2028888, 44.475667], [-73.2028895, 44.4757108], [-73.2028739, 44.4757109], [-73.2028744, 44.475745], [-73.20289, 44.4757448], [-73.2028907, 44.4757899], [-73.2029666, 44.4757893], [-73.2029668, 44.4758023], [-73.2030215, 44.4758018], [-73.2030213, 44.4757889], [-73.2031008, 44.4757882], [-73.2031005, 44.475764]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001f00000048533d99ff4c52c09c4eb2d5e53c46408fd1f01c004d52c073cf04d4e53c464053156415004d52c0c2c073efe13c46401e8cd827004d52c02d019deee13c4640f40c2b26004d52c022b53f06e13c46404d69fd2d014d52c03af70d02e13c4640e1b20a9b014d52c081053065e03c4640b8335d99014d52c05872158bdf3c464065abcb29014d52c04c82dceade3c46400c4ff921004d52c0a08037eede3c4640e2cf4b20004d52c06bb52c04de3c4640e967452ffe4c52c0a671b90bde3c4640e967452ffe4c52c017e5e324de3c464096f6bcd1fd4c52c0aca4ba25de3c4640543541d4fd4c52c0a53d6f74df3c4640675eb301fd4c52c0f93bca77df3c464085bc7905fd4c52c07b14ae47e13c46406d663e31fc4c52c0ce12094be13c46402ca5c233fc4c52c0aa6400a8e23c4640612e4e21fc4c52c0aa6400a8e23c4640eacc3d24fc4c52c0502d6c17e43c4640916dcfe2fb4c52c0e5ec4218e43c4640854ce8e4fb4c52c0261e5036e53c4640deab5626fc4c52c0fc9ea234e53c4640674a4629fc4c52c03122f6aee63c46408a4b9f67fd4c52c0b4a4eda9e63c46401f0b7668fd4c52c048eefa16e73c4640a2b8e34dfe4c52c06030c912e73c46400df90c4dfe4c52c060a692a6e63c4640a7727f9aff4c52c04e69b3a0e63c464048533d99ff4c52c09c4eb2d5e53c4640",-73.20302679666666,44.475661116666664)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(0, 2.7)  # outward-normal centre = main block (offset in merged outline)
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
    # main block 52x44 ft = 15.8x13.4 m, u -7.9..7.9, v -4..9.4 (north front = +v)
    blk(-7.9, 7.9, -4, 9.4, EAVE, TOTAL, roof="hip")
    blk(-6, 6, -11.2, -4, 6.4, 8.8, roof="hip")          # rear service wing differentiated
    s.band(-7.9, 7.9, -4, 9.4, EAVE-0.45, EAVE, mat="trim", off=0.13)
    front = ((-7.9, 9.4), (7.9, 9.4))
    for h0, h1 in [(1.0, 3.3), (4.4, 6.9)]:
        W(front, ts(5), 1.2, h0, h1)
        W(((7.9, -4), (-7.9, -4)), ts(5), 1.15, h0, h1)
        W(((7.9, 9.4), (7.9, -4)), ts(3), 1.15, h0, h1)
        W(((-7.9, -4), (-7.9, 9.4)), ts(3), 1.15, h0, h1)
        for t in ts(5):                                   # louvered shutters flanking front sash
            u = -7.9 + t*15.8
            s.box(u-1.02, u-0.68, 9.42, 9.58, h0, h1, mat="accent")
            s.box(u+0.68, u+1.02, 9.42, 9.58, h0, h1, mat="accent")
    for i in range(6):                                    # Ionic pilasters, north front
        u = -7.9 + i*3.16
        s.box(u-0.24, u+0.24, 9.4, 9.72, 0.55, EAVE-0.45, mat="trim")
    s.win(front, 0.5, 1.6, 0.15, 3.1, "door")
    porch_v(-3.6, 3.6, 9.4, 1, 0.35, 3.9, cols=4)        # Doric portico
    s.roof_gable(-3.85, 3.85, 9.3, 11.65, 4.2, 5.6, axis="v")
    porch_u(-2.5, 5.5, 7.9, 1, 0.35, 3.4, cols=4)        # side porches
    porch_u(-2.5, 5.5, -7.9, -1, 0.35, 3.4, cols=4)
    # oblong central cupola, glazed, hip cap
    s.walls(-2.1, 2.1, 1.5, 3.9, TOTAL-0.5, 11.3, mat="wall")
    W(((-2.1, 3.9), (2.1, 3.9)), ts(3), 0.85, 10.15, 11.05)
    W(((2.1, 1.5), (-2.1, 1.5)), ts(3), 0.85, 10.15, 11.05)
    s.roof_hip(-2.4, 2.4, 1.2, 4.2, 11.3, 12.1, inset=1.05)
    s.rail(((-7.7, 9.25), (7.7, 9.25)), EAVE, EAVE+0.7, n=16)   # roof balustrade
    s.rail(((7.75, 9.25), (7.75, -3.8)), EAVE, EAVE+0.7, n=14)
    s.rail(((-7.75, -3.8), (-7.75, 9.25)), EAVE, EAVE+0.7, n=14)
    W(((-6, -11.2), (6, -11.2)), ts(4), 1.1, 1.0, 5.9)
    s.chimney(-5.2, 2.7, 8.8, 10.5, w=0.62, mat="wall")
    s.chimney(5.2, 2.7, 8.8, 10.5, w=0.62, mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/total 12.1m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
