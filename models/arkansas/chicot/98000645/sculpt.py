#!/usr/bin/env python3
"""First Baptist Church (98000645), AR 159 S, 1 mi. S of Eudora, Eudora.
Evidence: First Baptist Church rebuilt 1946 (orig. 1900), white-painted wood-frame on brick/concrete piers, composition-shingled cross-gable roof with short gable-roof bell tower, solitary interior brick chimney near southwest corner, north front entrance vestibule with end gable below main roof, centered double-leaf doors with concrete steps flanked by two small 3/1 windows, rectangular louvered vent on bell tower above vestibule ridge, west elevation 3/1 vestibule + 1/1 nave + two 1/1 cross-gable + door into hipped-roof rear section, south rear 1/1 windows (single, triple group, single).
MATCH: REASSIGNED by exact name: chosen named 'First Baptist Church' footprint 348.2m2, 10.8x32.1m, 134.3m from NRHP point (score 25.0 name-sim 1.00); nearest candidate (224.8m2, 26.6m, unnamed) explicitly rejected. identity_held for point offset, name convergence strong.
Frame: u along front facade at -11.3deg, front at +v, W=10.8m D=32m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98000645"; NAME="First Baptist Church"; GERS="ea85657a-cc31-49b6-9942-9b921335dfed"
ANG=-11.3; EAVE=4.3; TOTAL=7.2; W=10.8; D=32
U0=-5.4; U1=5.4; V0=-16; V1=16
WALL=[0.88, 0.87, 0.82, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.32, 0.36, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-91.27039812,33.09065258)
FOOTPRINTS=[
 {'gersId': 'ea85657a-cc31-49b6-9942-9b921335dfed', 'version': 2, 'outline': [[-91.2703749, 33.0905006], [-91.2703073, 33.0907855], [-91.2704213, 33.0908045], [-91.270489, 33.0905197], [-91.2703749, 33.0905006]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000314a86d24dd156c05aa20e86958b4040af57fdb64cd156c0bbb9f8db9e8b404013e923954ed156c031ea5a7b9f8b4040603b18b14fd156c066924726968b4040314a86d24dd156c05aa20e86958b4040",-91.27039812,33.09065258)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing

    s.walls(U0,U1,V0+6,V1-4,0,EAVE)  # nave
    s.roof_gable(U0,U1,V0+6,V1-4,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(U0-1.2,U1+1.2,V0+2,V0+10,0,3.9)  # cross-gable section
    s.roof_gable(U0-1.2,U1+1.2,V0+2,V0+10,3.9,6.4,axis='u',over=0.35)
    s.walls(U0,U1,V0-2,V0+4,0,3.6)  # hipped rear section
    s.roof_hip(U0,U1,V0-2,V0+4,3.6,5.2,inset=3.2,over=0.3)
    s.walls(-3.4,3.4,V1-4,V1+0.5,0,3.7)  # entrance vestibule
    s.roof_gable(-3.4,3.4,V1-4,V1+0.5,3.7,5.4,axis='v',over=0.3)
    s.walls(-1.5,1.5,V1-4.5,V1-1.5,5.0,7.6)  # short bell tower
    s.roof_gable(-1.5,1.5,V1-4.5,V1-1.5,7.6,8.7,axis='v',over=0.25)
    # Openings/features

    s.win(((-3.4,V1+0.5),(3.4,V1+0.5)),0.5,1.9,0.25,2.8,'door')
    for t in (0.16,0.84): s.win(((-3.4,V1+0.5),(3.4,V1+0.5)),t,0.85,1.1,2.6)
    for seg in (Lf,Rt):
        for t in (0.3,0.55,0.8): s.win(seg,t,1.0,1.2,3.4)
    for t in (0.18,0.42,0.5,0.58,0.82): s.win(Bk,t,1.0,1.2,3.2)
    s.win(Lf,0.12,1.1,0.25,2.6,'door')
    # Materials/refinement

    s.win(((-1.5,V1-1.5),(1.5,V1-1.5)),0.5,1.1,6.1,7.3)  # louvered bell-tower vent
    s.chimney(U0+0.8,V0+3,4.6,6.6,0.75)  # SW interior brick chimney
    s.band(U0,U1,V0+6,V1-4,4.05,4.3,mat='trim',off=0.07)
    s.steps(((-3.4,V1+0.5),(3.4,V1+0.5)),0.5,w=2.8,top=0.5,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 7.2m from nomination form, story count and photo proportion; Overture height used only as sanity check where noted.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder/not separately digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
