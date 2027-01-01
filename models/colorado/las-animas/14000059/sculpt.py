#!/usr/bin/env python3
"""Emerick, Charles, House (14000059), 1211 Nevada Ave., Trinidad, Colorado.
Evidence: Section 7 read, Photos PDF not digitized (text-only): 1905 one-story asymmetrical rough-faced sandstone 48x32ft, prominent SE tower front-gabled projection hipped roof flared eaves brackets, three hipped dormers, composite shingles, red brick chimney, sandstone sills.
MATCH: score36 dist4m margin2 over 168m2 duplicate; chosen 187m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 1.1deg, W=19.3m D=9.7m centred CU=0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="14000059"; NAME='Emerick, Charles, House'; GERS="ab4bd633-e34b-414c-a78c-279d1e033117"
ANG=1.1; EAVE=3.8; TOTAL=7.0; W=19.3; D=9.7; CU=0.0; CV=0.0
WALL=[0.74, 0.62, 0.48, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='sandstone'
ANCHOR=(-104.510512625,37.179489399999994)
FOOTPRINTS=[
 {'gersId': 'ab4bd633-e34b-414c-a78c-279d1e033117', 'version': 4, 'outline': [[-104.510403, 37.1794472], [-104.5104051, 37.1795348], [-104.5106222, 37.1795316], [-104.5106202, 37.179444], [-104.510403, 37.1794472]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000F0315871AA205AC0ECAD3720F89642408B0D277AAA205AC0383F0FFFFA9642402467BC08AE205AC09D4C37E4FA96424054EB5800AE205AC051BB5F05F8964240F0315871AA205AC0ECAD3720F8964240",-104.510512625,37.179489399999994)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,3.2,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.9, 3.25)]):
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
    s.cyl(CU+W2-2.0,CV+D2-2.0,2.0,0,5.6); s.cone(CU+W2-2.0,CV+D2-2.0,2.4,5.6,8.6)
    s.dormer(CU-3,CV+D2-2.2,'S',4.3,w=1.7,h=1.3,depth=1.6)
    s.chimney(CU-4,CV,5.8,8.0,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 3.96m ~eave; ridge/tower form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
