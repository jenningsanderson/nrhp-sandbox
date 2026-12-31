#!/usr/bin/env python3
"""Burlington Traction Company (04001133), Burlington, Chittenden County, VT.
Evidence: Burlington Traction Co. Upper Car Barn, 1-story flat-roof brick trolley/bus barn, main block c.132x100ft 4 garage bays, corbeled cornice/brick piers, segmental-arch 6/6 windows, c.1905/1910 rear additions; Lower Car Barn separate.
Match: Chosen 1882e56b score 0.0, dist 0.0m, area 1257m2; evidence ['reassigned by exact dimensions: NRHP point offset, candidates 170m+ south are neighbours; chosen 1257m2 footprint = 132x100ft main block, additions merged/separate']. Rejected neighbours: ab5227c5 (0, 270m), 51457485 (0, 216m), 6af2e836 (0, 173m).
Footprint problem: reassigned by exact dimensions: NRHP point offset, candidates 170m+ south are neighbours; chosen 1257m2 footprint = 132x100ft main block, additions merged/separate
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 175 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="04001133"; NAME='Burlington Traction Company'; GERS="1882e56b-a3a2-4cee-94e1-d27b591f37fc"
ANG=175; EAVE=5.8; TOTAL=6.6
WALL=[0.58, 0.29, 0.21]; ROOF=[0.25, 0.25, 0.27]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="brick"
ANCHOR=(-73.206018675, 44.49083)
FOOTPRINTS=[{'gersId': '1882e56b-a3a2-4cee-94e1-d27b591f37fc', 'version': 1, 'outline': [[-73.2064365, 44.490767], [-73.2056204, 44.49072], [-73.2056004, 44.490893], [-73.2064174, 44.49094], [-73.2064365, 44.490767]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000d80c7041364d52c05f7afb73d13e4640fd5877e2284d52c01fbfb7e9cf3e4640d982948e284d52c0ec6af294d53e4640d39453f1354d52c02d26361fd73e4640d80c7041364d52c05f7afb73d13e4640",-73.206018675,44.49083)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    s.B.c = s.T(-12, 0)  # outward-normal centre = main block (offset in merged outline)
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
    # main block u -32..8 (c.132 ft), additions u 8..32 lower; front = -v side
    blk(-32, 8, -9.7, 9.7, EAVE, TOTAL, roof="flat")
    blk(8, 32, -8.5, 8.5, 4.8, 5.5, roof="flat")
    s.band(-32, 8, -9.7, 9.7, EAVE-0.85, EAVE-0.55, mat="wall", off=0.14)  # corbeled cornice
    front = ((8, -9.7), (-32, -9.7))
    W(front, [0.14, 0.38, 0.62, 0.86], 3.4, 0.2, 4.7, "arch")   # four garage bays
    for i in range(5):                                            # brick piers
        u = -32 + i*10.0
        s.box(u-0.45, u+0.45, -10.25, -9.6, 0, EAVE, mat="wall")
    W(((-32, 9.7), (8, 9.7)), ts(8), 1.5, 1.0, 5.0, "arch")     # segmental-arch windows
    W(((-32, 9.7), (-32, -9.7)), ts(3), 1.5, 1.0, 5.0, "arch")
    W(((32, -8.5), (8, -8.5)), ts(4), 1.4, 1.0, 4.2, "arch")    # additions differentiated
    W(((8, 8.5), (32, 8.5)), ts(4), 1.4, 1.0, 4.2, "arch")
    W(((32, 8.5), (32, -8.5)), ts(2), 1.4, 1.0, 4.2, "arch")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8m/total 6.6m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
