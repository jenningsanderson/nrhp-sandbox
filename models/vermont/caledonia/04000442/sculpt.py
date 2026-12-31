#!/usr/bin/env python3
"""Darling, J.R., Store (04000442), Groton, Caledonia County, VT.
Evidence: Large 2-story gable-front L-plan mixed-use store (c.1895), 3x4-bay main block, 1-story entrance ell mid-east facade, large 2-story rear ell extending east, 1-story garage addition at east end (Section 7).
Evidence: White clapboards, standing-seam metal roof, granite/concrete foundation, 2/2 sash, moulded cornices/cornice returns and string course; three chimneys.
Evidence: c.1914 storefront: plate-glass windows flanking recessed door, hip-roofed 2nd-story porch above with turned posts. Photos 1-2 show store front and rear ell.
Match: reassigned-confident: named footprint 'J. R. Darling Store' 9d59d149; NRHP point is 201.5m north of it (point error), L-plan and name converge. Chosen 9d59d149-e318-449f-9ff5-09c2c7c3736e score 19.1 dist 201.5m.
Footprint problem: none for chosen footprint; NRHP locator point erroneous, anchor is footprint vertex-mean
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -21.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="04000442"; NAME='Darling, J.R., Store'; GERS="9d59d149-e318-449f-9ff5-09c2c7c3736e"
ANG=-21.6; EAVE=6.8; TOTAL=8.9
WALL=[0.96, 0.95, 0.92]; ROOF=[0.52, 0.54, 0.55]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.19470668333334, 44.210586750000004)
FOOTPRINTS=[
 {'gersId': '9d59d149-e318-449f-9ff5-09c2c7c3736e', 'version': 3, 'outline': [[-72.1948083, 44.2107167], [-72.1949144, 44.2105257], [-72.194821, 44.2104991], [-72.194754, 44.2106197], [-72.1944907, 44.2105445], [-72.1944517, 44.2106148], [-72.1948083, 44.2107167]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000525f3bbd770c52c04b9ccbc3f81a46403f613f7a790c52c0d73b9281f21a4640bde47ff2770c52c0312b6fa2f11a4640f9307bd9760c52c059b21996f51a464013f81e89720c52c024ed461ff31a4640b4098be5710c52c0dc06ff6cf51a4640525f3bbd770c52c04b9ccbc3f81a4640",-72.19470668333334,44.210586750000004)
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
    # stage-5: ground side windows, ell doors, entrance ell on east face, hip porch roof, shallow pitch
    s.walls(-12.9,-4.9,-12.4,10.4,0,6.8); s.roof_gable(-12.9,-4.9,-12.4,10.4,6.8,8.9,axis='v')
    s.walls(-4.9,11.0,2.0,10.4,0,6.0); s.roof_gable(-4.9,11.0,2.0,10.4,6.0,7.9,axis='u')
    s.walls(11.0,17.8,2.0,10.4,0,3.4); s.roof_gable(11.0,17.8,2.0,10.4,3.4,5.0,axis='u')
    for seg in [((-12.9,10.4),(-12.9,-12.4)),((-4.9,-12.4),(-4.9,10.4))]:  # main long sides, both floors
        W(seg,[0.125,0.375,0.625,0.875],1.0,1.0,2.9); W(seg,[0.125,0.375,0.625,0.875],1.0,3.9,5.9)
    W(((-12.9,-12.4),(-4.9,-12.4)),[0.167,0.5,0.833],1.0,3.9,5.9)
    W(((-4.9,10.4),(-12.9,10.4)),[0.167,0.5,0.833],1.0,1.0,2.9); W(((-4.9,10.4),(-12.9,10.4)),[0.167,0.5,0.833],1.0,3.9,5.9)
    ell_s=((-4.9,2.0),(11.0,2.0))
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(ell_s,t,1.1,0.2,2.75,'door')   # five documented lower doors
    W(ell_s,[0.083,0.25,0.417,0.583,0.75,0.917],1.0,4.0,5.7)
    W(((11.0,10.4),(-4.9,10.4)),[0.083,0.25,0.417,0.583,0.75,0.917],1.0,1.0,2.9)
    W(((11.0,10.4),(-4.9,10.4)),[0.083,0.25,0.417,0.583,0.75,0.917],1.0,4.0,5.7)
    W(((17.8,2.0),(17.8,10.4)),[0.25,0.75],1.0,1.0,2.7); W(((11.0,2.0),(17.8,2.0)),[0.2,0.8],1.0,1.0,2.7)
    s.win(((11.0,2.0),(17.8,2.0)),0.5,2.6,0.25,2.9,'door')               # garage door
    # storefront: recessed door, plate glass, transom
    s.win(((-12.9,-12.4),(-4.9,-12.4)),0.5,1.3,0.2,2.9,'door')
    for t in (0.2,0.8): s.win(((-12.9,-12.4),(-4.9,-12.4)),t,2.1,0.55,3.05)
    P(((-12.9,-12.4),(-4.9,-12.4)),0.5,7.2,3.08,3.34,mat='trim')
    # hip-roofed second-story porch, turned posts, balustrade
    s.box(-12.55,-5.25,-13.95,-12.35,3.32,3.58,mat='trim')
    for u in (-12.25,-10.15,-8.05,-5.95,-5.55):
        s.column(u,-13.7,3.58,6.15,r=0.11); s.box(u-0.19,u+0.19,-13.89,-13.51,5.55,5.8,mat='trim')
        s.box(u-0.17,u+0.17,-13.87,-13.53,3.75,3.98,mat='trim')
    s.roof_hip(-12.7,-5.1,-14.1,-12.2,6.15,7.25,0.95)
    s.rail(((-12.5,-13.85),(-5.3,-13.85)),3.6,4.45,n=14)
    s.rail(((-12.5,-13.85),(-12.5,-12.45)),3.6,4.45,n=3); s.rail(((-5.3,-13.85),(-5.3,-12.45)),3.6,4.45,n=3)
    s.brackets(((-12.5,-13.9),(-5.3,-13.9)),6.1,n=10)
    # 1-story entrance ell mid-east facade (was a box inside the main block)
    s.walls(-4.9,-3.1,-3.6,0.6,0,3.2); s.roof_gable(-4.9,-3.1,-3.6,0.6,3.2,4.35,axis='u',over=0.18)
    s.win(((-3.1,-3.6),(-3.1,0.6)),0.5,1.15,0.2,2.75,'door')
    W(((-4.9,-3.6),(-3.1,-3.6)),[0.5],0.85,1.1,2.5); W(((-3.1,0.6),(-4.9,0.6)),[0.5],0.85,1.1,2.5)
    s.steps(((-3.1,-3.6),(-3.1,0.6)),0.5,w=1.8,top=0.45,n=3)
    for u,v,h in [(-8.9,-1.0,9.7),(1.0,6.2,8.7),(8.0,6.2,8.7)]: s.chimney(u,v,h-1.6,h,w=0.75,mat='roof')
    s.band(-12.9,-4.9,-12.4,10.4,3.35,3.65,mat='trim',off=0.08)
    s.band(-12.9,-4.9,-12.4,10.4,6.4,6.8,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 10.0m from 2 stories + photos; Overture height 5.1m is ML under-read, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
