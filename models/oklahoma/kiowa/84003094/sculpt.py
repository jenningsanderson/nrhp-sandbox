#!/usr/bin/env python3
"""Kiowa County Courthouse (84003094), Courthouse Sq., Hobart.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok1-2). 1905 three-story red brick courthouse, basement, rusticated ground floor, large central arched window approx 20 ft high each side with stone eyebrow heading, small round window either side, green wooden sashes, four brick pilasters stone-capped 2nd floor to cornice each side, white stone detailing, dentilled stone cornice, brick parapet with ornamented stone plaque, east section added shortly after; photo viewed.
MATCH: score 90 point-in-footprint, area 601.7, bbox 33.1x23.5 incl east addition, margin over sheriff office candidate; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 33.0m, v north depth 18.2m, centre offset (2.5,-5.9) from anchor; front facade at -v (south) unless noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003094"; NAME="Kiowa County Courthouse"; GERS="d4a710b5-5ab7-445a-bdf8-10a6919d5fd8"
ANG=0.0; EAVE=12.0; TOTAL=13.2; W=33.0; D=18.2; CU=2.5; CV=-5.9
WALL=[0.5, 0.27, 0.2, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.25, 0.38, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-99.09235286,35.02520746)
FOOTPRINTS=[
 {'gersId': 'd4a710b5-5ab7-445a-bdf8-10a6919d5fd8', 'version': 4, 'outline': [[-99.0925074, 35.0252069], [-99.0925067, 35.0250719], [-99.0921446, 35.0250731], [-99.0921454, 35.0252367], [-99.0923103, 35.0252361], [-99.0923106, 35.0252845], [-99.0923522, 35.0252843], [-99.0923519, 35.0252372], [-99.0924498, 35.0252368], [-99.0924497, 35.0252071], [-99.0925074, 35.0252069]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000d56828a4ebc558c01891cdfa398341404cca38a1ebc558c03846578e3583414031e076b2e5c558c0324168983583414085ded1b5e5c558c05994c8f43a8341405fe57569e8c558c0dc16c0ef3a834140bf04b86ae8c558c0404cc2853c834140acad3319e9c558c017cd14843c8341404d8ef117e9c558c04152faf83a83414064e190b2eac558c0ee539ff53a8341409a8125b2eac558c042107bfc39834140d56828a4ebc558c01891cdfa39834140",-99.09235286,35.02520746)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL-0.4,mat='wall')
    # north central projection in footprint outline
    s.walls(0.0,3.9,V1,8.5,0,10.5); s.box(0.0,3.9,V1,8.5,10.5,10.9,mat='wall')
    for seg in (F,Bk):
     s.win(seg,0.5,3.4,4.2,10.3,'arch')
     s.win(seg,0.32,0.9,8.6,9.5,'disc'); s.win(seg,0.68,0.9,8.6,9.5,'disc')
     for t in (0.10,0.22,0.40,0.60,0.78,0.90):
      s.win(seg,t,1.25,1.2,3.6); s.win(seg,t,1.25,5.0,8.4)
     s.win(seg,0.5,2.0,0.1,3.4,'door')
    for seg in (Lf,Rt):
     s.win(seg,0.5,3.0,4.2,10.3,'arch')
     s.win(seg,0.28,0.9,8.6,9.5,'disc'); s.win(seg,0.72,0.9,8.6,9.5,'disc')
     for t in (0.12,0.30,0.70,0.88):
      s.win(seg,t,1.15,1.2,3.6); s.win(seg,t,1.15,5.0,8.4)
    # four stone-capped brick pilasters per elevation
    for f in (0.16,0.36,0.64,0.84):
     u=U0+f*W; v=V0+f*D
     for vv in (V0,V1):
      s.box(u-0.38,u+0.38,vv-0.16,vv+0.16,0,11.2,mat='wall')
      s.box(u-0.48,u+0.48,vv-0.20,vv+0.20,11.2,11.55,mat='trim')
     for uu in (U0,U1):
      s.box(uu-0.16,uu+0.16,v-0.38,v+0.38,0,11.2,mat='wall')
      s.box(uu-0.20,uu+0.20,v-0.48,v+0.48,11.2,11.55,mat='trim')
    # rusticated ground floor: stone string courses
    for h in (1.25,2.5): s.band(U0,U1,V0,V1,h,h+0.16,mat='trim',off=0.05)
    s.band(U0,U1,V0,V1,11.55,12.0,mat='trim',off=0.14)
    s.band(U0,U1,V0,V1,3.9,4.25,mat='trim',off=0.09)
    for seg in (F,Bk): s.steps(seg,0.5,w=2.6,top=0.35,n=2)
    s.box(CU-2.2,CU+2.2,V0-0.15,V0+0.05,12.15,12.95,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.0m/total 13.2m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
