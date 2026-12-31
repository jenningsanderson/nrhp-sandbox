#!/usr/bin/env python3
"""Creststone School (86000011), Cottonwood St. and Carbonate Ave., Crestone.
Evidence: One-story two-room frame front-gable, projecting gabled vestibule/cloakroom entrance raked blocking head; unusual length 88ft seven bays, front south section 1880s 38x20.5ft cedar pilings, rear north 1901 addition three windows each side; each side seven double-hung 2/2 wood sash rake trim; roof wood shingles now asphalt; ten-foot ceilings, brick chimney; bell tower north dismantled (not modelled), woodshed/outhouses not modelled. Note census name Creststone, text Crestone.
MATCH: score29.6 dist10.4m area196m2 27.6x7.1m matches 88x20.5ft (26.8x6.3m); 124m2 candidate east rejected shorter; assumptive <=25m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 26.8m at 89deg, v depth 6.3m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86000011"; NAME="Creststone School"; GERS="0f824821-9a4e-43fe-93bb-e730aa5b5781"
ANG=89; EAVE=3.9; TOTAL=6.0; W=26.8; D=6.3; CX=0; CY=0
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.6, 0.45, 0.32, 1]; TEXTURE="wood"
ANCHOR=(-105.7000088,37.9965747)
FOOTPRINTS=[
 {'gersId': '0f824821-9a4e-43fe-93bb-e730aa5b5781', 'version': 1, 'outline': [[-105.699967, 37.9966991], [-105.7000475, 37.9966997], [-105.7000506, 37.9964503], [-105.6999701, 37.9964497], [-105.699967, 37.9966991]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000df516342cc6c5ac0f0390bd693ff424061890794cd6c5ac06db713db93ff4240e42208a1cd6c5ac0714bf5ae8bff424062eb634fcc6c5ac0f4cdeca98bff4240df516342cc6c5ac0f0390bd693ff4240",-105.7000088,37.9965747)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,3.9)
    s.roof_gable(X0,X1,Y0,Y1,3.9,6.0,axis='u',over=0.35)
    # Stage 2: openings/features
    for seg in (F,Bk):
        for i in range(7): s.win(seg,(i+0.5)/7,0.95,1.15,3.15)
    s.win(Rt,0.5,1.25,0.25,2.85,'door'); s.win(Rt,0.5,0.9,4.3,5.5); s.win(Lf,0.5,0.9,4.3,5.5)
    # Stage 3: materials/refinement
    s.walls(X1,X1+1.9,CY-1.5,CY+1.5,0,3.5); s.roof_gable(X1,X1+1.9,CY-1.5,CY+1.5,3.5,4.8,axis='u',over=0.22)
    s.win(((X1+1.9,CY-1.5),(X1+1.9,CY+1.5)),0.5,1.2,0.25,2.8,'door')
    s.chimney(CX,CY,5.4,7.0,0.65)
    s.steps(((X1+1.9,CY-1.5),(X1+1.9,CY+1.5)),0.5,w=1.8,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.0m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
