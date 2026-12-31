#!/usr/bin/env python3
"""Progressive Market (95000814), Hartford, Windsor County, VT.
Evidence: Progressive Market: original frame two-story gable-end house, front removed 1922 for two-story rockface concrete-block structure (Section 7).
Evidence: 1922 one-story rockface block ell north, shed addition rear, asbestos shingle frame roof, flat tarpaper block roof.
Evidence: Brick chimney offset between block addition and house; entry sidelights beaded board. Photos viewed.
Match: weak reassigned: f8b2231e (153m2) house+block; top 874m2 footprint merges neighbours, rejected. Chosen f8b2231e-122c-44e2-8aef-373d0173a051 score 30.8 dist 9.2m.
Footprint problem: assumptive-flagged reassignment (score 30.8, 9.2m); concrete-block front modelled flat sub-block, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 4.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="95000814"; NAME='Progressive Market'; GERS="f8b2231e-122c-44e2-8aef-373d0173a051"
ANG=4.8; EAVE=6.4; TOTAL=9.2
WALL=[0.78, 0.74, 0.68]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.62, 0.58, 0.52]; TEXTURE="clapboard"
ANCHOR=(-72.31888321818182, 43.64643011818182)
FOOTPRINTS=[
 {'gersId': 'f8b2231e-122c-44e2-8aef-373d0173a051', 'version': 1, 'outline': [[-72.3188885, 43.6464696], [-72.3189731, 43.6464644], [-72.3189664, 43.6464074], [-72.3189468, 43.6464086], [-72.3189444, 43.646388], [-72.3189278, 43.646389], [-72.3189267, 43.6463793], [-72.3187613, 43.6463895], [-72.3187721, 43.6464813], [-72.3188044, 43.6464794], [-72.3188039, 43.6464748], [-72.3188885, 43.6464696]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c00000083a44fab681452c0daed0e84bfd245407033260e6a1452c09e037058bfd2454076210cf2691452c03a72497abdd245407dcad69f691452c0346d5a84bdd2454083cfc595691452c070438cd7bcd2454041b22550691452c040bfefdfbcd245408f94884b691452c0db27918ebcd24540c0aecb95661452c0287d21e4bcd24540251818c3661452c0df7c34e6bfd245408af4914a671452c0d34444d6bfd2454096157948671452c015d8adafbfd2454083a44fab681452c0daed0e84bfd24540",-72.31888321818182,43.64643011818182)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-6.9,9.4,-1.9,4.9,0,6.4,mat='trim')
    s.roof_gable(-6.9,9.4,-1.9,4.9,6.4,9.2,axis='u')
    s.walls(-5.3,6.8,-5.3,-1.9,0,6.0)
    s.box(-5.3,6.8,-5.3,-1.9,6.0,6.4,mat='roof')
    # openings / identity features
    W(((-6.9,-1.9),(9.4,-1.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.1)
    W(((9.4,4.9),(-6.9,4.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.1)
    W(((-6.9,4.9),(-6.9,-1.9)),[0.167, 0.5, 0.833],1.05,1.0,3.1)
    W(((9.4,-1.9),(9.4,4.9)),[0.167, 0.5, 0.833],1.05,1.0,3.1)
    W(((-6.9,-1.9),(9.4,-1.9)),[0.125, 0.375, 0.625, 0.875],1.05,4.1,6.1)
    W(((9.4,4.9),(-6.9,4.9)),[0.125, 0.375, 0.625, 0.875],1.05,4.1,6.1)
    W(((-6.9,4.9),(-6.9,-1.9)),[0.167, 0.5, 0.833],1.05,4.1,6.1)
    W(((9.4,-1.9),(9.4,4.9)),[0.167, 0.5, 0.833],1.05,4.1,6.1)
    W(((-5.3,-5.3),(6.8,-5.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,0.8,3.4)
    W(((6.8,-1.9),(-5.3,-1.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,0.8,3.4)
    W(((-5.3,-1.9),(-5.3,-5.3)),[0.5],1.05,0.8,3.4)
    W(((6.8,-5.3),(6.8,-1.9)),[0.5],1.05,0.8,3.4)
    W(((-5.3,-5.3),(6.8,-5.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,5.8)
    W(((6.8,-1.9),(-5.3,-1.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,5.8)
    W(((-5.3,-1.9),(-5.3,-5.3)),[0.5],1.05,4.0,5.8)
    W(((6.8,-5.3),(6.8,-1.9)),[0.5],1.05,4.0,5.8)
    s.win(((-6.9,-1.9),(9.4,-1.9)),0.5,1.25,0.25,2.85,'door')
    for t in (0.2,0.5,0.8): s.win(((-5.3,-5.3),(6.8,-5.3)),t,2.4,0.3,3.4,'door')
    s.chimney(0.8,0.2,8.3,10.3,w=0.8,mat='roof')
    # materials / refinement
    s.band(-5.3,6.8,-5.3,-1.9,5.6,6.0,mat='trim',off=0.09)

    # stage-5 fix: concrete-block storefront, awning, sign band, ell/shed
    s.box(-5.3,6.8,-5.52,-5.3,0,6.0,mat='accent')
    for h in (0.75,1.5,2.25,3.0,3.75,4.5,5.25):
        s.box(-5.3,6.8,-5.58,-5.5,h,h+0.11,mat='trim')
    for u in (-3.6,-0.4,2.8,5.6):
        s.win(((u-1.25,-5.6),(u+1.25,-5.6)),0.5,2.15,0.35,3.15,mat='roof')
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(((-5.3,-5.6),(6.8,-5.6)),t,0.95,4.05,5.75,mat='roof')
    for i in range(12):
        u=-5.05+i*0.98
        s.box(u,u+0.86,-6.55,-5.45,3.28,3.52,mat='trim' if i%2 else 'roof')
    s.box(-5.45,6.95,-5.66,-5.42,5.82,6.42,mat='trim')
    for i in range(9):
        s.box(-4.4+i*1.25,-3.75+i*1.25,-5.72,-5.64,5.98,6.28,mat='accent')
    s.win(((-5.3,-5.62),(6.8,-5.62)),0.5,1.35,0.2,3.2,'door')
    for du in (-1.25,1.25):
        s.win(((-5.3,-5.62),(6.8,-5.62)),0.5+du/12.1,0.4,0.5,2.9,mat='roof')
    s.walls(-6.9,-3.4,4.9,8.6,0,3.1,mat='accent')
    s.box(-6.9,-3.4,4.9,8.6,3.1,3.45,mat='roof')
    s.win(((-6.9,8.62),(-3.4,8.62)),0.5,1.0,0.9,2.7)
    s.walls(6.8,9.4,4.9,8.2,0,2.7,mat='trim')
    s.roof_shed_v(6.8,9.4,4.9,8.2,3.3,2.7)
    s.box(7.5,8.7,8.18,8.32,0.2,2.45,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.2m; Overture height 7.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
