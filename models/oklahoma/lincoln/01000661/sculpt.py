#!/usr/bin/env python3
"""Rock Cafe (01000661), 114 W. Main St., Stroud.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 1936-39 tall one-story coursed rubble sandstone cafe, flat roof parapet, tin pent roof wrapping walls, five-bay north facade central entry, large shouldered stone chimney between western windows, corner pilasters with pyramidal concrete caps, painted sign band (photos).
MATCH: score 90.0 dist 0.0m; GERS 8b529fe5-050a-439b-9e03-c239b3cebc29 v2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -8.8..8.8 v -3.0..11.8, front N.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="01000661"; NAME="Rock Cafe"; GERS="8b529fe5-050a-439b-9e03-c239b3cebc29"
ANG=0.00; EAVE=4.4; TOTAL=5.0
U0=-8.8; U1=8.8; V0=-3.0; V1=11.8
WALL=[0.55, 0.42, 0.32, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.22, 0.26, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-96.65450535,35.74874248)
FOOTPRINTS=[{'gersId': '8b529fe5-050a-439b-9e03-c239b3cebc29', 'version': 2, 'outline': [[-96.6544101, 35.7487168], [-96.6544081, 35.7488486], [-96.6546012, 35.7488505], [-96.654604, 35.7486611], [-96.6545048, 35.7486602], [-96.6545039, 35.7487177], [-96.6544101, 35.7487168]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000046be6dae12958c09efbbcf3d5df414033ef82d2e12958c0e4535b45dadf4140087b6efce42958c0f08b4b55dadf41402cf52c08e52958c0c9247e20d4df4140cdc41968e32958c08e68f118d4df4140af665364e32958c0dab749fbd5df4140046be6dae12958c09efbbcf3d5df4140",-96.65450535,35.74874248)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=N,S,W,E
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.55,mat='wall',off=0.09)
    s.win(Lf,0.167,1.05,1.15,3.45)
    s.win(Lf,0.500,1.05,1.15,3.45)
    s.win(Lf,0.833,1.05,1.15,3.45)
    s.win(Rt,0.167,1.05,1.15,3.45)
    s.win(Rt,0.500,1.05,1.15,3.45)
    s.win(Rt,0.833,1.05,1.15,3.45)
    s.win(Bk,0.167,1.05,1.15,3.45)
    s.win(Bk,0.500,1.05,1.15,3.45)
    s.win(Bk,0.833,1.05,1.15,3.45)
    s.win(F,0.5,1.3,0.2,3.1,'door')
    for t in (0.12,0.30,0.70,0.88): s.win(F,t,1.25,1.1,3.1)
    s.chimney(-5.2,V1-0.2,0,6.0,1.15,mat='wall')
    for u in (U0+0.3,U1-0.3):
     s.box(u-0.35,u+0.35,V1-0.35,V1+0.35,0,5.0,mat='wall'); s.pyramid(u,V1,0.55,0.55,5.0,5.65,mat='trim')
    s.box(U0,U1,V1-0.05,V1+0.85,3.65,3.85,mat='roof'); s.box(U0,U1,V0-0.85,V0+0.05,3.65,3.85,mat='roof')
    s.box(U0-0.85,U0+0.05,V0,V1,3.65,3.85,mat='roof'); s.box(U1-0.05,U1+0.85,V0,V1,3.65,3.85,mat='roof')
    s.box(-6.5,6.5,V1+0.02,V1+0.18,4.05,4.65,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 5.0m from nomination form, photo proportion and footprint height 3.5462822914123535.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
