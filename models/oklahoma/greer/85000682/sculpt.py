#!/usr/bin/env python3
"""Greer County Courthouse (85000682), Courthouse Sq., Mangum.
Evidence: 1906 three-story red brick courthouse, granite/limestone trim, elaborate copper dome removed in 1940s (not modelled), ground-floor arches framing windows all around, recessed front entrance with three granite archways and five granite steps, four Ionic stone columns above entrance each side, decorative brick window bays, modillioned stone cornice, partial attic story. Photo viewed (front/side, arched ground floor, columned upper front).
MATCH: Chosen candidate 0 score 90 point-in-footprint area 1096.3m2, main block + west entry projection in outline. Anchor = footprint ring vertex-mean, never NRHP point.
Frame angle 0 deg; explicit dimensions/features from evidence; no procedural generator."""
import math, sys
from pathlib import Path
REF="85000682"; NAME='Greer County Courthouse'; GERS="547fd7bf-9fa4-44f7-be0b-9c51d62b4ee4"
ANG=0; EAVE=13.0; TOTAL=14.6
WALL=[0.56, 0.34, 0.29, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-99.50529203,34.87292605)
FOOTPRINTS=[{'gersId': '547fd7bf-9fa4-44f7-be0b-9c51d62b4ee4', 'version': 2, 'outline': [[-99.5053659, 34.8728772], [-99.5053654, 34.8727593], [-99.5050449, 34.8727602], [-99.5050463, 34.8730916], [-99.5053655, 34.8730907], [-99.505365, 34.8729762], [-99.5053918, 34.8729761], [-99.5053914, 34.8728771], [-99.5053659, 34.8728772]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000df4037ea57e058c047b6a970ba6f4140eb611ee857e058c0d263a593b66f4140be20d8a752e058c00e20329bb66f4140d05db7ad52e058c0c7342e77c16f4140b5c189e857e058c08b78a16fc16f4140c1e270e657e058c0da9722afbd6f4140a92ad95658e058c046d84baebd6f41407fab2b5558e058c0b2f6d26fba6f4140df4037ea57e058c047b6a970ba6f4140",-99.50529203,34.87292605)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.8,22.8,-18.3,18.3,0,EAVE); s.walls(-9.2,-6.8,-5.4,5.5,0,5.2)
    # stage-5: no invented hip roof/dome; flat roof behind modillioned cornice, low set-back partial attic only
    s.box(-6.6,22.6,-18.1,18.1,EAVE,13.45,mat='roof')
    s.walls(1,15,-5.5,5.5,13.45,14.35); s.box(0.8,15.2,-5.7,5.7,14.35,TOTAL,mat='roof')  # partial attic, no dome (removed 1940s)
#STAGE2
    Wf=((-9.2,5.5),(-9.2,-5.4)); Nf=((-6.8,18.3),(22.8,18.3)); Sf=((22.8,-18.3),(-6.8,-18.3)); Ef=((22.8,-18.3),(22.8,18.3))
    for t in (0.2,0.5,0.8): s.win(Wf,t,1.8,0.6,4.4,'arch')
    for i in range(7):
        t=0.09+i*0.135
        s.win(Nf,t,1.7,0.8,4.4,'arch'); s.win(Sf,t,1.7,0.8,4.4,'arch')
        s.win(Nf,t,1.3,6.0,8.6); s.win(Sf,t,1.3,6.0,8.6); s.win(Nf,t,1.3,9.6,12.2); s.win(Sf,t,1.3,9.6,12.2)
    for i in range(6):
        t=0.1+i*0.16; s.win(Ef,t,1.7,0.8,4.4,'arch'); s.win(Ef,t,1.3,6.0,8.6); s.win(Ef,t,1.3,9.6,12.2)
    for t in (0.18,0.38,0.62,0.82): s.win(((-6.8,18.3),(-6.8,-18.3)),t,1.3,6.0,12.2)
#STAGE3
    for v in (-5.2,-4.0,-2.8,-1.6,1.6,2.8,4.0,5.2): s.column(-8.6,v,5.2,11.8,0.3,mat='trim')  # four Ionic columns each side
    s.box(-9.4,-6.6,-6,6,11.8,12.6,mat='trim')  # entablature over entrance columns
    s.roof_gable(-9.4,-6.6,-6,6,12.6,13.7,axis='v',over=0.15)  # front triangular pediment
    s.roof_gable(2,14,17.8,18.8,13.0,14.1,axis='u',over=0.1); s.roof_gable(2,14,-18.8,-17.8,13.0,14.1,axis='u',over=0.1)  # side pediments
    s.brackets(((-6.8,18.45),(22.8,18.45)),12.55,n=16); s.brackets(((22.8,-18.45),(-6.8,-18.45)),12.55,n=16)  # modillions
    s.band(-6.8,22.8,-18.3,18.3,12.55,13.0,mat='trim',off=0.14)
    s.band(-6.8,22.8,-18.3,18.3,4.85,5.2,mat='trim',off=0.09)
    s.steps(Wf,0.5,w=4.2,top=0.8,n=5)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 14.6m from stories in nomination + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
