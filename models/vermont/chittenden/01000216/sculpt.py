#!/usr/bin/env python3
"""Methodist Episcopal Church of Winooski (01000216), Winooski, Chittenden County, VT.
Evidence: 1918 vernacular neo-Gothic Methodist church, 3x4-bay 2-story wood frame, limestone foundation, teal-green clapboard/shingles, high-pitched slate gable-front roof, NE corner belfry pyramidal roof, 7-section Gothic stained-glass front window, paired Gothic side windows, recessed arched porticos.
Match: Chosen 91ad26d9 score 115.0, dist 0.0m, area 272m2, named 'Methodist Episcopal Church of Winooski'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Methodist Episcopal Church of Winooski'"]. Rejected neighbours: b9399b64 (27, 13m), 471744df (26, 14m).
Footprint problem: none; named point-in footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 90 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="01000216"; NAME='Methodist Episcopal Church of Winooski'; GERS="91ad26d9-6eee-4bf6-a377-bcfe371c0ae8"
ANG=90; EAVE=6.4; TOTAL=14.6
WALL=[0.13, 0.45, 0.43]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.2, 0.38, 0.55]; TEXTURE="clapboard"
ANCHOR=(-73.1874251, 44.49123635)
FOOTPRINTS=[{'gersId': '91ad26d9-6eee-4bf6-a377-bcfe371c0ae8', 'version': 2, 'outline': [[-73.1873366, 44.4913237], [-73.1875122, 44.4913244], [-73.1875136, 44.491149], [-73.187338, 44.4911483], [-73.1873366, 44.4913237]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000000196a652fd4b52c0f79febb1e33e464077a62b33004c52c009ddcab7e33e464089e30a39004c52c0473b6ef8dd3e464013d38558fd4b52c035fe8ef2dd3e46400196a652fd4b52c0f79febb1e33e4640",-73.1874251,44.49123635)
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
    # main gable-front church, footprint bounds u -9.7..9.7, v -7.0..7.0; front = +u end
    blk(-9.6, 9.6, -6.9, 6.9, EAVE, 11.2)
    s.band(-9.6, 9.6, -6.9, 6.9, EAVE-0.4, EAVE, mat="trim", off=0.12)
    # NE corner belfry tower, paired Gothic openings, teal pyramid cap
    tower(8.0, 5.3, 1.6, 12.2, 14.6, cap="pyramid", capmat="wall", kind="gothic")
    # 7-section Gothic stained-glass front window (tall light + 6 mullions)
    front = ((9.6, -6.9), (9.6, 6.9))
    s.win(front, 0.5, 2.7, 2.4, 7.6, "gothic")
    for k in range(-3, 4):
        if k: s.box(9.62, 9.78, k*0.38-0.045, k*0.38+0.045, 2.5, 6.9, mat="trim")
    # recessed arched porticos flanking the front window
    for vc in (-4.4, 3.2):
        s.win(front, (vc+6.9)/13.8, 1.7, 0.15, 3.4, "arch")
        porch_u(vc-1.5, vc+1.5, 9.6, 1, 0.35, 3.7, cols=2)
    # paired Gothic side windows, four bays per side, two levels read as tall lights
    for seg in [((-9.6, 6.9), (9.6, 6.9)), ((9.6, -6.9), (-9.6, -6.9))]:
        for t in ts(4):
            for dt in (-0.022, 0.022): s.win(seg, t+dt, 0.66, 1.2, 5.9, "gothic")
    W(((-9.6, 6.9), (-9.6, -6.9)), ts(3), 1.0, 1.4, 5.6, "gothic")
    s.steps(front, 0.18, w=2.2, top=0.35, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 14.6m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
