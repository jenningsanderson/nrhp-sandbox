#!/usr/bin/env python3
"""South Reading Schoolhouse (83003233), South Reading, Windsor County, VT.
Evidence: Rectangular 2.5-story gable-roof stone schoolhouse, snecked ashlar gneiss slabs over rubble, 26x40ft two-by-four bays ridge parallel long side (Section 7).
Evidence: 1.5-story wood shed west elevation; wood louvered double-tier belfry pyramid wood-shingle roof crowns ridge.
Evidence: 6/2 sash, stone slab steps, 'Built 1834' east gable stone, small brick ridge chimney east end. Photos viewed.
Match: confident (named, 1.4m, score 63.6). Chosen 0f4a4d58-dd23-473c-8db5-9c5035f0283d score 63.6 dist 1.4m.
Footprint problem: footprint excludes shed/belfry projection, modelled per Section 7, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -14.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="83003233"; NAME='South Reading Schoolhouse'; GERS="0f4a4d58-dd23-473c-8db5-9c5035f0283d"
ANG=-14.7; EAVE=6.0; TOTAL=9.0
WALL=[0.62, 0.58, 0.52]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.2, 0.24, 0.28]; TEXTURE="ashlar"
ANCHOR=(-72.59412285, 43.4761271)
FOOTPRINTS=[
 {'gersId': '0f4a4d58-dd23-473c-8db5-9c5035f0283d', 'version': 2, 'outline': [[-72.5942384, 43.4761122], [-72.5940324, 43.4760728], [-72.5940073, 43.476142], [-72.5942133, 43.4761814], [-72.5942384, 43.4761122]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c0817f00082652c0021d9c3ef1bc4540ecb078a0042652c0f04119f4efbc454075c53137042652c043209738f2bc45404a963897072652c054fb1983f3bc4540c0817f00082652c0021d9c3ef1bc4540",-72.59412285,43.4761271)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-6.1,6.1,-4.0,4.0,0,6.0)
    s.roof_gable(-6.1,6.1,-4.0,4.0,6.0,9.0,axis='u')
    # openings / identity features
    W(((-6.1,-4.0),(6.1,-4.0)),[0.125, 0.375, 0.625, 0.875],0.92,1.1,3.2)
    W(((6.1,4.0),(-6.1,4.0)),[0.125, 0.375, 0.625, 0.875],0.92,1.1,3.2)
    W(((-6.1,4.0),(-6.1,-4.0)),[0.25, 0.75],0.92,1.1,3.2)
    W(((6.1,-4.0),(6.1,4.0)),[0.25, 0.75],0.92,1.1,3.2)
    W(((-6.1,-4.0),(6.1,-4.0)),[0.125, 0.375, 0.625, 0.875],0.92,4.0,5.8)
    W(((6.1,4.0),(-6.1,4.0)),[0.125, 0.375, 0.625, 0.875],0.92,4.0,5.8)
    W(((-6.1,4.0),(-6.1,-4.0)),[0.25, 0.75],0.92,4.0,5.8)
    W(((6.1,-4.0),(6.1,4.0)),[0.25, 0.75],0.92,4.0,5.8)
    s.win(((6.1,-4.0),(6.1,4.0)),0.5,1.25,0.25,2.85,'door')
    s.chimney(5.2,0,8.2,10.1,w=0.65,mat='roof')
    # materials / refinement
    s.band(-6.1,6.1,-4.0,4.0,5.6,6.0,mat='trim',off=0.08)

    # stage-5 fix: documented plan (replacements), open belfry, date stone
    s.walls(-8.8,-6.1,-2.4,2.4,0,4.2,mat='trim')
    s.roof_gable(-8.8,-6.1,-2.4,2.4,4.2,5.8,axis='v',gable='trim')
    s.win(((-8.8,-2.42),(-6.1,-2.42)),0.5,0.95,1.0,2.8)
    for tier,(h0,h1) in enumerate(((8.55,10.05),(10.35,11.65))):
        w=1.05-tier*0.22
        for du in (-w,w):
            for dv in (-w,w): s.box(du-0.11,du+0.11,dv-0.11,dv+0.11,h0,h1,mat='trim')
        for i in range(4):
            h=h0+0.22+i*(h1-h0-0.4)/4
            s.box(-w,w,-w-0.09,-w+0.03,h,h+0.13,mat='accent')
            s.box(-w,w,w-0.03,w+0.09,h,h+0.13,mat='accent')
            s.box(-w-0.09,-w+0.03,-w,w,h,h+0.13,mat='accent')
            s.box(w-0.03,w+0.09,-w,w,h,h+0.13,mat='accent')
        s.box(-w-0.22,w+0.22,-w-0.22,w+0.22,h1,h1+0.3,mat='trim')
    s.pyramid(0,0,1.25,1.25,11.95,13.55,mat='roof')
    s.box(6.08,6.28,-0.85,0.85,6.9,7.75,mat='trim')
    s.win(((6.3,-4.0),(6.3,4.0)),0.5,0.85,7.05,7.6,'disc')
    s.steps(((6.25,-1.6),(6.25,1.6)),0.5,w=2.4,top=0.55,n=4)
    for u in (-4.6,-1.55,1.55,4.6):
        for h0 in (3.2,5.8): s.box(u-0.68,u+0.68,-4.16,-4.0,h0,h0+0.2,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/ridge 9.0m, belfry 12.2m; Overture height 4.7m ML error ignored.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
