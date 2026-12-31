#!/usr/bin/env python3
"""Mauldin-Hall House (84002930), 501 S. Roselawn Ave., Artesia.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (looking east). Mauldin-Hall 1.5-story cross-gabled Queen Anne artificial stone L-shaped, porch wooden Doric columns curves north side/NW corner, asbestos gable roof fish-scale gable ends two patterns oval bull's-eye windows high gables, flared eaves two brick chimneys dormers east/west, segmental-arch windows smooth lintels/sills, painted yellow white trim, east lean-to.
MATCH: Score 34.1 (>=34), 240m2 ML footprint 5.9m SE of point east side S. Roselawn odd address front west (photo looking east, road evidence). Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at 90deg, v outward to front (+v = front);
model envelope 15.5x13.5m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002930"; NAME='Mauldin-Hall House'; GERS="316384b2-db31-45f6-b7ad-05a102fa89d8"
ANG=90; EAVE=4.4; TOTAL=8.2; W=15.5; D=13.5
OU=0.0; OV=0.0
WALL=[0.8, 0.72, 0.44, 1]; ROOF=[0.46, 0.44, 0.42, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-104.399423325,32.837618025)
FOOTPRINTS=[
 {'gersId': '316384b2-db31-45f6-b7ad-05a102fa89d8', 'version': 4, 'outline': [[-104.3993989, 32.8375347], [-104.3994003, 32.837573], [-104.3993601, 32.837574], [-104.3993627, 32.8376483], [-104.3994136, 32.837647], [-104.3994162, 32.837719], [-104.3995207, 32.8377164], [-104.3995141, 32.8375318]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bc6367c08f195ac0f1e14856346b4040cea046c68f195ac09d819197356b4040f234aa1d8f195ac06dfdf49f356b404081ef91288f195ac066063b0f386b4040f8640ffe8f195ac0d74b5304386b4040871ff70890195ac0711e4e603a6b4040cd2445bf91195ac053a97e4a3a6b40409e7296a391195ac0152ef53d346b4040bc6367c08f195ac0f1e14856346b4040",-104.399423325,32.837618025)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0+1.8,U1-1.8,V0+2,V1-2.2,0,EAVE)
    s.roof_gable(U0+1.8,U1-1.8,V0+2,V1-2.2,EAVE,TOTAL,axis='v',over=0.55,gable='roof')  # fish-scale gable ends
    s.roof_gable(U0+1.8,U1-1.8,OV-3,OV+3,EAVE-0.4,TOTAL-0.8,axis='u',over=0.5,gable='roof')
    s.prism([(U0,V1-2.2),(U1,V1-2.2),(U1-0.6,V1-0.7),(OU+3.4,V1-0.05),(OU,V1+0.25),(OU-3.4,V1-0.05),(U0+0.6,V1-0.7)],0,0.4,mat='trim',cap='trim')  # curved porch floor
    CF=((U0+1.8,V1-2.2),(U1-1.8,V1-2.2))
    s.win(CF,0.42,1.35,0.2,2.82,'arch')
    for t in (0.16,0.68,0.86): s.win(CF,t,1.35,1.08,2.78,'arch')  # segmental-arch: wide, shallow
    s.win(CF,0.5,0.8,5.6,6.5,'disc')
    Lf=((U0+1.8,V0+2),(U0+1.8,V1-2.2)); Rt=((U1-1.8,V1-2.2),(U1-1.8,V0+2)); Bk=((U1-1.8,V0+2),(U0+1.8,V0+2))
    for t in (0.3,0.6):
        s.win(Lf,t,1.32,1.08,2.78,'arch'); s.win(Rt,t,1.32,1.08,2.78,'arch'); s.win(Bk,t,1.32,1.08,2.78,'arch')
    for cu,cv in ((U0+0.9,V1-0.85),(OU-3.4,V1-0.3),(OU,V1),(OU+3.4,V1-0.3),(U1-0.9,V1-0.85)):
        s.column(cu,cv,0.4,3.3,0.13)  # Doric columns following the porch curve
    s.prism([(U0-0.15,V1-2.35),(U1+0.15,V1-2.35),(U1-0.45,V1-0.55),(OU+3.5,V1+0.12),(OU,V1+0.42),(OU-3.5,V1+0.12),(U0+0.45,V1-0.55)],3.3,3.62,mat='roof',cap='roof')  # curved porch roof
    s.rail(((U0+0.9,V1-0.8),(OU-3.4,V1-0.25)),0.45,1.25,n=5)
    s.rail(((OU-3.4,V1-0.25),(OU+3.4,V1-0.25)),0.45,1.25,n=9)
    s.rail(((OU+3.4,V1-0.25),(U1-0.9,V1-0.8)),0.45,1.25,n=5)
    s.dormer(U0+1.8,OV,'W',5.0,w=1.6,h=1.5,depth=1.5)  # west dormer
    s.dormer(U1-1.8,OV,'E',5.0,w=1.6,h=1.5,depth=1.5)  # east dormer
    s.chimney(OU,OV+2.7,6.6,8.85,0.7,mat='wall')  # brick chimneys on the main ridge, grounded
    s.chimney(OU,OV-2.7,6.6,8.85,0.7,mat='wall')
    s.band(U0+1.8,U1-1.8,V0+2,V1-2.2,2.78,2.95,mat='trim',off=0.09)  # smooth lintel course
    s.band(U0+1.8,U1-1.8,V0+2,V1-2.2,0.88,1.08,mat='trim',off=0.09)  # sill course
    s.win(Lf,0.5,0.75,5.5,6.35,'disc'); s.win(Rt,0.5,0.75,5.5,6.35,'disc')  # bull's-eyes, side gables
    s.steps(F,0.42,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 stories cross-gable from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # explicit baseColorFactor on every material
if __name__=="__main__":
    main()
