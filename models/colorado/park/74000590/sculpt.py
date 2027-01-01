#!/usr/bin/env python3
"""South Park Lager Beer Brewery (74000590), 3rd and Front Sts., Fairplay, Colorado.
Evidence: Nomination + Photo 1 viewed: mid-1870s stone/brick brewery mixed cut/rubble stone facade, medium gable roof extension, plain false front flat stone cap, seven facade windows, chimney, flagpole; now visitor center.
MATCH: assumptive nearest score27 dist13m named Visitor Center 223m2; flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 57.4deg, W=19.5m D=12.8m centred CU=1.6 CV=0.86 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="74000590"; NAME='South Park Lager Beer Brewery'; GERS="197d9bcd-e1d0-4846-bf30-870e2b42da76"
ANG=57.4; EAVE=6.8; TOTAL=8.6; W=19.5; D=12.8; CU=1.6; CV=0.86
WALL=[0.62, 0.52, 0.42, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='stone'
ANCHOR=(-106.0038203,39.2253665375)
FOOTPRINTS=[
 {'gersId': '197d9bcd-e1d0-4846-bf30-870e2b42da76', 'version': 2, 'outline': [[-106.003861, 39.2252995], [-106.0038166, 39.2252777], [-106.0037133, 39.2254037], [-106.0036951, 39.2254259], [-106.0038211, 39.2254879], [-106.0039124, 39.2253765], [-106.0038563, 39.225349], [-106.0038866, 39.2253121], [-106.003861, 39.2252995]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000B62E35423F805AC00F27309DD69C4340A40BFB873E805AC0510251E6D59C4340DB83B5D63C805AC0DEF24707DA9C4340F3695F8A3C805AC0EF1582C1DA9C434039E2DA9A3E805AC065129AC9DC9C43402183CB1940805AC0BB641C23D99C43408C987E2E3F805AC0D9976C3CD89C434021F994AD3F805AC05072E206D79C4340B62E35423F805AC00F27309DD69C4340",-106.0038203,39.2253665375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.25)
    s.box(CU-W2,CU+W2,CV+D2-0.25,CV+D2+0.05,EAVE,TOTAL+0.5,mat='wall')
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=4
    for i,(h0,h1) in enumerate([(0.9, 2.85), (4.4, 6.25)]):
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
    s.chimney(CU-W2+2,CV,7.4,10.2,0.7)
    s.cyl(CU,CV+D2-0.4,0.05,8.6,11.6,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.98m mid; two-story false-front form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
