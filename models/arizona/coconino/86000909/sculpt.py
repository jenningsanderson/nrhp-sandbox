#!/usr/bin/env python3
"""House at 720 Grand Canyon Avenue (86000909), 720 Grand Canyon Ave., Flagstaff.
Evidence: Text not digitized; Photos PDF = inventory form + photo viewed: House at 720 Grand Canyon Ave, Queen Anne 1895-1901, 1.5 stories, 40x35 ft, wood, stone foundation, asbestos-tile wall sheathing, gable roof asphalt shingles, box cornice, 2/2 double-hung wood windows, central/recessed entry 1-lite/3-panel wood door, hip-roof veranda with wood columns and balustrade, jig-cut brackets at porch, east addition 1901-1910. Photo: steep front gable with paired attic windows, full veranda.
MATCH: GERS fa06a709-67c7-495b-8aec-8b39fd9394ea v2 score 36.8 dist 3.2m area 138.4m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 180deg, modelled block 12.0x11.0m centred at (OU,OV)=(0.5,0.5) in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="86000909"; NAME="House at 720 Grand Canyon Avenue"; GERS="fa06a709-67c7-495b-8aec-8b39fd9394ea"
ANG=-180; EAVE=5.2; TOTAL=8.4; W=12.0; D=11.0; OU=0.5; OV=0.5
WALL=[0.76, 0.7, 0.58, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE="stucco"
ANCHOR=(-111.65789298749999,35.199442775)
FOOTPRINTS=[
 {'gersId': 'fa06a709-67c7-495b-8aec-8b39fd9394ea', 'version': 2, 'outline': [[-111.6579037, 35.1994902], [-111.6579096, 35.1995044], [-111.6579793, 35.1994856], [-111.6579309, 35.1993648], [-111.6578667, 35.1993821], [-111.6578735, 35.1993995], [-111.6578221, 35.1994131], [-111.6578581, 35.1995025], [-111.6579037, 35.1994902]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b7da1e181bea5bc0ae6f16e5889941405deedd301bea5bc03db4345c899941407abc35551cea5bc0f00280be88994140c8a1348a1bea5bc09efc27c9849941402868ee7c1aea5bc03374475a85994140ecd973991aea5bc05cab3dec859941408285ddc119ea5bc06e72535e86994140283adc581aea5bc0317c444c89994140b7da1e181bea5bc0ae6f16e588994140",-111.65789298749999,35.199442775)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(U1,U1+3.6,V0+1.0,V1-1.5,0,4.2)
    s.roof_gable(U1,U1+3.6,V0+1.0,V1-1.5,4.2,6.0,axis='v',over=0.25)
    # Stage 2: openings on modelled walls
    s.win(F,0.5,1.25,0.3,2.8,'door')
    s.win(F,0.2,1.1,0.95,2.9,'rect')
    s.win(F,0.8,1.1,0.95,2.9,'rect')
    s.win(Lf,0.3,1.0,0.95,2.9,'rect')
    s.win(Lf,0.65,1.0,0.95,2.9,'rect')
    s.win(Lf,0.45,1.0,3.7,5.0,'rect')
    s.win(Rt,0.3,1.0,0.95,2.9,'rect')
    s.win(Rt,0.65,1.0,0.95,2.9,'rect')
    s.win(Rt,0.45,1.0,3.7,5.0,'rect')
    s.win(Bk,0.35,1.0,0.95,2.9,'rect')
    s.win(Bk,0.65,1.1,0.3,2.7,'door')
    # Stage 3: materials/refinement, documented features
    s.win(F,0.38,0.85,6.0,7.3,'rect'); s.win(F,0.62,0.85,6.0,7.3,'rect')
    s.band(U0,U1,V0,V1,4.95,5.2,mat='trim',off=0.09)
    s.box(U0,U1,V1,V1+2.3,0,0.4,mat='trim')
    s.roof_hip(U0,U1,V1,V1+2.4,3.55,4.45,1.7,over=0.25)
    for t in (0.04,0.36,0.64,0.96):
        s.column(U0+(U1-U0)*t,V1+2.15,0.4,3.55,0.09)
    s.rail(((U0,V1+2.15),(U1,V1+2.15)),0.4,1.2,n=13)
    s.brackets(((U0,V1+2.15),(U1,V1+2.15)),3.5,n=9)
    s.steps(((U0,V1+2.3),(U1,V1+2.3)),0.5,w=2.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.4m from documented stories/form + photo proportion; Overture height 6.327770233154297 not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
