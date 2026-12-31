#!/usr/bin/env python3
"""Fowler-Steele House (82001710), Windsor, Windsor County, VT.
Evidence: Brick house: four-bay west gable Flemish bond, five-bay south eaves facade central entrance sidelights, seven-course American bond other elevations (Section 7).
Evidence: Brick walls two stories, wood-framed gables, rear gable clapboard; four chimneys asphalt roof, unusual eave-foot chimneys south/north.
Evidence: Recessed gable-roofed rear wing three bays, bracketed canopy entrance. Photos viewed.
Match: confident (named, 0.3m, score 64.7). Chosen fe4cc75e-d25e-43a1-a39c-94f20f6c6552 score 64.7 dist 0.3m.
Footprint problem: footprint merges main+wing; sub-blocks modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 7.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="82001710"; NAME='Fowler-Steele House'; GERS="fe4cc75e-d25e-43a1-a39c-94f20f6c6552"
ANG=7.7; EAVE=6.4; TOTAL=9.6
WALL=[0.55, 0.3, 0.22]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.3854006125, 43.49006595)
FOOTPRINTS=[
 {'gersId': 'fe4cc75e-d25e-43a1-a39c-94f20f6c6552', 'version': 2, 'outline': [[-72.3852305, 43.490148], [-72.3856227, 43.4901093], [-72.3856022, 43.4899999], [-72.385411, 43.4900188], [-72.3854158, 43.4900445], [-72.3853501, 43.490051], [-72.385354, 43.4900714], [-72.3852186, 43.4900847], [-72.3852305, 43.490148]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000febad39da71852c093196f2bbdbe45401846d50aae1852c0947bcbe6bbbe45400091d9b4ad1852c08ac51451b8be45403221e692aa1852c06c36a0efb8be4540261708a7aa1852c0d78a36c7b9be4540a9407793a91852c0a12fbdfdb9be454080d8d2a3a91852c03bdadda8babe4540e633ea6ba71852c08e626f18bbbe4540febad39da71852c093196f2bbdbe4540",-72.3854006125,43.49006595)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-17.1,-1.5,-5.1,7.1,0,6.4)
    s.roof_gable(-17.1,-1.5,-5.1,7.1,6.4,9.6,axis='u')
    s.walls(-1.5,14.8,-2.2,7.1,0,4.8)
    s.roof_gable(-1.5,14.8,-2.2,7.1,4.8,7.2,axis='u',gable='trim')
    # openings / identity features
    W(((-17.1,-5.1),(-1.5,-5.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((-1.5,7.1),(-17.1,7.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((-17.1,7.1),(-17.1,-5.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((-1.5,-5.1),(-1.5,7.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((-17.1,-5.1),(-1.5,-5.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,6.0)
    W(((-1.5,7.1),(-17.1,7.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,6.0)
    W(((-17.1,7.1),(-17.1,-5.1)),[0.125, 0.375, 0.625, 0.875],1.05,3.9,6.0)
    W(((-1.5,-5.1),(-1.5,7.1)),[0.125, 0.375, 0.625, 0.875],1.05,3.9,6.0)
    W(((-1.5,-2.2),(14.8,-2.2)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((14.8,7.1),(-1.5,7.1)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((-1.5,7.1),(-1.5,-2.2)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.9)
    W(((14.8,-2.2),(14.8,7.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.9)
    W(((-1.5,-2.2),(14.8,-2.2)),[0.167, 0.5, 0.833],1.05,3.6,4.6)
    W(((14.8,7.1),(-1.5,7.1)),[0.167, 0.5, 0.833],1.05,3.6,4.6)
    W(((-1.5,7.1),(-1.5,-2.2)),[0.125, 0.375, 0.625, 0.875],1.05,3.6,4.6)
    W(((14.8,-2.2),(14.8,7.1)),[0.125, 0.375, 0.625, 0.875],1.05,3.6,4.6)
    s.win(((-17.1,-5.1),(-1.5,-5.1)),0.5,1.25,0.25,2.85,'door')
    for u,v in ((-15.2,-5.65),(-4.2,-5.65),(-15.2,7.65),(-4.2,7.65)): s.box(u-0.45,u+0.45,v-0.4,v+0.4,0,8.7,mat='wall'); s.box(u-0.58,u+0.58,v-0.52,v+0.52,8.45,8.85,mat='trim')
    s.box(2,6,-3.6,-2.2,2.9,3.2,mat='roof')
    # materials / refinement
    s.band(-17.1,-1.5,-5.1,7.1,5.9,6.4,mat='trim',off=0.09)

    # stage-5 fix: partition + cross-gable, eave-foot chimneys (above),
    # relieving arches, fanlight entrance, rear canopy
    for v in (-5.1,7.1): s.box(-1.68,-1.32,v-0.18,v+0.18,0,6.4,mat='trim')
    s.walls(-11.6,-6.9,-5.9,-4.4,0,6.4)
    s.roof_gable(-11.6,-6.9,-5.9,1.0,6.4,9.7,axis='v',over=0.2)
    s.win(((-11.6,-5.92),(-6.9,-5.92)),0.5,1.15,4.0,6.1)
    for t in (0.1,0.3,0.7,0.9):
        s.win(((-17.1,-5.14),(-1.5,-5.14)),t,1.45,3.05,3.65,'arch')
        s.win(((-17.1,-5.14),(-1.5,-5.14)),t,1.45,6.05,6.45,'arch')
    s.win(((-17.1,-5.92),(-1.5,-5.92)),0.5,1.5,2.9,3.8,'arch')
    for du in (-1.5,1.5):
        s.win(((-17.1,-5.92),(-1.5,-5.92)),0.5+du/15.6,0.42,0.45,2.75)
    s.band(-17.1,-1.5,6.9,7.1,5.2,7.6,mat='trim',off=0.1)
    s.box(1.8,6.2,-3.9,-2.2,3.05,3.32,mat='roof')
    s.brackets(((1.9,-3.85),(6.1,-3.85)),3.05,n=7)
    for u in (2.1,5.9): s.column(u,-3.7,0,3.05,r=0.12)
    s.rail(((2.0,-3.8),(6.0,-3.8)),0.15,1.0,n=9)
    s.band(-17.1,-1.5,-5.1,7.1,0,0.6,mat='roof',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.6m; Overture height 4.7m ML error ignored.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
