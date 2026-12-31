#!/usr/bin/env python3
"""Butler, Roswell, House (01001226), Essex, Chittenden County, VT.
Evidence: c.1822 Roswell Butler House, 2-story 5x2-bay brick Federal, side-gable standing-seam metal roof, interior end chimneys, modillion cornice, fanlight entry, c.1850 1.5-story brick rear ell, Queen Anne wraparound porch.
Match: Chosen 01ca75e5 score 35.9, dist 4.1m, area 276m2; evidence ['dist 4.1m']. Rejected neighbours: 514ce428 (21, 19m), 7bb5021c (14, 26m).
Footprint problem: matched score>=34, 4m; ell/porch inside outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 165 deg
(long axis of footprint), explicit block layout in build(). Explicit dimensions
from evidence. Stage-5 fix round applied after the independent stage-3 judge
(judge-chittenden-a.json, HELD); pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF="01001226"; NAME='Butler, Roswell, House'; GERS="01ca75e5-435a-4f8d-bffd-0987805693de"
ANG=165; EAVE=6.6; TOTAL=10.4
WALL=[0.58, 0.29, 0.21]; ROOF=[0.55, 0.57, 0.58]; ACCENT=[0.16, 0.22, 0.28]; TEXTURE="brick"
ANCHOR=(-73.08433566666666, 44.509549225)
FOOTPRINTS=[{'gersId': '01ca75e5-435a-4f8d-bffd-0987805693de', 'version': 1, 'outline': [[-73.0844851, 44.5095914], [-73.0844664, 44.509579], [-73.0845125, 44.5095437], [-73.0844375, 44.5094939], [-73.0843914, 44.5095292], [-73.0843298, 44.5094883], [-73.0842678, 44.5095358], [-73.0841886, 44.5094833], [-73.0841009, 44.5095504], [-73.0841803, 44.509603], [-73.0842562, 44.5095448], [-73.0844115, 44.5096479], [-73.0844851, 44.5095914]]}]
# explicit block coordinates in build() are in frame metres (u along ANG, v across)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000f45f3134684552c053a97e4a3a4146401867c2e5674552c03cdd79e2394146409be61da7684552c001b15bba3841464096438b6c674552c079019b183741464013c42fab664552c0b42db940384146400245d1a8654552c0ea18a1e936414640c746c5a4644552c013921678384146408cec9458634552c0d8adafbf364146401bc4bde8614552c0f5d48ff238414640ebddc435634552c0c478cdab3a4146400edf1d74644552c066ec95c33841464001fa7dff664552c0cf7c73243c414640f45f3134684552c053a97e4a3a414640",-73.08433566666666,44.509549225)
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
    # main block u -8..7, v -4..4 (front = -v side); rear ell behind (+v)
    blk(-8, 7, -4, 4, EAVE, 9.8)
    blk(-6, 3, 4, 9.5, 4.8, 7.2, roof="gable_v")        # 1.5-story rear ell
    s.band(-8, 7, -4, 4, EAVE-0.42, EAVE, mat="trim", off=0.13)  # modillion cornice band
    s.brackets(((-8, -4.15), (7, -4.15)), EAVE-0.05, n=16)
    front = ((7, -4), (-8, -4))
    for h0, h1 in [(1.0, 3.1), (4.1, 6.1)]:
        W(front, [0.1, 0.3, 0.7, 0.9], 1.2, h0, h1)
        if h0 > 2: s.win(front, 0.5, 1.2, h0, h1)
    s.win(front, 0.5, 1.5, 0.15, 2.9, "door")
    s.win(front, 0.5, 1.5, 3.0, 3.75, "disc")           # fanlight
    W(((-8, 4), (7, 4)), ts(4), 1.15, 1.1, 6.0)
    W(((7, -4), (7, 4)), ts(2), 1.15, 1.1, 6.0)
    W(((-8, 4), (-8, -4)), ts(2), 1.15, 1.1, 6.0)
    W(((-6, 9.5), (3, 9.5)), ts(3), 1.1, 1.0, 4.2)
    # Queen Anne wraparound porch: front + east side
    porch_v(-8, 7, -4, -1, 0.35, 3.35, cols=7)
    porch_u(-4, 2, 7, 1, 0.35, 3.35, cols=3)
    # interior end chimneys, brick, seated on ridge
    s.chimney(-6.3, 0, 8.2, 10.4, w=0.68, mat="wall")
    s.chimney(5.3, 0, 8.2, 10.4, w=0.68, mat="wall")
    s.steps(front, 0.5, w=2.4, top=0.35, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/total 10.4m incl. tower/cupola where present, from documented stories/roof form in Section 7 and the stage-5 fix; see README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
