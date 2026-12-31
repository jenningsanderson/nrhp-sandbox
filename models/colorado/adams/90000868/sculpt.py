#!/usr/bin/env python3
"""Harris Park School (90000868), 7200 Lowell Blvd., Westminster, Colorado.
Evidence: Section7+Photos: one-story tan brick school 1892-99 +1926 north addition, truncated hip asphalt roof, square plan 8163sqft, south square tower tapered roof finial, arched entries fanlights, entrance gables half-timbering, 9/9 sash red brick lintels, centre chimney.
MATCH: score90 point-in; footprint 33.8m N-S x 22.6m E-W, south tower at -u end.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.1deg, W=33.8m D=22.6m centred CU=0.0 CV=0.0 (footprint extents); front facade W side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="90000868"; NAME='Harris Park School'; GERS="6e75cd86-9664-4c07-9db7-b8c98a5d26bf"
ANG=89.1; EAVE=4.2; TOTAL=7.8; W=33.8; D=22.6; CU=0.0; CV=0.0
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.6, 0.32, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-105.033967275,39.827629025)
FOOTPRINTS=[
 {'gersId': '6e75cd86-9664-4c07-9db7-b8c98a5d26bf', 'version': 2, 'outline': [[-105.0340961, 39.8277836], [-105.0341026, 39.8274777], [-105.0338384, 39.8274744], [-105.033832, 39.8277804], [-105.0340961, 39.8277836]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f49a68a12e425ac0231521d0f4e9434059edabbc2e425ac0acd50dcaeae94340555689682a425ac07c235faeeae94340bb63b14d2a425ac0892249b5f4e94340f49a68a12e425ac0231521d0f4e94340",-105.033967275,39.827629025)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Bk=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Lf=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Rt=((-W2+CU,-D2+CV),(W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,7.0,over=0.35)
    s.walls(CU-W2-1.2,CU-W2+4.6,CV-3.0,CV+3.0,0,5.6)
    s.pyramid(CU-W2+1.7,CV,3.4,3.5,5.6,7.8)
    # STAGE2 openings/features
    s.win(F,0.5,1.9,0.3,3.4,'arch')
    for t in (0.16,0.84):
        s.win(F,t,1.3,1.1,3.5)
    for seg in (Lf,Rt):
        for t in (0.16,0.34,0.52,0.7,0.88):
            s.win(seg,t,1.4,1.1,3.5)
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.4,1.1,3.5)
    s.win(Rt,0.3,1.7,0.3,3.3,'arch')
    # STAGE3 materials/refinement
    s.chimney(CU+3,CV+2,5.2,7.4,0.9)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.75,4.05,mat='accent',off=0.09)
    s.roof_gable(CU-W2-1.5,CU-W2+1.8,CV-2.8,CV+2.8,3.9,5.4,axis='u',over=0.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m/total 7.8m tower; Overture height 4.67m corroborates.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
