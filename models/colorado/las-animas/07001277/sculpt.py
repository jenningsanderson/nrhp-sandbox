#!/usr/bin/env python3
"""East Street School (07001277), 206 East St., Trinidad, Colorado.
Evidence: Section 7 + Photo 1 viewed: elongated one-story red brick U-plan school full basement exposed north, concrete foundation variegated brick modified common bond, parapets hide low shed roofs, boarded windows, chimney, courtyard rear.
MATCH: assumptive nearest score31 dist9m 1421m2 U-plan; no alternative <189m flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -68.7deg, W=63.1m D=44.8m centred CU=-0.26 CV=0.1 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07001277"; NAME='East Street School'; GERS="e4971209-464e-4533-8821-d948e6dfb97e"
ANG=-68.7; EAVE=4.6; TOTAL=5.1; W=63.1; D=44.8; CU=-0.26; CV=0.1
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-104.49592682352942,37.17086746470588)
FOOTPRINTS=[
 {'gersId': 'e4971209-464e-4533-8821-d948e6dfb97e', 'version': 4, 'outline': [[-104.4960158, 37.1711485], [-104.4960077, 37.1711318], [-104.4962837, 37.1710465], [-104.4962321, 37.1709406], [-104.4961879, 37.1709543], [-104.4960318, 37.1706338], [-104.4959888, 37.1705456], [-104.4956345, 37.1706552], [-104.4956426, 37.1706719], [-104.4955704, 37.1706943], [-104.4956102, 37.170776], [-104.4959156, 37.1706815], [-104.4959617, 37.1707763], [-104.4959444, 37.1707816], [-104.4960593, 37.1710175], [-104.4958099, 37.1710947], [-104.4958596, 37.1711968], [-104.4960158, 37.1711485]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001200000027D30DB9BE1F5AC03621AD31E89542401C841497BE1F5AC01E2796A5E79542406D42B51CC31F5AC032CC09DAE49542406D2E4844C21F5AC08147AF61E1954240F0CAE48AC11F5AC027CE9BD4E1954240AAB129FCBE1F5AC0CD4B0F54D7954240ABCBCE47BE1F5AC0043D2F70D49542403C11C479B81F5AC038729307D89542404860BD9BB81F5AC0506CAA93D89542406737E96CB71F5AC08B0E924FD99542401924D813B81F5AC08978EBFCDB954240E1E4C814BD1F5AC0204432E4D8954240636424D6BD1F5AC048B76FFFDB95424099A8948DBD1F5AC01861E52BDC9542401B98816FBF1F5AC097C5C4E6E39542401D627259BB1F5AC06C825E6EE6954240175AE729BC1F5AC00597D8C6E995424027D30DB9BE1F5AC03621AD31E8954240",-104.49592682352942,37.17086746470588)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.5,EAVE+0.12,mat='trim',off=0.1)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=12; SB=6
    for i,(h0,h1) in enumerate([(0.9, 4.05)]):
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
    s.chimney(CU,CV,5.1,10.5,1.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.96m ~parapet.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
