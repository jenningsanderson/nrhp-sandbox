#!/usr/bin/env python3
"""Acord, John, House (84002891), W. Main St., Artesia.
Evidence read/viewed: Nomination Text NOT digitized; Photos PDF viewed (looking southeast + south). John Acord House, Artificial Stone Houses of Artesia: 1.5-story rock-face artificial stone, cross-gable/hipped roof, large front dormer, porch across front slender columns, chimney, bay/side gable shingled, pergola/carport right in photo (later, not modelled as historic mass). Name in Overture Acord-Wheatley House.
MATCH: Score 50.4 (>=34), 239m2 footprint named The Acord-Wheatley House 5.9m from point W. Main St — name convergence. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 0deg, v outward to front (+v = front);
model envelope 17.0x14.0m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002891"; NAME='Acord, John, House'; GERS="d52aede5-8c8d-40a3-a6ae-3d882f7ebbf1"
ANG=0; EAVE=4.2; TOTAL=7.6; W=17.0; D=14.0
OU=0.0; OV=0.0
WALL=[0.74, 0.7, 0.64, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-104.4063590125,32.8419134875)
FOOTPRINTS=[
 {'gersId': 'd52aede5-8c8d-40a3-a6ae-3d882f7ebbf1', 'version': 4, 'outline': [[-104.4062678, 32.8419882], [-104.4064034, 32.8419902], [-104.4064034, 32.8419706], [-104.4064305, 32.8419685], [-104.4064354, 32.8418349], [-104.4063319, 32.8418318], [-104.4063331, 32.8418608], [-104.4062666, 32.8418629]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000be9aa84a001a5ac0184ff344c66b4040edfe6783021a5ac0b846ba55c66b4040edfe6783021a5ac0c5984fb1c56b4040346612f5021a5ac08fe1b19fc56b4040f3bb9f09031a5ac0d310fa3ec16b404094748357011a5ac0cdddf824c16b404011f28b5c011a5ac067e43d18c26b4040411da045001a5ac09d9bdb29c26b4040be9aa84a001a5ac0184ff344c66b4040",-104.4063590125,32.8419134875)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0+1.5,U1-1.5,V0+2,V1-2.2,0,EAVE)
    s.roof_gable(U0+1.5,U1-1.5,V0+2,V1-2.2,EAVE,TOTAL,axis='u',over=0.5)
    s.roof_gable(OU-2.9,OU+2.9,V0+2,V1-2.2,EAVE-0.4,TOTAL-1.25,axis='v',over=0.35)  # cross-gable reduced behind dormer
    s.box(U0,U1,V1-2.2,V1,0,0.4,mat='trim')  # open front porch floor (was solid wall)
    CF=((U0+1.5,V1-2.2),(U1-1.5,V1-2.2))
    s.win(CF,0.42,1.2,0.2,2.85,'door')
    for t in (0.16,0.66,0.84): s.win(CF,t,1.05,1.0,2.85)
    Lf=((U0+1.5,V0+2),(U0+1.5,V1-2.2)); Rt=((U1-1.5,V1-2.2),(U1-1.5,V0+2)); Bk=((U1-1.5,V0+2),(U0+1.5,V0+2))
    for t in (0.3,0.6):
        s.win(Lf,t,1.0,1.0,2.85); s.win(Rt,t,1.0,1.0,2.85); s.win(Bk,t,1.0,1.0,2.85)
    s.box(U1-1.5,U1-0.6,OV-1.7,OV+1.7,0,3.5,mat='wall')  # side bay, grounded and heightened
    s.roof_hip(U1-1.5,U1-0.6,OV-1.7,OV+1.7,3.5,4.25,0.45,over=0.2)  # shingled bay cap
    s.win(((U1-0.6,OV-1.7),(U1-0.6,OV+1.7)),0.5,1.7,1.0,2.95)
    s.win(((U1-1.5,OV+1.7),(U1-0.6,OV+1.7)),0.5,0.65,1.05,2.9)  # angled bay side sash
    s.dormer(OU,V1-2.8,'N',4.35,w=4.7,h=2.35,depth=2.3)  # large front dormer at photo scale
    for t in (0.3,0.7): s.win(((OU-2.35,V1-2.8),(OU+2.35,V1-2.8)),t,1.15,4.75,6.35)  # paired dormer sash
    for i in range(6): s.column(U0+0.8+i*(W-1.6)/5,V1-0.35,0.4,3.1,0.11)  # slender porch columns, now visible
    s.rail(((U0+0.5,V1-0.32),(U1-0.5,V1-0.32)),0.45,1.25,n=15)
    s.box(U0-0.15,U1+0.15,V1-2.35,V1+0.15,3.1,3.45,mat='roof')
    s.band(U0+1.5,U1-1.5,V0+2,V1-2.2,0.75,0.95,mat='trim',off=0.07)
    s.chimney(OU+3.8,OV,6.7,8.3,0.65,mat='wall')
    s.steps(F,0.42,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories + dormer from photos.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
