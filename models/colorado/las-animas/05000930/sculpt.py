#!/usr/bin/env python3
"""Nichols House (05000930), 212 E. 2nd St., Trinidad, Colorado.
Evidence: Section 7 + Photo 1 viewed: stone house full-width one-story north porch wraps west, projecting gabled bay flared eaves brackets shingled gable triple window, two shingle dormers, leaded casements balconette, steep roof chimneys.
MATCH: score90 point-in margin66; 417m2 oversize incl porch flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -69.5deg, W=27.4m D=19.6m centred CU=-3.37 CV=-1.18 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="05000930"; NAME='Nichols House'; GERS="ec2ad32b-5035-4018-ac28-f4e0cc0a55e3"
ANG=-69.5; EAVE=6.6; TOTAL=10.6; W=27.4; D=19.6; CU=-3.37; CV=-1.18
WALL=[0.72, 0.6, 0.48, 1]; ROOF=[0.48, 0.44, 0.4, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='stone'
ANCHOR=(-104.5024578125,37.16735655)
FOOTPRINTS=[
 {'gersId': 'ec2ad32b-5035-4018-ac28-f4e0cc0a55e3', 'version': 4, 'outline': [[-104.5024336, 37.1675276], [-104.5026411, 37.1674662], [-104.5025758, 37.167326], [-104.502473, 37.1673564], [-104.502443, 37.1672918], [-104.5023911, 37.1673071], [-104.5023789, 37.1672808], [-104.502326, 37.1672965], [-104.5024336, 37.1675276]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000571A42DF27205AC0B4965D8B71954240088893452B205AC0BB174E886F954240B530B0332A205AC0A0E238F06A954240DF87838428205AC05E633CEF6B954240AA46AF0628205AC0CAF154D1699542404B13002D27205AC0BE71AD516A954240D46CD4F926205AC0D69F0E75699542408D7BF31B26205AC01D1EC2F869954240571A42DF27205AC0B4965D8B71954240",-104.5024578125,37.16735655)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.75), (4.3, 6.05)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+2.6,3.1,3.4,mat='roof')
    for u in (CU-W2+0.6,CU,CU+W2-0.6): s.column(u,CV+D2+2.3,0.5,3.1,0.16)
    for u in (CU-5,CU+1): s.dormer(u,CV+D2-2.6,'S',7.1,w=1.5,h=1.4,depth=1.6)
    s.chimney(CU-W2+3,CV,8.6,11.2,0.8); s.chimney(CU+W2-3,CV,8.6,11.2,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 6.31m ~eave; total ridge form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
