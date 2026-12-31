#!/usr/bin/env python3
"""Mintzer House (07000498), Burlington, Chittenden County, VT.
Evidence: c.1898 Mintzer House, 2-story wood-frame pedimented gable-front duplex, slate gable roof, 3-part stained-glass front window, small rear wing + 2-story enclosed hip-roof rear porch, clapboard.
Match: Chosen ce3e345b score 36.4, dist 3.6m, area 77m2; evidence ['dist 3.6m']. Rejected neighbours: 56f39161 (28, 12m), 6a826590 (22, 18m).
Footprint problem: matched score>=34 in Intervale cluster, house-number order; rear porch/wing split into adjacent footprint, modelled front main block
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 149 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="07000498"; NAME='Mintzer House'; GERS="ce3e345b-01b7-40d0-82aa-c876271f4ecf"
ANG=149; EAVE=6.4; TOTAL=9.6
WALL=[0.95, 0.94, 0.9]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.3, 0.42, 0.5]; TEXTURE="clapboard"
ANCHOR=(-73.20994235, 44.489048499999996)
FOOTPRINTS=[{'gersId': 'ce3e345b-01b7-40d0-82aa-c876271f4ecf', 'version': 1, 'outline': [[-73.2099117, 44.4889959], [-73.2098628, 44.4890535], [-73.209973, 44.4891011], [-73.2100219, 44.4890435], [-73.2099117, 44.4889959]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000000fa37b316f4d52c06530eb6a973e464068a961646e4d52c0463f1a4e993e4640c1029832704d52c0047866dd9a3e464067fcb1ff704d52c0236937fa983e46400fa37b316f4d52c06530eb6a973e4640",-73.20994235,44.489048499999996)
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
    # main duplex u -2..5, v -3.6..3.6 (front = +u); enclosed rear porch/wing behind
    blk(-2, 5, -3.6, 3.6, EAVE, TOTAL)
    blk(-5.1, -2, -2.6, 2.6, 6.1, 7.9, roof="hip")      # 2-story enclosed hip rear porch/wing
    s.band(-2, 5, -3.6, 3.6, EAVE-0.4, EAVE, mat="trim", off=0.13)  # pediment/entablature band
    front = ((5, -3.6), (5, 3.6))
    for dt in (-0.09, 0, 0.09):                          # 3-part stained-glass front window
        s.win(front, 0.5+dt, 0.55, 6.9, 8.7, "arch")
    for h0, h1 in [(1.0, 3.0), (4.1, 6.1)]:
        W(front, [0.18, 0.5, 0.82], 1.15, h0, h1)
    s.win(front, 0.5, 1.4, 0.15, 2.9, "door")
    W(((-2, 3.6), (5, 3.6)), ts(3), 1.1, 1.0, 6.1)
    W(((5, -3.6), (-2, -3.6)), ts(3), 1.1, 1.0, 6.1)
    for h0, h1 in [(1.0, 2.9), (3.9, 5.8)]:              # enclosed porch glazing, both levels
        W(((-5.1, 2.6), (-5.1, -2.6)), ts(2), 1.2, h0, h1)
        W(((-5.1, 2.6), (-2, 2.6)), ts(2), 1.1, h0, h1)
    porch_u(-2.6, 2.6, 5, 1, 0.35, 3.3, cols=3, hip=True)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 9.6m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
