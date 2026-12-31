#!/usr/bin/env python3
"""Toltec Lodge (00000812), 228 High St., Prescott.
Evidence: One-story brick Craftsman/Prairie bungalow 33x74ft, broad side front, cross-gabled moderate-pitch wood-shingle roof, deep eaves, partial-width front porch 20x12ft under open-timbered front gable on square brick pillars, grouped casements flanking fixed panes, oak front door, exterior brick chimney. Photos 1-2 viewed.
MATCH: Rejected nearest 88.5m2 (too small for 2754sqft house, likely ancillary); chose 365.8m2 candidate 13.2m, size/orientation convergence with 33x74ft plan plus porch. identity_held assumptive. GERS 45c0bcf7-0cf2-4485-b71e-ae9865e56775 v2 score 26.8 dist 13.2m area 365.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=22.6m at 180deg, v depth 10.1m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000812"; NAME='Toltec Lodge'; GERS="45c0bcf7-0cf2-4485-b71e-ae9865e56775"
ANG=180; EAVE=3.4; TOTAL=5.6; W=22.6; D=10.1; CU=0; CV=0
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.18, 0.2, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.48013054,34.53964039)
FOOTPRINTS=[{'gersId': '45c0bcf7-0cf2-4485-b71e-ae9865e56775', 'version': 2, 'outline': [[-112.4800573, 34.5396607], [-112.4800476, 34.5397397], [-112.480187, 34.5397513], [-112.4801926, 34.5397047], [-112.4802313, 34.5397079], [-112.4802404, 34.5396328], [-112.4801972, 34.5396292], [-112.4802089, 34.5395327], [-112.4800787, 34.5395218], [-112.4800722, 34.5395748], [-112.4800319, 34.5395714], [-112.4800214, 34.5396577], [-112.4800573, 34.5396607]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000030ed4042b91e5cc0deb7109a134541407ea19119b91e5cc02aedc33016454140b83d4162bb1e5cc09bbc129216454140ff31be79bb1e5cc0aeff290b15454140ff00101cbc1e5cc049f2012615454140f30d3b42bc1e5cc0a9ec05b0124541405f68098dbb1e5cc0bbfbd29112454140e12f1cbebb1e5cc0b1cf52680f4541406600039cb91e5cc0523de30c0f45414000aebf80b91e5cc074df7bc9104541405ae2b7d7b81e5cc0b06df6ac104541405498adabb81e5cc06d44e6801345414030ed4042b91e5cc0deb7109a13454140",-112.48013054,34.53964039)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u',over=0.45)
    s.roof_gable(-3.9,3.9,v0,v1,EAVE-0.2,TOTAL-0.45,axis='v',over=0.35)  # cross gable, trimmed overshoot
    # Stage 2 openings/features on modelled walls
    for t in (0.13,0.31,0.69,0.87): s.win(F,t,2.5,0.95,2.75)  # grouped casements flanking fixed panes
    s.win(F,0.5,1.2,0.15,2.6,'door')
    for t in (0.25,0.55,0.85): s.win(Lf,t,1.4,1.0,2.6); s.win(Rt,t,1.4,1.0,2.6)
    for t in (0.2,0.5,0.8): s.win(Bk,t,1.5,1.0,2.6)
    # Stage 3 materials/refinement
    # broad front porch attached to front wall (+v), legible
    s.box(-3.1,3.1,v1,v1+3.6,0,0.35,mat='trim')
    for u in (-2.9,-1.0,1.0,2.9): s.box(u-0.3,u+0.3,v1+3.0,v1+3.6,0.35,3.0,mat='wall')  # square brick pillars, not classical columns
    s.box(-3.3,3.3,v1+3.05,v1+3.55,2.95,3.2,mat='accent')  # open-timbered porch beam
    s.box(-0.14,0.14,v1+3.15,v1+3.45,3.2,4.25,mat='accent')  # king post in open gable
    for i in range(4): s.box(-2.9+i*0.72,-2.35+i*0.72,v1+3.18,v1+3.42,3.2+i*0.24,3.42+i*0.24,mat='accent')  # stepped diagonal braces L
    for i in range(4): s.box(2.35-i*0.72,2.9-i*0.72,v1+3.18,v1+3.42,3.2+i*0.24,3.42+i*0.24,mat='accent')  # stepped diagonal braces R
    s.roof_gable(-3.4,3.4,v1-0.2,v1+3.9,3.0,4.3,axis='v',over=0.25)
    s.chimney(u1-0.2,0,0,6.2,1.05,mat='wall')  # exterior brick chimney proud of end wall
    s.steps(F,0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
