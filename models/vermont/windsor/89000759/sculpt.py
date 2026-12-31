#!/usr/bin/env python3
"""Daman, Rev. George, House (89000759), Woodstock, Windsor County, VT.
Evidence: 1782-83 transitional Georgian/Federal I-house rear ell, five-by-one-bay two-story timber main block, granite-faced concrete foundation (Section 7).
Evidence: Asphalt gable-on-hip main roof, gable vents, two large brick chimneys rear corners; ell similar taller chimney east ridge, clapboard corner boards.
Evidence: Ornate front entrance, pedimented entrance porch in 1900 photo. Photos viewed.
Match: reassigned from Overture extract at corrected coords 43.60781,-72.557101: 1762d49e centroid matches; NRHP point/polygon c.500m off, candidates were village houses. Chosen 1762d49e-f2ed-40bd-bca3-9d5c55763101 score 0.0 dist Nonem.
Footprint problem: assumptive-flagged reassignment, coords exact; footprint 14.5x22.9m merges main+ell, modelled sub-blocks, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="89000759"; NAME='Daman, Rev. George, House'; GERS="1762d49e-f2ed-40bd-bca3-9d5c55763101"
ANG=3.9; EAVE=6.4; TOTAL=9.6
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.55, 0.3, 0.22]; TEXTURE="clapboard"
ANCHOR=(-72.55709791, 43.60779941)
FOOTPRINTS=[
 {'gersId': '1762d49e-f2ed-40bd-bca3-9d5c55763101', 'version': 1, 'outline': [[-72.5571602, 43.6076949], [-72.5569812, 43.6077029], [-72.5569911, 43.6078113], [-72.556993, 43.6078313], [-72.5570002, 43.6079099], [-72.5571792, 43.6079009], [-72.5571744, 43.6078495], [-72.5571713, 43.6078158], [-72.5571645, 43.6077415], [-72.557164, 43.6077361], [-72.5571602, 43.6076949]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000080684183a82352c016b94cf2c8cd4540289f7994a52352c099976835c9cd454070aaffbda52352c0d3d1bbc2cccd454076c6f7c5a52352c01a7e816acdcd454064b72ae4a52352c013b5d9fdcfcd4540bb80f2d2a82352c0bf5a5ab2cfcd4540c78ad0bea82352c0eab12d03cecd454044f1cfb1a82352c0fc7e7be8cccd4540807f4a95a82352c004763579cacd45408ca03193a82352c09e0ce94bcacd454080684183a82352c016b94cf2c8cd4540",-72.55709791,43.60779941)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-5.8,8.7,-11.3,2.9,0,6.4)
    s.roof_hip(-5.8,8.7,-11.3,2.9,6.4,9.6,4.5)
    s.walls(-5.8,8.7,2.9,11.6,0,5.6)
    s.roof_hip(-5.8,8.7,2.9,11.6,5.6,8.6,2.8)
    # openings / identity features
    W(((-5.8,-11.3),(8.7,-11.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.1)
    W(((8.7,2.9),(-5.8,2.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.1)
    W(((-5.8,2.9),(-5.8,-11.3)),[0.167, 0.5, 0.833],1.05,1.0,3.1)
    W(((8.7,-11.3),(8.7,2.9)),[0.167, 0.5, 0.833],1.05,1.0,3.1)
    W(((-5.8,-11.3),(8.7,-11.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.1,6.0)
    W(((8.7,2.9),(-5.8,2.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.1,6.0)
    W(((-5.8,2.9),(-5.8,-11.3)),[0.167, 0.5, 0.833],1.05,4.1,6.0)
    W(((8.7,-11.3),(8.7,2.9)),[0.167, 0.5, 0.833],1.05,4.1,6.0)
    W(((-5.8,2.9),(8.7,2.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((8.7,11.6),(-5.8,11.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((-5.8,11.6),(-5.8,2.9)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((8.7,2.9),(8.7,11.6)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-5.8,2.9),(8.7,2.9)),[0.125, 0.375, 0.625, 0.875],1.05,3.8,5.4)
    W(((8.7,11.6),(-5.8,11.6)),[0.125, 0.375, 0.625, 0.875],1.05,3.8,5.4)
    W(((-5.8,11.6),(-5.8,2.9)),[0.167, 0.5, 0.833],1.05,3.8,5.4)
    W(((8.7,2.9),(8.7,11.6)),[0.167, 0.5, 0.833],1.05,3.8,5.4)
    s.win(((-5.8,-11.3),(8.7,-11.3)),0.5,1.25,0.25,2.85,'door')
    s.box(-0.5,3.5,-12.7,-11.3,3.0,3.3,mat='roof')
    for u in (-0.3,3.3): s.column(u,-12.5,0,3.0,r=0.12)
    for u in (-5.15,8.05): s.box(u-0.5,u+0.5,1.9,2.9,0,10.4,mat='accent'); s.box(u-0.65,u+0.65,1.75,3.05,10.05,10.5,mat='trim')
    s.chimney(6.5,7.2,7.4,10.6,w=0.9,mat='accent')
    # materials / refinement
    s.band(-5.8,8.7,-11.3,2.9,5.9,6.4,mat='trim',off=0.09)

    # stage-5 fix: shallow I-house partition, gable-on-hip, porch, stacks
    s.roof_hip(-5.8,8.7,-11.3,-5.2,6.4,9.7,2.6)
    s.roof_gable(-3.2,6.1,-11.3,-5.2,7.6,9.7,axis='u',gable='wall',over=0.1)
    for u in (-5.8,8.7): s.box(u-0.18,u+0.18,-5.38,-5.02,0,6.4,mat='trim')
    s.box(-3.4,6.3,2.72,11.78,0,5.6,mat='trim')
    s.roof_gable(-3.4,6.3,2.9,11.6,5.6,8.4,axis='v',gable='trim')
    for t in (0.25,0.5,0.75):
        for h0,h1 in ((1.0,3.0),(3.8,5.3)):
            s.win(((-3.4,11.8),(6.3,11.8)),t,0.95,h0,h1)
    s.roof_gable(-0.7,3.7,-13.0,-11.3,3.3,4.7,axis='v',gable='trim',over=0.12)
    for u in (-0.35,3.35): s.column(u,-12.75,0,3.3,r=0.14)
    s.win(((-5.8,-11.34),(8.7,-11.34)),0.5,1.4,2.9,3.75,'arch')
    for u in (0.35,2.65): s.box(u-0.14,u+0.14,-11.58,-11.28,0,3.3,mat='trim')
    s.band(-5.8,8.7,-11.3,2.9,0,0.65,mat='roof',off=0.1)
    for u,v in ((-5.8,-11.3),(8.7,-11.3),(-5.8,2.9),(8.7,2.9)):
        s.box(u-0.15,u+0.15,v-0.15,v+0.15,0,6.4,mat='trim')
    s.steps(((-0.6,-13.1),(3.6,-13.1)),0.5,w=2.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/hip-gable 9.6m; Overture height 8.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
