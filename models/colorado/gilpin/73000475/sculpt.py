#!/usr/bin/env python3
"""Teller House (73000475), Eureka St., Central City.
Evidence (text+photos): Four-story+basement Romanesque Revival brick square-plan hotel, additions back south/west, 2/2 windows plain stone lintels eleven irregular front each upper floor nine west/east, front arcade Roman arches large main door off-center three smaller doors six large windows, one-story assay office west end lighter brick arcade center double door arched window either side roof balcony balustrade, rear irregular additions, central courtyard (not modelled void), promenade balconies removed. Photo 1 historic engraving viewed: 4-story arcaded ground, regular upper bays, cornice, balconies then extant.
MATCH: score110 name-sim0.80 point-in dist0; footprint 43.3x33.1m irregular incl additions/courtyard, main block+assay modelled within, flagged. Overture height 8.32m contradicts 4 stories, not used.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=43.3m at -133.7deg, v=33.1m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000475"; NAME='Teller House'; GERS="7cc4f355-56b3-4172-a658-c7497cf1a449"
ANG=-133.7; EAVE=13.2; TOTAL=14.2; W=43.3; D=33.1
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.8, 0.75, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-105.51336154,39.80084244)
FOOTPRINTS=[
 {'gersId': '7cc4f355-56b3-4172-a658-c7497cf1a449', 'version': 2, 'outline': [[-105.5129964, 39.8009288], [-105.513278, 39.801134], [-105.5135801, 39.8008893], [-105.5135095, 39.8008379], [-105.5135554, 39.8008007], [-105.5134597, 39.8007309], [-105.5134169, 39.8007657], [-105.5133741, 39.8007345], [-105.5132589, 39.8008277], [-105.5131864, 39.8007749], [-105.5129964, 39.8009288]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000cf3ddaeed4605ac05736bdd584e6434067f0f78bd9605ac059db148f8be643401758117fde605ac0b19b638a83e64340dc2bf356dd605ac0dbf236db81e64340caeb7717de605ac0958e28a380e6434018d41286dc605ac0c532a2597ee64340adad8ed2db605ac018a18e7d7fe6434042870a1fdb605ac0b323d5777ee643406178db3bd9605ac08e9da68581e643402030c50bd8605ac0957abbca7fe64340cf3ddaeed4605ac05736bdd584e64340",-105.51336154,39.80084244)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+4,W2,-D2+3,D2,0,EAVE)
    s.box(-W2+4,W2,-D2+3,D2,EAVE,TOTAL,mat='roof')
    s.walls(-W2,-W2+4,-D2+3,D2-6,0,4.4,mat='wall'); s.box(-W2,-W2+4,-D2+3,D2-6,4.4,4.7,mat='roof')
    #STAGE2
    for i in range(9):
        t=0.08+i*0.105
        s.win(((W2,-D2+3),(-W2+4,-D2+3)),t,1.25,0.4,3.7,'arch')
        for h in (5.2,8.4,11.2): s.win(((W2,-D2+3),(-W2+4,-D2+3)),t,1.05,h,h+2.0,'arch')
    for seg in (F,Bk):
        for i in range(6):
            t=0.12+i*0.15
            for h in (5.2,8.4,11.2): s.win(seg,t,1.0,h,h+2.0,'arch')
    s.win(((-W2+4,-D2+3),(W2,-D2+3)),0.58,1.9,0.15,3.8,'door')
    #STAGE3
    for h in (4.25,7.5,10.7,12.85): s.band(-W2+4,W2,-D2+3,D2,h,h+0.42,mat='trim',off=0.13)
    s.rail(((-W2,-D2+3.2),(-W2+4,-D2+3.2)),4.7,5.6,n=8)
    s.brackets(((-W2+4,-D2+3),(W2,-D2+3)),4.35,n=16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.2/total 14.2m four stories inferred; Overture 8.32m rejected.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
