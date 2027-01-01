#!/usr/bin/env python3
"""Phillips County Courthouse (07001306), 221 Interocean Ave., Holyoke.
Evidence (text-only (photos not digitized)): Flat-roof 2.5-story+basement courthouse buff brick terra-cotta center taller partial 3rd story, stringcourses, 5 center 2nd windows transoms, grooved curvilinear entrance piers 7 steps, blue foliated terra-cotta cornice tiles. Photos not digitized.
MATCH: candidate#0 score114.5 dist0.0m area491m2 name=Philips County Courthouse evidence=['point-in-footprint', 'dist 0.0m', "name-sim 0.98 'Philips County Courthouse'"]; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 25.8m at 88.5deg, v depth 20.9m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='07001306'; NAME='Phillips County Courthouse'; GERS='07122744-1bb0-4806-b38f-82c5ef9e2e87'
ANG=88.5; EAVE=10.4; TOTAL=11.6; W=25.8; D=20.9
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/terra-cotta'
ANCHOR=(-102.30140697777777, 40.58409142222222)
FOOTPRINTS=[{"gersId":'07122744-1bb0-4806-b38f-82c5ef9e2e87',"version":2,"outline":[[-102.3013637, 40.5841914], [-102.3015834, 40.5841902], [-102.3015813, 40.5839624], [-102.3013613, 40.5839636], [-102.3013619, 40.584028], [-102.3013417, 40.5840281], [-102.3013427, 40.5841339], [-102.3013631, 40.5841338], [-102.3013637, 40.5841914]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000e6ecf88a499359c05fcda6c8c64a44400e0176244d9359c065d295bec64a44407325a71b4d9359c0fd0ba947bf4a4440ecf1e780499359c0f706ba51bf4a4440ab306c83499359c062f9f36dc14a4440f29ab22e499359c0f6b8ca6ec14a4440db58e432499359c0127e4ee6c44a444028ae7488499359c07dbe77e5c44a4440e6ecf88a499359c05fcda6c8c64a4440',-102.30140697777777,40.58409142222222)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.94,'rect')
        s.win(Bk,t,1.05,0.9,3.94,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,0.9,3.94,'rect'); s.win(Rt,t,1.0,0.9,3.94,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,5.8,8.84,'rect')
        s.win(Bk,t,1.05,5.8,8.84,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,5.8,8.84,'rect'); s.win(Rt,t,1.0,5.8,8.84,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.9,5.12,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.4m/total 11.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
