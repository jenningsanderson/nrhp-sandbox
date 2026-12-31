#!/usr/bin/env python3
"""Shedd, Josiah and Lydia, Farmstead (05000188), Peacham, Caledonia County, VT.
Evidence: 2.5-story Greek Revival Georgian-plan main block c.1838, 5x3 bays, c.38.5x28.5ft, with concurrent 1.5-story gable wing c.52ft long extending west, set back 4ft (Section 7).
Evidence: Weatherboard, asphalt-panel gable roofs, granite foundation, pedimented front doorway with full-length sidelights, 6/6 sash, two main-block chimneys plus large wing chimney.
Evidence: Wing porch c.27.5ft with granite slab floor and turned posts; dormer on wing roof. Farmstead also has two bank barns/springhouse/corncrib (separate footprints, not modelled).
Match: reassigned-confident within NRHP polygon: chosen 0f1bd55e is 28.9x8.6m, matching documented main block + 52ft wing total length; the two squarer polygon footprints are the bank barns. Chosen 0f1bd55e-f858-4fdb-9c4c-bc28527bf615 score 30.0 dist 348.3m.
Footprint problem: complex farmstead: house+wing modelled; barns/springhouse/corncrib are separate footprints and not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 8.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="05000188"; NAME='Shedd, Josiah and Lydia, Farmstead'; GERS="0f1bd55e-f858-4fdb-9c4c-bc28527bf615"
ANG=8.2; EAVE=6.6; TOTAL=9.8
WALL=[0.96, 0.95, 0.92]; ROOF=[0.4, 0.38, 0.36]; ACCENT=[0.18, 0.26, 0.2]; TEXTURE="clapboard"
ANCHOR=(-72.17666876285715, 44.343727099999995)
FOOTPRINTS=[
 {'gersId': '0f1bd55e-f858-4fdb-9c4c-bc28527bf615', 'version': 1, 'outline': [[-72.1768081, 44.343664], [-72.1767783, 44.3436671], [-72.176771, 44.3436678], [-72.1767256, 44.3436725], [-72.17672, 44.3436731], [-72.1766729, 44.3436779], [-72.176669, 44.3436783], [-72.1764491, 44.343701], [-72.176453, 44.3437209], [-72.1764544, 44.3437282], [-72.1764603, 44.3437587], [-72.1764617, 44.3437657], [-72.1764641, 44.343778], [-72.1764842, 44.3437759], [-72.1764928, 44.343775], [-72.1765369, 44.3437705], [-72.1765438, 44.3437698], [-72.1765896, 44.3437651], [-72.1765948, 44.3437645], [-72.1766348, 44.3437604], [-72.1766458, 44.3437593], [-72.1766875, 44.343755], [-72.1766968, 44.343754], [-72.1767402, 44.3437495], [-72.1767478, 44.3437488], [-72.1767929, 44.3437441], [-72.1767988, 44.3437435], [-72.176823, 44.343741], [-72.1768231, 44.343741], [-72.176823, 44.3437407], [-72.1768194, 44.343722], [-72.1768157, 44.3437031], [-72.176811, 44.3436787], [-72.1768089, 44.3436679], [-72.1768084, 44.3436655], [-72.1768081, 44.343664]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000024000000bfcaebd2500b52c00168942efd2b46401e49ee55500b52c0079b9548fd2b464066f84f37500b52c019d8744efd2b46406c17e4784f0b52c06c04e275fd2b4640252367614f0b52c0e981ea7afd2b4640bae5d99b4e0b52c0d26d2ea3fd2b4640e44d7e8b4e0b52c0256c89a6fd2b4640277a2af14a0b52c01f4df564fe2b4640fd1186014b0b52c0d139e40bff2b46400f4f65074b0b52c042db2049ff2b4640b66224204b0b52c0951bfb48002c4640c89f03264b0b52c0477eb383002c4640c29a14304b0b52c0ca8ae1ea002c4640b0d062844b0b52c094d343d9002c4640b0fe74a84b0b52c05917b7d1002c464062026d614c0b52c02f6af7ab002c4640f1d35d7e4c0b52c01d2d18a6002c46401434773e4d0b52c0ca00ab7e002c464032a946544d0b52c04d83a279002c464079550cfc4d0b52c077d43d57002c4640737e2f2a4e0b52c01299034e002c46402b8716d94e0b52c0126bf129002c4640b45318004f0b52c041ef8d21002c4640ddb820b64f0b52c01842cefbff2b4640f52801d64f0b52c00605eff5ff2b46408fea2a93500b52c0b3d881ceff2b464036fee9ab500b52c0365b79c9ff2b46408f8b6a11510b52c0ada580b4ff2b464059ebd511510b52c0ada580b4ff2b46408f8b6a11510b52c0ee66fcb1ff2b464018135102510b52c036751e15ff2b4640d73accf2500b52c054049376fe2b4640ada415df500b52c0786ae4a9fd2b464012c946d6500b52c0ae974b4ffd2b46401eea2dd4500b52c0baa1293bfd2b4640bfcaebd2500b52c00168942efd2b4640",-72.17666876285715,44.343727099999995)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def SH(seg,ts,w,h0,h1,mat="accent"):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5; d=(w/2+0.24)/L
        for t in ts:
            P(seg,t-d,0.42,h0,h1,mat=mat,off=0.09); P(seg,t+d,0.42,h0,h1,mat=mat,off=0.09)
    def P3(p):
        q=s.T(p[0],p[1]); return [q[0],p[2],-q[1]]
    def TRI(pts,mat="trim"): s.B.g.triangle(mat,*[P3(p) for p in pts])
    def QUAD(pts,mat="roof"): s.B.g.quad(mat,*[P3(p) for p in pts])
    # stage-5: granite-floor wing porch, pedimented doorway+sidelights, shutters, varied wing fenestration
    s.walls(5.0,16.9,-5.3,3.3,0,6.6); s.roof_gable(5.0,16.9,-5.3,3.3,6.6,9.8,axis='u')
    s.walls(-12.0,5.0,-4.1,3.3,0,4.6); s.roof_gable(-12.0,5.0,-4.1,3.3,4.6,7.4,axis='u')
    front=((5.0,-5.3),(16.9,-5.3)); rear=((16.9,3.3),(5.0,3.3))
    W(front,[0.1,0.3,0.7,0.9],0.95,1.0,2.9,mat='roof'); SH(front,[0.1,0.3,0.7,0.9],0.95,1.0,2.9)
    W(front,[0.1,0.3,0.5,0.7,0.9],0.95,4.1,6.1,mat='roof'); SH(front,[0.1,0.3,0.5,0.7,0.9],0.95,4.1,6.1)
    W(rear,[0.1,0.3,0.5,0.7,0.9],0.95,1.0,2.9,mat='roof'); W(rear,[0.1,0.3,0.5,0.7,0.9],0.95,4.1,6.1,mat='roof')
    for seg in [((16.9,-5.3),(16.9,3.3)),((5.0,3.3),(5.0,-5.3))]:
        W(seg,[0.25,0.75],0.95,1.0,2.9,mat='roof'); W(seg,[0.25,0.75],0.95,4.1,6.1,mat='roof')
        SH(seg,[0.25,0.75],0.95,4.1,6.1)
    # pedimented doorway, full-length sidelights
    s.win(front,0.5,1.15,0.2,2.9,'door')
    for t in (0.415,0.585): s.win(front,t,0.42,0.35,2.9)
    for u in (9.55,12.35):
        s.box(u-0.17,u+0.17,-5.62,-5.28,0,3.35,mat='trim')
        P(front,(u-5.0)/11.9,0.09,0.3,3.1,mat='accent',off=0.13)
    s.box(9.3,12.6,-5.75,-5.25,3.35,3.62,mat='trim')
    TRI([(9.3,-5.72,3.62),(12.6,-5.72,3.62),(10.95,-5.72,4.35)],mat='trim')
    QUAD([(9.3,-5.72,3.62),(10.95,-5.72,4.35),(10.95,-5.2,4.35),(9.3,-5.2,3.62)],mat='roof')
    QUAD([(12.6,-5.72,3.62),(12.6,-5.2,3.62),(10.95,-5.2,4.35),(10.95,-5.72,4.35)],mat='roof')
    s.steps(front,0.5,w=2.0,top=0.45,n=3)
    # wing: varied fenestration (porch front, plainer rear, 2-window end)
    wf=((-12.0,-4.1),(5.0,-4.1)); wr=((5.0,3.3),(-12.0,3.3))
    W(wf,[0.12,0.88],0.95,1.0,2.8,mat='roof'); s.win(wf,0.5,1.1,0.2,2.75,'door')
    W(wf,[0.3,0.7],0.95,1.0,2.8,mat='roof'); SH(wf,[0.3,0.7],0.95,1.0,2.8)
    W(wr,[0.14,0.38,0.62,0.86],0.95,1.0,2.8,mat='roof')
    W(((-12.0,3.3),(-12.0,-4.1)),[0.28,0.72],0.95,1.0,2.8,mat='roof')
    # wing porch: granite slab, turned posts, rail, shed roof
    s.box(-8.6,0.1,-5.85,-4.05,0,0.32,mat='roof')
    s.roof_shed_v(-8.7,0.2,-6.0,-4.0,2.95,3.5)
    s.box(-8.7,0.2,-6.0,-5.72,2.62,2.98,mat='trim')
    for u in (-8.3,-6.15,-4.0,-1.85,0.0):
        s.column(u,-5.62,0.32,2.62,r=0.12)
        s.box(u-0.2,u+0.2,-5.82,-5.42,2.2,2.42,mat='trim'); s.box(u-0.19,u+0.19,-5.81,-5.43,0.55,0.78,mat='trim')
    s.rail(((-8.5,-5.75),(-0.1,-5.75)),0.36,1.2,n=15)
    s.steps(wf,0.5,w=1.9,top=0.38,n=2)
    # wide shed dormer on wing roof
    s.walls(-5.3,-1.7,-3.9,-2.2,4.85,6.0,sides='EWS')
    QUAD([(-5.45,-4.1,6.1),(-1.55,-4.1,6.1),(-1.55,-2.1,6.65),(-5.45,-2.1,6.65)],mat='roof')
    W(((-5.3,-3.9),(-1.7,-3.9)),[0.22,0.5,0.78],0.7,5.05,5.85,mat='roof')
    for u in (8.0,14.0): s.chimney(u,-1.0,8.8,10.6,w=0.8,mat='roof')
    s.chimney(-9.0,-0.4,6.4,8.3,w=0.95,mat='roof')
    s.band(5.0,16.9,-5.3,3.3,6.2,6.6,mat='trim',off=0.09)
    s.band(-12.0,5.0,-4.1,3.3,4.28,4.6,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/ridge 9.8m main block (2.5 stories); Overture height 10.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
