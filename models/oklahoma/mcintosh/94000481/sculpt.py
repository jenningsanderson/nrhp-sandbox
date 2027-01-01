#!/usr/bin/env python3
"""Eufaula Armory (94000481), 48 Memorial Dr., Eufaula.
Evidence read/viewed: 1935-37 WPA Eufaula Armory single-story roughly rectangular 120x140 ft, barrel-roofed drill hall + flat-roofed administrative section south centered, random rusticated sandstone walls, concrete coping, tall narrow multi-pane hopper windows steel frames, Art Deco pilasters/triangular parapets/vertical embrasures, south portal stepped piers, pediment pilasters, carved eagle + Thunderbird plaque over double doors, window groupings of four flanking; photos show stone front, barrel hall behind.
MATCH: point-in-footprint score 90.0 area 1442 m2 37.5x42.4 m = nomination 120x140 ft. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 37.5m at -2.2deg, v depth 42.4m, centre offset (-0.08,2.46) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000481"; NAME="Eufaula Armory"; GERS="ee6a971a-738c-43a5-a53c-e8f2c5b4c2a5"
ANG=-2.2; EAVE=5.6; TOTAL=8.2; W=37.5; D=42.4; CU=-0.08; CV=2.46
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.78, 0.7, 0.56, 1]; TEXTURE="stone"
ANCHOR=(-95.58182423,35.28935829)
FOOTPRINTS=[
 {'gersId': 'ee6a971a-738c-43a5-a53c-e8f2c5b4c2a5', 'version': 4, 'outline': [[-95.5816684, 35.2893268], [-95.5816202, 35.2893252], [-95.5816088, 35.2895657], [-95.5820212, 35.2895787], [-95.5820322, 35.289347], [-95.5819803, 35.2893454], [-95.5819875, 35.2891937], [-95.5816752, 35.2891838], [-95.5816684, 35.2893268]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000077c7180e3ae557c09ced1ba908a541405a6cee4339e557c04ff4af9b08a5414036c41d1439e557c08cc5257d10a5414009e5d8d53fe557c0210f33ea10a54140030efc0340e557c00d198f5209a54140a4da4c2a3fe557c0c01f234509a5414092cb7f483fe557c0c8da954c04a541403c399e2a3ae557c03ac489f903a5414077c7180e3ae557c09ced1ba908a54140",-95.58182423,35.28935829)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1-13,0,5.2)
    s.box(U0,U1,V0,V1-13,5.2,5.45,mat='roof')
    s.walls(CU-9,CU+9,V1-13,V1,0,EAVE); s.box(CU-9,CU+9,V1-13,V1,EAVE,EAVE+.3,mat='roof')
    # barrel drill hall: stepped slabs approximating vault
    for i in range(7):
     vv=V0+2+i*3.6; hh=5.4+2.6*math.sin(math.pi*(i+.5)/7)
     s.box(U0+.4,U1-.4,vv,vv+3.7,5.2,hh,mat='roof')
    AF=((CU-9,V1),(CU+9,V1))
    for t in [.10,.22,.34,.66,.78,.90]: s.win(AF,t,.95,1.5,4.4)
    s.win(AF,.5,1.9,.15,3.3,'door')
    for seg in (Lf,Rt):
     for t in [.18,.38,.62,.82]: s.win(seg,t,.95,1.6,4.5)
    for t in [.15,.35,.65,.85]: s.win(Bk,t,.95,1.6,4.5)
    s.box(CU-2.8,CU+2.8,V1,V1+.8,0,6.5,mat='wall')
    for u in (CU-4.4,CU+4.4): s.box(u-.65,u+.65,V1,V1+.55,0,6.9,mat='wall'); s.pyramid(u,V1+.28,.75,.45,6.9,7.7,mat='accent')
    s.box(CU-1.1,CU+1.1,V1+.8,V1+.95,3.7,4.7,mat='accent')
    s.steps(((CU-2.8,V1+.8),(CU+2.8,V1+.8)),.5,w=3.6,top=.45,n=3)
    # stage-5 fix: stepped portal piers, eagle/Thunderbird plaque, Deco pilasters/triangular parapets, window fours
    for i in range(3):
     s.box(CU-3.5+i*.45,CU+3.5-i*.45,V1+.55+i*.3,V1+1.15+i*.3,0,6.7+i*.55,mat='wall')
    s.box(CU-1.55,CU+1.55,V1+1.55,V1+1.78,3.75,5.15,mat='accent')
    s.win(((CU-1.55,V1+1.8),(CU+1.55,V1+1.8)),.5,1.15,4.05,4.9,'disc')
    for u in (CU-7.6,CU-5.2,CU+5.2,CU+7.6):
     s.box(u-.42,u+.42,V1,V1+.34,0,6.35,mat='wall'); s.pyramid(u,V1+.17,.62,.34,6.35,7.35,mat='accent')
    for t in [.08,.16,.24,.32,.68,.76,.84,.92]: s.win(AF,t,.72,1.45,4.55)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.2m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
