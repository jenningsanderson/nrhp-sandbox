#!/usr/bin/env python3
"""Jenkins County Courthouse (80001100), Courthouse Sq., Millen.
Evidence: NPS thematic courthouse survey form read; Photos PDF not-digitized placeholder, text-only. Three-story Neoclassical brick, faces west (-u), tetrastyle portico, pediment lunette, 1-story Ionic side porches N/S, bracketed cornice, copper domed clock tower, pedimented clocks, Blind Justice statue on lantern (not a spire). MATCH: score 130 point-in-footprint name exact. Frame u east, v north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001100"; NAME="Jenkins County Courthouse"; GERS="8f75d155-9b95-4f8d-8f4b-66f272ef5b59"
ANG=0; EAVE=12.0; TOTAL=24.0
WALL=[0.62, 0.42, 0.32, 1]; ROOF=[0.45, 0.38, 0.34, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-81.93909465,32.80431956)
FOOTPRINTS=[
 {'gersId': '8f75d155-9b95-4f8d-8f4b-66f272ef5b59', 'version': 3, 'outline': [[-81.939212, 32.8044166], [-81.9393101, 32.8044171], [-81.9393135, 32.8042239], [-81.9392152, 32.8042217], [-81.9392147, 32.8041923], [-81.9390729, 32.8041924], [-81.9390725, 32.8042215], [-81.9389787, 32.8042213], [-81.9389785, 32.8042758], [-81.9389278, 32.8042759], [-81.9389276, 32.8043659], [-81.9389701, 32.804366], [-81.9389703, 32.8044171], [-81.9390692, 32.8044177], [-81.93907, 32.8044432], [-81.9392113, 32.8044446], [-81.939212, 32.8044166]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000b000a60c1c7c54c005ae861ff76640405c131ca81d7c54c0ed6bb823f76640403ecc5eb61d7c54c0ae940acff0664040fef9111a1c7c54c0e41d96bcf0664040091bf9171c7c54c0f618f6c5ef664040d58338c5197c54c08bd8ccc6ef664040ab048bc3197c54c0ba9ee8baf066404000091e3a187c54c0911f3bb9f06640406b494739187c54c06cfb6882f26640408993a064177c54c001bb3f83f2664040f4d3c963177c54c041423976f566404000db0b16187c54c0d6011077f5664040949ae216187c54c0ed6bb823f766404094abb3b5197c54c06ae9c028f7664040e7a90eb9197c54c0abbea9fef76640402762b6091c7c54c0ce38680af8664040b000a60c1c7c54c005ae861ff7664040",-81.93909465,32.80431956)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: three-story massing on footprint projections, hip roof, tower stage
    s.walls(-20.5,11.6,-10.8,10.8,0,EAVE); s.roof_hip(-20.5,11.6,-10.8,10.8,EAVE,14.7,6.2)  # stage-5: less oversized hip
    s.box(-11.4,2.6,10.8,14.6,0,0.35,mat='trim')   # stage-5: OPEN north Ionic porch floor (no solid walls)
    s.box(-11.4,2.6,-14.6,-10.8,0,0.35,mat='trim') # stage-5: OPEN south Ionic porch floor
    s.walls(11.6,15.6,-4.8,5.1,0,9.0); s.roof_hip(11.6,15.6,-4.8,5.1,9.0,10.8,2.2)  # east rear
    s.box(-7.2,-1.2,-3,3,14.6,19.4,mat='wall')  # clock tower
    # Stage 2: openings -- west front, long courtroom windows on long sides
    Wf=((-20.5,10.8),(-20.5,-10.8)); Nf=((-20.5,10.8),(11.6,10.8)); Sf=((11.6,-10.8),(-20.5,-10.8))
    s.win(Wf,0.5,2.0,0.2,3.6,'door')
    for t in (0.16,0.33,0.67,0.84):
        s.win(Wf,t,1.1,1.0,3.8); s.win(Wf,t,1.15,5.2,8.4); s.win(Wf,t,1.15,9.0,11.4)
    s.win(Wf,0.5,1.4,5.2,8.4); s.win(Wf,0.5,1.4,9.0,11.4)
    for seg in (Nf,Sf):
        for t in (0.14,0.28,0.42,0.56,0.70,0.84):
            s.win(seg,t,1.1,1.0,3.8); s.win(seg,t,1.15,6.4,11.2)  # six long courtroom windows
    s.win(((-11,10.8),(2.3,10.8)),0.5,1.7,0.35,3.6,'door')  # side doors on main wall, behind open porches
    s.win(((2,-10.8),(-11.2,-10.8)),0.5,1.7,0.35,3.6,'door')
    for t in (0.3,0.5,0.7):
        s.win(((15.6,-4.8),(15.6,5.1)),t,1.0,1.2,3.8)
        s.win(((15.6,-4.8),(15.6,5.1)),t,1.0,5.4,8.2)
    # Stage 3: west tetrastyle portico + pediment lunette, Ionic side porches, dome+Justice
    for v in (-5.4,-1.8,1.8,5.4):
        s.box(-21.9,-21.1,v-0.45,v+0.45,0,1.1,mat='trim')  # high column bases
        s.column(-21.5,v,1.1,10.6,0.42)
    s.box(-22.1,-20.3,-7.2,7.2,10.6,11.5,mat='trim')
    s.roof_gable(-22.1,-20.3,-7.2,7.2,11.5,13.3,axis='u',over=0.15,gable='trim')
    s.win(((-22.1,-7.2),(-22.1,7.2)),0.5,1.5,11.7,12.9,'arch')  # pediment lunette
    for vsgn in (1,-1):
        for u in (-10.2,-6.5,-2.8,1.2):
            s.column(u,vsgn*14.3,0.3,4.3,0.24)  # one-story Ionic side porch
        s.box(-11.4,2.6,vsgn*13.6 if vsgn>0 else -14.9,vsgn*14.9 if vsgn>0 else -13.6,4.3,4.75,mat='trim')
    s.band(-20.5,11.6,-10.8,10.8,11.55,12.0,mat='trim',off=0.14)  # bracketed cornice band
    s.brackets(((-20.5,10.8),(11.6,10.8)),11.55,n=22)
    s.brackets(((11.6,-10.8),(-20.5,-10.8)),11.55,n=22)
    for seg in (((-7.2,-3),(-1.2,-3)),((-1.2,3),(-7.2,3)),((-1.2,-3),(-1.2,3)),((-7.2,3),(-7.2,-3))):
        s.win(seg,0.5,1.8,16.2,18.6,'disc')  # pedimented clock faces
        s.box(-4.9,-3.5,0,0,18.6,19.0,mat='trim')
    s.band(-7.2,-1.2,-3,3,19.1,19.4,mat='trim',off=0.14)
    s.cone(-4.2,0,3.4,19.4,22.3,mat='roof',seg=16)  # copper-colored dome
    s.cyl(-4.2,0,0.75,22.3,23.0,mat='trim',seg=10)  # lantern
    s.column(-4.2,0,23.0,23.85,0.16,mat='accent')  # Blind Justice figure (scales missing)
    s.box(-4.75,-3.65,-0.09,0.09,23.55,23.72,mat='accent')  # outstretched arms, no scales
    s.steps(((-20.5,10.8),(-20.5,-10.8)),0.5,w=3.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total heights from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
