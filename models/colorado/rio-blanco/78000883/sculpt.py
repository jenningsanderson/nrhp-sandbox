#!/usr/bin/env python3
"""St. James Episcopal Church (78000883), 368 4th St., Meeker.
Evidence: Rectangular stone church gable roof, tower NW corner (wood shingles, bell 1889, double wooden door main entrance at tower base), one-story stone narthex small gable white cut shingles, lancet windows; main gable dominates front; regular rectangular windows stone sills, vestibule secondary entrance gable; east apse/chancel brick addition two small lancets; south three regular windows; buttresses, arched doors/windows. Parish hall separate not modelled.
MATCH: point-in-footprint score90 area353m2 irregular 19.4x26.7m merged church+hall/apse; 201m2 north candidate likely parish hall rejected as primary. Model church nave+tower inside footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.0m at 10deg, v depth 11.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000883"; NAME="St. James Episcopal Church"; GERS="0fc021e1-1338-48ff-94be-22df54b28c78"
ANG=10; EAVE=5.2; TOTAL=8.6; W=20.0; D=11.0; CX=0; CY=0
WALL=[0.68, 0.6, 0.5, 1]; ROOF=[0.52, 0.44, 0.34, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-107.91075912307693,40.0385622)
FOOTPRINTS=[
 {'gersId': '0fc021e1-1338-48ff-94be-22df54b28c78', 'version': 2, 'outline': [[-107.9106733, 40.0386028], [-107.9107226, 40.0386306], [-107.9107445, 40.0387049], [-107.910856, 40.03869], [-107.9108293, 40.0386075], [-107.9108604, 40.038568], [-107.910866, 40.038526], [-107.9108341, 40.0384876], [-107.9107851, 40.0384627], [-107.9107289, 40.0384618], [-107.9106758, 40.038483], [-107.9106486, 40.0385201], [-107.910644, 40.0385636], [-107.9106733, 40.0386028]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e000000c935aa7848fa5ac05bc4c1eff004444099ae714749fa5ac0fbcff5d8f1044440c3a04ca349fa5ac0f4d83b48f404444062d7f6764bfa5ac054573ecbf304444045eff9064bfa5ac0aef02e17f10444402d4e6b894bfa5ac00856d5cbef0444407442e8a04bfa5ac0d905836bee04444039e51b1b4bfa5ac099a66329ed044440c88b964d4afa5ac0d44e8358ec0444406941de6149fa5ac09992f650ec0444408e90268348fa5ac0da39cd02ed0444407cc9101148fa5ac08cde043aee0444401d93c5fd47fa5ac07468eca6ef044440c935aa7848fa5ac05bc4c1eff0044440",-107.91075912307693,40.0385622)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,5.2)
    s.roof_gable(X0,X1,Y0,Y1,5.2,8.6,axis='u',over=0.35)
    # Stage 2: openings/features
    for t in (0.25,0.5,0.75): s.win(F,t,1.05,1.5,4.2,'gothic'); s.win(Bk,t,1.05,1.5,4.2,'gothic')
    s.win(Rt,0.35,0.8,1.8,3.8,'gothic'); s.win(Rt,0.65,0.8,1.8,3.8,'gothic')
    s.win(Lf,0.5,1.2,5.8,7.6,'gothic')
    # Stage 3: materials/refinement
    # NW tower + narthex + apse + buttresses
    s.walls(X0-0.2,X0+3.6,Y1-3.6,Y1+0.2,0,9.6); s.pyramid(X0+1.7,Y1-1.7,2.2,2.2,9.6,12.4)
    s.win(((X0-0.2,Y1+0.2),(X0+3.6,Y1+0.2)),0.5,1.7,0.2,3.2,'door')
    s.win(((X0-0.2,Y1+0.2),(X0+3.6,Y1+0.2)),0.5,1.0,6.4,8.8,'gothic')
    s.walls(X0+3.6,X0+7.2,Y1,Y1+2.2,0,3.6); s.roof_gable(X0+3.6,X0+7.2,Y1,Y1+2.2,3.6,5.0,axis='v',over=0.25)
    s.walls(X1,X1+3.4,CY-2.6,CY+2.6,0,4.4); s.roof_gable(X1,X1+3.4,CY-2.6,CY+2.6,4.4,6.6,axis='u',over=0.25)
    for u in (X0+5,X0+10,X0+15):
        s.box(u-0.35,u+0.35,Y1,Y1+0.7,0,3.8,mat='wall'); s.box(u-0.35,u+0.35,Y0-0.7,Y0,0,3.8,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.6m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
