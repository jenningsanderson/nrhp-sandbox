#!/usr/bin/env python3
"""Jaffa Opera House (72000275), 100-116 W. Main St., Trinidad, Colorado.
Evidence: Nomination read + interior engraving viewed (no exterior photo): two-story brick+sandstone rectangular High Victorian Italianate opera house, front cut sandstone plain brick side/rear, commercial storefronts below hall above.
MATCH: score90 point-in margin58; 1026m2/32x32m opera+commercial block, duplicate 959m2 adjacent rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -61.1deg, W=32.4m D=31.7m centred CU=-0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="72000275"; NAME='Jaffa Opera House'; GERS="5a4d4602-5a36-43e2-a28c-5deb3e86ae54"
ANG=-61.1; EAVE=10.5; TOTAL=11.4; W=32.4; D=31.7; CU=-0.0; CV=0.0
WALL=[0.76, 0.64, 0.5, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='sandstone'
ANCHOR=(-104.50578279999999,37.168191325)
FOOTPRINTS=[
 {'gersId': '5a4d4602-5a36-43e2-a28c-5deb3e86ae54', 'version': 2, 'outline': [[-104.5057138, 37.1683875], [-104.5060274, 37.1682507], [-104.5058518, 37.1679951], [-104.5055382, 37.168132], [-104.5057138, 37.1683875]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000B2086A9D5D205AC011C7BAB88D9542405078BFC062205AC0BA032B3D89954240DB673AE05F205AC0B2310ADD809542403DF8E4BC5A205AC09EB4705985954240B2086A9D5D205AC011C7BAB88D954240",-104.50578279999999,37.168191325)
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
    FB=6; SB=5
    for i,(h0,h1) in enumerate([(0.45, 3.1), (6.25, 9.95)]):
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
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,5.6,6.0,mat='trim',off=0.12)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,9.8,10.5,mat='trim',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 12.87m; eave 10.5 parapet 11.4.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
