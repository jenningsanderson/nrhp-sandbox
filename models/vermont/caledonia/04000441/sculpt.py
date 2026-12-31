#!/usr/bin/env python3
"""Goodine, Alice Lord, House (04000441), Groton, Caledonia County, VT.
Evidence: 2-story gable-roofed wood-frame house: main 5x3-bay c.1840 Greek Revival block, c.1877 4x3-bay Queen Anne ell to east, c.1877 2-story gable-front barn at NW corner (Section 7).
Evidence: White asphalt-shingle siding over clapboard, standing-seam metal gable roofs, granite foundation; c.1920 1-story storefront addition on south gable end with porch above.
Evidence: Colonial Revival porch wraps ell; large bay window east of porch; 2/2 sash; one surviving ridge chimney on main block. Photos 1,3 show street front, ell porch and barn.
Match: reassigned-assumptive: named 'Groton Free Public Library' candidate 63044b32 (7.0m) rejected as the library building; chosen unnamed f5801257 (8.9m) L-plan matches main block + ell + barn complex at 276 Scott Hwy. Chosen f5801257-b3df-4713-8600-795c35280c5a score 31.1 dist 8.9m.
Footprint problem: complex: footprint merges main block, ell and attached barn; all three modelled, detached shed not in footprint/not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 71.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="04000441"; NAME='Goodine, Alice Lord, House'; GERS="f5801257-b3df-4713-8600-795c35280c5a"
ANG=71.3; EAVE=6.4; TOTAL=9.4
WALL=[0.96, 0.95, 0.92]; ROOF=[0.45, 0.47, 0.48]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.1938721875, 44.2103558375)
FOOTPRINTS=[
 {'gersId': 'f5801257-b3df-4713-8600-795c35280c5a', 'version': 1, 'outline': [[-72.193778, 44.2104153], [-72.1939349, 44.2104521], [-72.193953, 44.2104059], [-72.1939154, 44.2103992], [-72.1939744, 44.2102737], [-72.1938256, 44.2102348], [-72.1937793, 44.2103266], [-72.1938169, 44.2103391], [-72.193778, 44.2104153]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000cb2bd7db660c52c0fd0978e3ee1a46406543ed6d690c52c0f06f2b18f01a464082fdd7b9690c52c056b19d94ee1a4640354c231c690c52c0628d695cee1a4640b8109a136a0c52c0be5aa43fea1a46402a487da3670c52c0953d53f9e81a464013094be1660c52c04c3d66fbeb1a464060baff7e670c52c0f8c84164ec1a4640cb2bd7db660c52c0fd0978e3ee1a4640",-72.1938721875,44.2103558375)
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
    # stage-5: wrapping ell porch, glazed bay, storefront door+porch above, barn openings, one chimney
    s.walls(3.2,8.6,-5.0,8.2,0,6.4); s.roof_gable(3.2,8.6,-5.0,8.2,6.4,9.4,axis='v')       # main block
    s.walls(-3.0,3.4,-7.8,4.8,0,5.6); s.roof_gable(-3.0,3.4,-7.8,4.8,5.6,8.0,axis='u')      # Queen Anne ell
    s.walls(-11.5,-3.0,-7.8,4.8,0,4.8); s.roof_gable(-11.5,-3.0,-7.8,4.8,4.8,7.6,axis='v')  # barn
    for seg,ts in [(((3.2,-5.0),(8.6,-5.0)),[0.167,0.833]),(((8.6,8.2),(3.2,8.2)),[0.167,0.5,0.833]),
                   (((3.2,8.2),(3.2,-5.0)),[0.1,0.3,0.5,0.7,0.9])]:
        W(seg,ts,1.0,1.0,2.9); W(seg,ts,1.0,4.1,6.0)
    W(((8.6,-5.0),(8.6,8.2)),[0.1,0.9],1.0,1.0,2.9); W(((8.6,-5.0),(8.6,8.2)),[0.1,0.3,0.5,0.7,0.9],1.0,4.1,6.0)
    s.win(((3.2,-5.0),(8.6,-5.0)),0.5,1.15,4.1,6.0)
    for seg in [((-3.0,-7.8),(3.4,-7.8)),((3.4,4.8),(-3.0,4.8))]:
        W(seg,[0.125,0.375,0.625,0.875],1.0,3.9,5.4)
    W(((-3.0,-7.8),(3.4,-7.8)),[0.2,0.8],1.0,1.0,2.9)
    s.win(((-3.0,-7.8),(3.4,-7.8)),0.5,1.15,0.25,2.85,'door')
    W(((3.4,4.8),(-3.0,4.8)),[0.125,0.375,0.625,0.875],1.0,1.0,2.9)
    # Colonial Revival porch wrapping ell south front + east return
    s.box(-3.1,4.75,-9.35,-7.7,0,0.35,mat='trim'); s.box(3.35,4.75,-9.35,-4.9,0,0.35,mat='trim')
    s.roof_shed_v(-3.1,4.85,-9.5,-7.7,3.05,3.65); s.roof_shed_u(3.35,4.85,-9.5,-4.9,3.65,3.05)
    s.box(-3.1,4.85,-9.5,-9.25,2.72,3.08,mat='trim'); s.box(4.6,4.85,-9.5,-4.9,2.72,3.08,mat='trim')
    for u in (-2.85,-1.15,0.55,2.25,4.55):
        s.column(u,-9.15,0.35,2.72,r=0.13); s.box(u-0.2,u+0.2,-9.35,-8.95,2.35,2.55,mat='trim')
    for v in (-7.6,-5.6): s.column(4.55,v,0.35,2.72,r=0.13)
    s.rail(((-3.0,-9.2),(4.6,-9.2)),0.4,1.25,n=14); s.rail(((4.65,-9.2),(4.65,-5.0)),0.4,1.25,n=8)
    s.steps(((-3.0,-7.8),(3.4,-7.8)),0.5,w=1.9,top=0.4,n=3)
    # large three-sided east bay window, glazed all faces
    pts=[(8.6,1.0),(9.65,1.55),(9.65,3.65),(8.6,4.2)]
    s.prism(pts,0,3.4,mat='wall',cap='roof')
    W(((9.65,1.55),(9.65,3.65)),[0.27,0.73],0.72,0.8,3.0)
    s.win(((8.6,1.0),(9.65,1.55)),0.5,0.7,0.8,3.0); s.win(((9.65,3.65),(8.6,4.2)),0.5,0.7,0.8,3.0)
    s.prism([(8.55,0.85),(9.8,1.42),(9.8,3.78),(8.55,4.35)],3.4,3.68,mat='roof',cap='roof')
    # c.1920 storefront addition: entrance door, plate glass, porch above
    s.box(3.6,8.2,-6.6,-5.0,0,3.1,mat='wall'); s.box(3.45,8.35,-6.75,-4.95,3.1,3.32,mat='trim')
    s.win(((3.6,-6.6),(8.2,-6.6)),0.5,1.2,0.2,2.8,'door')
    for t in (0.18,0.82): s.win(((3.6,-6.6),(8.2,-6.6)),t,1.55,0.65,2.75)
    P(((3.6,-6.6),(8.2,-6.6)),0.5,4.4,2.82,3.08,mat='trim')
    for u in (3.8,5.9,8.0): s.column(u,-6.45,3.32,5.55,r=0.1)
    s.roof_shed_v(3.45,8.35,-6.8,-4.95,5.55,6.05)
    s.rail(((3.6,-6.55),(8.2,-6.55)),3.35,4.2,n=10)
    s.win(((3.2,-5.0),(8.6,-5.0)),0.5,1.1,3.4,5.5,'door')  # upper door onto storefront porch
    # barn: large doors, hay loft, sparse small windows (no house rhythm)
    for t in (0.3,0.72):
        P(((-11.5,-7.8),(-3.0,-7.8)),t,2.7,0.15,3.3,mat='roof',off=0.09); P(((-11.5,-7.8),(-3.0,-7.8)),t,0.14,0.15,3.3,mat='trim',off=0.11)
        P(((-11.5,-7.8),(-3.0,-7.8)),t,2.7,3.35,3.6,mat='trim')
    P(((-11.5,4.8),(-11.5,-7.8)),0.5,1.7,2.6,4.3,mat='roof',off=0.09)       # hay-loft door, gable end
    W(((-11.5,4.8),(-11.5,-7.8)),[0.2,0.8],0.75,1.3,2.3)
    W(((-3.0,4.8),(-11.5,4.8)),[0.25,0.75],0.75,1.6,2.6)
    s.win(((-11.5,-7.8),(-11.5,4.8)),0.5,0.8,5.2,6.3)
    s.chimney(5.9,1.6,8.4,10.2,w=0.8,mat='roof')  # the one surviving main-block chimney
    s.band(3.2,8.6,-5.0,8.2,6.0,6.4,mat='trim',off=0.09)
    s.band(-3.0,3.4,-7.8,4.8,5.25,5.6,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.4m main block from 2 stories + photos; Overture height 10.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
