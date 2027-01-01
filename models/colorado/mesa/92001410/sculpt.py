#!/usr/bin/env python3
"""Hotel St. Regis (92001410), 359 Colorado Ave., Grand Junction, Colorado.
Evidence: Nomination + Photo 1 viewed: Hotel St Regis three-story brick U plan phases 1892-1924 Commercial/Italianate, wood/sheet-metal cornice parapet flat roof, cupola NE corner, angled corner main entrance, evenly spaced windows.
MATCH: score39 dist1m name Saint Regis margin21; 677m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.9deg, W=39.2m D=20.6m centred CU=0.43 CV=0.24 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="92001410"; NAME='Hotel St. Regis'; GERS="adebadb9-d311-4815-b174-997aa9ca9622"
ANG=89.9; EAVE=11.0; TOTAL=12.0; W=39.2; D=20.6; CU=0.43; CV=0.24
WALL=[0.74, 0.6, 0.5, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.88, 0.83, 0.72, 1]; TEXTURE='brick'
ANCHOR=(-108.56639121111111,39.06604904444444)
FOOTPRINTS=[
 {'gersId': 'adebadb9-d311-4815-b174-997aa9ca9622', 'version': 2, 'outline': [[-108.5663869, 39.0658814], [-108.5662749, 39.0658814], [-108.5662746, 39.0662196], [-108.5662883, 39.0662303], [-108.5665131, 39.0662304], [-108.5665135, 39.0658755], [-108.5664416, 39.0658755], [-108.5664413, 39.0661237], [-108.5663867, 39.0661236], [-108.5663869, 39.0658814]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000A0000008018D7AE3F245BC015353DCD6E884340EC0214D93D245BC015353DCD6E8843408DE3D1D73D245BC0562D44E279884340E02648113E245BC08C40063C7A8843405B5029C041245BC02100DD3C7A88434085CFD6C141245BC0C70DBF9B6E88434003C6449440245BC0C70DBF9B6E884340A3A6029340245BC0C97ECCBD76884340EB5800AE3F245BC034BFF5BC768843408018D7AE3F245BC015353DCD6E884340",-108.56639121111111,39.06604904444444)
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
    FB=9; SB=5
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.67, 6.78), (8.33, 10.45)]):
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
    s.cyl(CU+W2-2.6,CV+D2-2.6,2.2,11.0,13.2,mat='trim'); s.cone(CU+W2-2.6,CV+D2-2.6,2.7,13.2,15.0)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,10.3,11.2,mat='trim',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 8.33m below 3-story eave; form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
