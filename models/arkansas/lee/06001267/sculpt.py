#!/usr/bin/env python3
"""Marianna National Guard Armory (06001267), 45 W. Mississippi St., Marianna, Arkansas.
Evidence: 1929 two-story blond-brick Art Deco armory, front (north) section with pilastered central door, NATIONAL GUARD ARMORY concrete course, diamond brickwork, 1/1 hopper windows (front: five + door + two pairs per floor pattern), rear barrel-vaulted drill section, shed-roofed south section, east gable-roofed senior-center entrance. Photo in Text PDF viewed (NE view); Photos PDF is placeholder PNG.
MATCH: REJECTED nearest c22bc93e (score 38.1, 1.9m, 25.9x19.5m): too shallow for front+barrel+shed sections and 93ft-frontage x 134.5ft-deep lot at SE corner Mississippi/Church (Encyclopedia of Arkansas). Chosen 8b6340ad score 23.2, dist 16.8m, 653m2, 23.5x32.4m fits lot/frontage/depth. identity_held: reassignment by size/lot convergence, NPS point falls south of chosen footprint.
Frame: u width 23.5m at 0deg, v depth 32.4m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06001267"; NAME="Marianna National Guard Armory"; GERS="8b6340ad-6c3b-425f-888d-d782ce5dcac2"
ANG=0; EAVE=7.5; TOTAL=8.6; W=23.5; D=32.4
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-90.75897248,34.77329042)
FOOTPRINTS=[
 {'gersId': '8b6340ad-6c3b-425f-888d-d782ce5dcac2', 'version': 4, 'outline': [[-90.7589768, 34.7734055], [-90.7591216, 34.7734041], [-90.7591175, 34.7731111], [-90.75886, 34.7731136], [-90.7588622, 34.77327], [-90.758932, 34.7732693], [-90.7589334, 34.7733751], [-90.7589763, 34.7733747], [-90.7589768, 34.7734055]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000e9b6d1393b056c0f58590f3fe624140fb6bc37295b056c0d10bd2e7fe6241409014916195b056c05956f54df5624140868f882991b056c0e20bee62f5624140ebcac23291b056c02c7de882fa624140d3f8855792b056c01b40097dfa624140e535655d92b056c037058df4fd6241401abc541193b056c0e30632f1fd6241400e9b6d1393b056c0f58590f3fe624140",-90.75897248,34.77329042)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,4.5,D2,0,7.5); s.box(-W2,W2,4.5,D2,7.5,7.9,mat='trim')
    s.walls(-W2,W2,-D2+3,4.5,0,6.0); s.roof_gable(-W2,W2,-D2+3,4.5,6.0,8.6,axis='v',over=0.3)
    s.walls(-W2,W2,-D2,-D2+3,0,4.2); s.roof_shed_v(-W2,W2,-D2,-D2+3,4.2,5.0)
    F=((-W2,D2),(W2,D2)); E=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
    for t in (0.08,0.18,0.28,0.38,0.48,0.72,0.8,0.9,0.97):
     s.win(F,t,0.95,1.2,3.0); s.win(F,t,0.95,4.4,6.4)
    s.win(F,0.6,1.5,0.2,3.2,'door'); s.win(F,0.6,1.7,4.4,6.4)
    for seg in (E,Wf):
     for t in (0.72,0.8,0.88,0.96):
      s.win(seg,t,0.95,1.2,3.0); s.win(seg,t,0.95,4.4,6.4)
     for t in (0.18,0.28,0.52,0.6): s.win(seg,t,0.95,1.6,3.8)
    s.win(E,0.42,1.8,0.2,3.0,'door')
    s.box(-2.2,2.2,D2,D2+0.25,6.55,7.15,mat='trim')
    for u in (-1.5,4.6): s.box(u-0.35,u+0.35,D2,D2+0.3,0,7.5,mat='trim')
    s.box(-W2,W2,D2,D2+0.12,3.35,4.25,mat='accent')
    s.roof_gable(W2,W2+2.2,-1.8,1.8,3.3,4.6,axis='u',over=0.2)
    for u in (W2+2.0,):
     for v in (-1.5,1.5): s.column(u,v,0,3.3,0.14)
    s.band(-W2,W2,4.5,D2,7.05,7.35,mat='trim',off=0.08); s.steps(((-W2,D2),(W2,D2)),0.6,w=2.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 8.6m from nomination form, story count and photo/text proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
