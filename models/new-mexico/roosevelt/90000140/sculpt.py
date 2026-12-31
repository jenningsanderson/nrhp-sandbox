#!/usr/bin/env python3
"""US Post Office--Portales Main (90000140), 116 W. First St., Portales.
Evidence read/viewed: Single-story red brick Classical Revival post office on raised basement, flat symmetrical five-bay SE facade, centered entry + flanking window bays recessed, granite steps/landing with square limestone buttresses + bronze lanterns, limestone surrounds/panels incl. airplane relief, plain brick parapet limestone coping, flat built-up roof, 3/3 metal sash, SW facade similar. Photo 1 viewed.
MATCH: Score 51.1 dist 2.5m name Portales Post Office; footprint 23.3x33.9m incl. rear/loading north protrusion. Anchor vertex-mean.
Frame: u axis 41.5 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='90000140'; NAME='US Post Office--Portales Main'; GERS='fc068f96-0802-4eb9-a71f-1b3d5b2181a2'
ANG=41.5; EAVE=6.2; TOTAL=7.0
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.45, 0.43, 0.41, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-103.33818909285715,34.18641253571429)
FOOTPRINTS=[{"gersId": 'fc068f96-0802-4eb9-a71f-1b3d5b2181a2', "version": 3, "outline": [[-103.3382759, 34.1864152], [-103.3382697, 34.1864197], [-103.338263, 34.1864136], [-103.3382461, 34.186398], [-103.3382869, 34.1863679], [-103.3381184, 34.1862114], [-103.3379519, 34.186334], [-103.3380291, 34.1864057], [-103.3380065, 34.1864223], [-103.3381212, 34.1865291], [-103.3381956, 34.1864744], [-103.3382493, 34.1865243], [-103.3383437, 34.1864549], [-103.33829, 34.186405], [-103.3382759, 34.1864152]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f00000099e1f54fa6d559c018bd0974dc17414093aef435a6d559c0426ac999dc174140999cda19a6d559c0cbc39d66dc174140f95ff8d2a5d559c01805c1e3db174140930a197ea6d559c019c341e7da174140418b5bbba3d559c0399270c6d5174140bf870101a1d559c00211e2cad91741402a66ce44a2d559c0dda45824dc17414078d503e6a1d559c05fdf98afdc17414065051ac7a3d559c04c20802fe0174140ac6928ffa4d559c047c5a464de174140465964e0a5d559c064343c07e0174140b093556ca7d559c0e8d610c1dd17414016a4198ba6d559c0cb67791edc17414099e1f54fa6d559c018bd0974dc174140',-103.33818909285715,34.18641253571429)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-10,13.2,-21,5.5,0,6.2)
    flat(s,-10,13.2,-21,5.5,6.2)
    s.walls(-7.6,4.0,5.5,12.9,0,4.8)
    flat(s,-7.6,4.0,5.5,12.9,4.8)
    # Stage 2: openings/features
    s.win(S(-10,-21,13.2,-21),.5,2.2,1.1,4.6,'door')
    for t in (.12,.31,.69,.88): s.win(S(-10,-21,13.2,-21),t,2.25,1.6,5.0)
    for t in (.18,.5,.82): s.win(S(-10,-21,-10,5.5),t,2.0,1.6,5.0); s.win(S(13.2,5.5,13.2,-21),t,2.0,1.6,5.0)
    # Stage 3: materials/refinement
    s.band(-10,13.2,-21,5.5,5.85,6.25,mat='trim',off=.1)
    s.band(-10,13.2,-21,5.5,1.0,1.3,mat='trim',off=.07)
    s.box(-3.5,6.7,-23.2,-21,0,1.1,mat='trim'); s.steps(S(-10,-21,13.2,-21),.5,w=5,top=1.1,n=5)
    s.box(-4.2,-3.2,-22.6,-21.6,1.1,3.2,mat='trim'); s.box(6.4,7.4,-22.6,-21.6,1.1,3.2,mat='trim')
    s.chimney(8,2,6.2,8.0,.9)
    # Stage 5 fix: five-bay SE facade framed in limestone; relief panel; buttresses/lanterns; coping
    for u in (-9.4,-5.0,-0.6,3.8,8.2,12.6): s.box(u-.32,u+.32,-21.3,-20.95,1.2,5.6,mat='trim')
    s.box(-9.7,12.9,-21.32,-20.95,5.35,5.75,mat='trim'); s.box(-9.7,12.9,-21.32,-20.95,1.05,1.4,mat='trim')
    s.box(-0.2,3.4,-21.35,-21.0,5.85,6.35,mat='trim'); s.win(S(-0.2,-21.37,3.4,-21.37),.5,1.1,5.9,6.3,'disc',mat='wall')
    s.box(-4.5,-3.1,-23.0,-21.4,1.1,3.6,mat='trim'); s.box(6.1,7.5,-23.0,-21.4,1.1,3.6,mat='trim')
    s.column(-3.8,-22.2,3.6,4.5,.09,mat='accent'); s.column(6.8,-22.2,3.6,4.5,.09,mat='accent')
    s.win(S(-4.4,-22.2,-3.2,-22.2),.5,.55,4.35,4.9,'disc'); s.win(S(6.2,-22.2,7.4,-22.2),.5,.55,4.35,4.9,'disc')
    s.band(-10,13.2,-21,5.5,6.2,6.6,mat='trim',off=.16)
    s.steps(S(-10,-21,13.2,-21),.5,w=6.5,top=1.1,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/total 7.0m from nomination form, photo proportion and Overture height 7.690439701080322; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
