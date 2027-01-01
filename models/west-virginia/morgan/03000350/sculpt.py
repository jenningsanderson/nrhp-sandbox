#!/usr/bin/env python3
"""Hovermale, Clarence, House (167 Wilkes St., Berkeley Springs).
Evidence: 1884 Queen Anne modified ell I-house, two-story common-bond brick, side gables with cornice returns, broad symmetrical east facade with two three-sided two-story bay windows at extreme ends (3 tall 4/4 sash per bay per floor, 12 total), central entry with transom/sidelights and upper balcony door, offset veranda with standing-seam metal roof on six turned posts and gingerbread balustrade, rear ell, limestone foundation. Photos PDF not-digitized (1924-byte placeholder); exterior photos embedded in Text PDF viewed (brick side-gable massing, rear ell, veranda/bays from street).
MATCH: Top candidate score 38.1, name 'Clarence Hovermale House', dist 16.5 m, 167.8 m2; unnamed nearer candidate (35.0, 5.0 m) rejected in favour of exact-name footprint converging with I-house+ell plan. Accepted, flagged name-led.
Frame u at 80 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README. Stage 5 fix: veranda/bays made legible (fascia, gingerbread brackets, denser balustrade, bay corner trim and floor bands); bay/veranda side verified against Text-embedded photos, offset veranda from southern bay beyond north wall retained."""
import math, sys
from pathlib import Path
REF="03000350"; NAME='Hovermale, Clarence, House'; GERS="6fcb31c0-8bba-4164-8517-0477ddabca57"
ANG=80; EAVE=6.8; TOTAL=9.6
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.32, 0.33, 0.35, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-78.2281226125, 39.628496575)
FOOTPRINTS=[
 {'gersId': '6fcb31c0-8bba-4164-8517-0477ddabca57', 'version': 2, 'outline': [[-78.228209, 39.6285176], [-78.2282395, 39.6284721], [-78.2280543, 39.6284053], [-78.2279935, 39.628497], [-78.2280803, 39.628528], [-78.2280895, 39.6285143], [-78.2281457, 39.6285366], [-78.2281691, 39.6285017], [-78.228209, 39.6285176]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c9e9ebf99a8e53c0ef7ac44373d04340f209d9799b8e53c067f915c671d04340940d1071988e53c00811ba956fd04340d68c0c72978e53c02b51f69672d0434029571dde988e53c0664f029b73d04340e7c3b304998e53c0bfc8152873d04340460e6cf0998e53c065ab26e373d043404c9d91529a8e53c07e7d63be72d04340c9e9ebf99a8e53c0ef7ac44373d04340",-78.2281226125,39.628496575)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-3.6,3.6,-6.4,6.4,0,0.55,mat='trim'); s.box(-8.2,-3.4,-6.4,-0.2,0,0.55,mat='trim')
    s.walls(-3.4,3.4,-6.2,6.2,0.55,6.8)
    s.roof_gable(-3.4,3.4,-6.2,6.2,6.8,9.6,axis='v',over=0.35)
    s.walls(-8.0,-3.4,-6.2,-0.4,0.55,6.2)
    s.roof_gable(-8.0,-3.4,-6.2,-0.4,6.2,8.5,axis='u',over=0.3)
    for vc in (-5.0,5.0):
        s.prism([(3.4,vc-1.5),(4.35,vc-0.85),(4.35,vc+0.85),(3.4,vc+1.5)],0.55,6.55,cap='roof')
    s.box(3.4,5.15,-4.6,7.0,0.55,0.95,mat='trim')
    s.roof_shed_u(3.3,5.3,-4.7,7.1,4.15,3.55,over=0.15)


    for vc in (-5.0,5.0):
        for h0,h1 in [(1.25,3.55),(4.15,6.35)]:
            W(((4.35,vc-0.85),(4.35,vc+0.85)),[0.5],0.72,h0,h1)
            W(((3.4,vc-1.5),(4.35,vc-0.85)),[0.5],0.6,h0,h1)
            W(((4.35,vc+0.85),(3.4,vc+1.5)),[0.5],0.6,h0,h1)
    W(((3.4,-1.2),(3.4,1.2)),[0.5],1.25,0.95,3.35,'door')
    W(((3.4,-1.0),(3.4,1.0)),[0.5],1.0,4.0,6.35,'door')
    for ve in (-6.2,6.2):
        W(((-3.4,ve),(3.4,ve)),[0.30,0.72],0.78,1.3,3.6); W(((-3.4,ve),(3.4,ve)),[0.30,0.72],0.78,4.2,6.45)
    W(((-8.0,-6.2),(-3.4,-6.2)),[0.25,0.55,0.85],0.78,1.3,3.6); W(((-8.0,-6.2),(-3.4,-6.2)),[0.25,0.55,0.85],0.78,4.2,6.0)
    W(((-8.0,-6.2),(-8.0,-0.4)),[0.5],0.7,4.6,5.9)


    s.band(-3.4,3.4,-6.2,6.2,6.45,6.8,mat='trim',off=0.08)
    # bay separation: corner trim + floor/cap bands on every bay face
    for vc in (-5.0,5.0):
        for u,v in [(4.35,vc-0.85),(4.35,vc+0.85),(3.42,vc-1.48),(3.42,vc+1.48)]:
            s.box(u-0.09,u+0.09,v-0.09,v+0.09,0.55,6.55,mat='trim')
        for h0,h1 in [(3.58,3.88),(6.28,6.58)]:
            s.seg((4.35,vc-0.85),(4.35,vc+0.85),h0,h1,mat='trim',off=0.07)
            s.seg((3.4,vc-1.5),(4.35,vc-0.85),h0,h1,mat='trim',off=0.07)
            s.seg((4.35,vc+0.85),(3.4,vc+1.5),h0,h1,mat='trim',off=0.07)
    # offset veranda legible: fascia + verge gingerbread, stout posts, dense balustrade
    s.box(5.02,5.34,-4.7,7.1,3.32,3.64,mat='trim')
    s.box(3.4,5.3,-4.7,-4.42,3.32,3.64,mat='trim'); s.box(3.4,5.3,6.82,7.1,3.32,3.64,mat='trim')
    s.brackets(((5.18,-4.5),(5.18,6.9)),3.32,n=16)
    for v in (-4.3,-2.2,0.0,2.2,4.4,6.6):
        s.column(4.95,v,0.95,3.55,r=0.14)
        s.box(4.78,5.12,v-0.17,v+0.17,0.95,1.18,mat='trim')
        s.box(4.78,5.12,v-0.17,v+0.17,3.18,3.42,mat='trim')
    s.rail(((4.95,-4.5),(4.95,6.85)),0.95,1.78,n=30)
    s.box(3.35,4.25,-1.15,1.15,3.72,3.9,mat='trim')
    s.rail(((4.2,-1.1),(4.2,1.1)),3.9,4.68,n=10)
    s.brackets(((4.2,-1.05),(4.2,1.05)),3.72,n=5)
    s.chimney(-1.8,-4.6,8.2,10.15,w=0.8); s.chimney(-6.2,-3.2,7.4,9.2,w=0.75)
    s.steps(((3.4,-4.6),(5.15,-4.6)),0.5,w=1.8,top=0.95,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8 m / total 9.6 m from two tall stories + side-gable photo proportion; Overture height 5.82 m not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
