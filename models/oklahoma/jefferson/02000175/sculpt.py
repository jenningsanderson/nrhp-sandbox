#!/usr/bin/env python3
"""First Presbyterian Church (02000175), 124 West Broadway, Waurika.
Evidence: 1908 brick one-story side-tower church, Prairie School touches: wide overhanging boxed eaves, front-gabled asphalt roof, green wood shingles in gable ends and on tower, historic metal tower roof, triple facade window (21/1 flanking 35/1) with transom, narrow double wood doors front and west, 56/4 side windows, brick buttresses, white brick belt course, rear brick apse. Photos PDF not digitized - text-only evidence.
MATCH: Chosen nearest candidate 0 score 25.7 dist 14.3m area 713.9m2; footprint larger than church (merged/north strip), modelled church block+tower within south portion, identity_held. Candidate 1 thin 46x7m strip rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame angle 0 deg; explicit dimensions/features from evidence; no procedural generator."""
import math, sys
from pathlib import Path
REF="02000175"; NAME='First Presbyterian Church'; GERS="cb25c05e-7067-47d9-9a0f-f44b12b39e88"
ANG=0; EAVE=6.2; TOTAL=10.0
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.3, 0.42, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-98.00256533,34.16530655)
FOOTPRINTS=[{'gersId': 'cb25c05e-7067-47d9-9a0f-f44b12b39e88', 'version': 4, 'outline': [[-98.0026617, 34.1653479], [-98.0026429, 34.1653478], [-98.002644, 34.1650759], [-98.0024456, 34.1650754], [-98.0024445, 34.1653473], [-98.0025115, 34.1653475], [-98.0025111, 34.1654551], [-98.0026613, 34.1654555], [-98.0026617, 34.1653479]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000ea9cfa9b2b8058c02c7bb71e2a1541404344204d2b8058c097bbe01d2a154140f661bd512b8058c0cbed03352115414039019711288058c0e32fd2302115414086e3f90c288058c0affdae192a1541404a97fe25298058c0d97c5c1b2a15414021185124298058c06cbaf9a12d154140c01d4d9a2b8058c0bfb854a52d154140ea9cfa9b2b8058c02c7bb71e2a154140",-98.00256533,34.16530655)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6,8,-24,2,0,EAVE); s.roof_gable(-6,8,-24,2,EAVE,TOTAL,axis='v',over=0.7)
    s.walls(-6,-1.5,-24,-19.5,0,8.2); s.pyramid(-3.75,-21.75,2.6,2.6,8.2,TOTAL,mat='accent')  # tower capped at README total 10.0m, green-shingled
    s.cyl(1,3.2,2.4,0,4.8,mat='wall'); s.cone(1,3.2,2.7,4.8,6.2,mat='roof')  # rounded rear apse (stage-5)
#STAGE2
    Sf=((8,-24),(-6,-24)); Ef=((8,-24),(8,2)); Wf=((-6,2),(-6,-24))
    for t in (0.55,0.68,0.81): s.win(Sf,t,1.5,1.6,4.8)
    s.win(Sf,0.14,1.5,0.3,3.2,'door')
    for t in (0.15,0.32,0.49,0.66,0.83): s.win(Ef,t,1.3,1.6,4.8)
    for t in (0.3,0.5,0.7): s.win(Wf,t,1.3,1.6,4.8)
    s.win(Wf,0.88,1.4,0.3,3.2,'door')
    s.win(((-6,-24),(-1.5,-24)),0.5,1.1,6.5,9.5,'arch')
#STAGE3
    s.band(-6,8,-24,2,5.0,5.35,mat='trim',off=0.08)
    for v in (-20,-14,-8,-2): s.box(7.9,8.55,v-0.35,v+0.35,0,5.2,mat='wall')  # east buttresses
    s.box(-5.2,-2.3,-24.15,-23.95,3.4,4.0,mat='accent')  # tower transom panel
    s.box(-6.7,8.7,-24.7,2.7,EAVE-0.35,EAVE,mat='trim')  # wide boxed eaves slab
    for a,b,c,d in [(-1.2,7.2,4.85,5.2),(-1.2,7.2,1.3,1.6),(-1.2,-0.85,1.3,5.2),(6.85,7.2,1.3,5.2)]: s.box(a,b,-24.18,-23.95,c,d,mat='trim')  # unified triple-window surround frame + transom rail
    s.box(-2,4,-24.3,-23.9,5.0,6.1,mat='accent'); s.box(-2,4,1.9,2.3,5.0,6.1,mat='accent')  # green shingles in gable ends
    s.band(-6,-1.5,-24,-19.5,7.3,8.2,mat='accent',off=0.1)  # green shingles on tower upper stage
    s.steps(Sf,0.14,w=2.4,top=0.6,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 10.0m from stories in nomination + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
