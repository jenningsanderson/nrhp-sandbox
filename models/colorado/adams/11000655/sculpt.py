#!/usr/bin/env python3
"""Robidoux, M.J. Lavina, House (11000655), 1615 Galena St., Aurora, Colorado.
Evidence: Section7 (photos embedded): 1913 1.5-story cross-gabled Craftsman brick bungalow, full-width front porch under front gable 4 brick columns stone capitals, herringbone gable brickwork paired windows, divided-light leaded transom windows stone sills, deep eaves knee braces, SE chimney.
MATCH: score48.2 name Robidoux dist9.8; nearer unnamed 114m2 rejected as neighbour/garage.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.1deg, W=18.3m D=11.9m centred CU=0.12 CV=0.13 (footprint extents); front facade E side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000655"; NAME='Robidoux, M.J. Lavina, House'; GERS="ec8a6f77-3976-41dc-8ce0-043e094bf825"
ANG=0.1; EAVE=4.6; TOTAL=8.2; W=18.3; D=11.9; CU=0.12; CV=0.13
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.45, 0.32, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-104.86965924166667,39.74232994166667)
FOOTPRINTS=[
 {'gersId': 'ec8a6f77-3976-41dc-8ce0-043e094bf825', 'version': 1, 'outline': [[-104.8695847, 39.7423747], [-104.8695847, 39.7423851], [-104.8697366, 39.7423848], [-104.8697366, 39.7423689], [-104.8697648, 39.7423688], [-104.8697646, 39.7422855], [-104.8697346, 39.7422855], [-104.8697345, 39.7422772], [-104.8695839, 39.7422775], [-104.869584, 39.7422882], [-104.8695508, 39.7422883], [-104.8695511, 39.7423748], [-104.8695847, 39.7423747]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000087e69546a7375ac05cf0582206df434087e69546a7375ac0d3c4967906df43409748b3c3a9375ac01586127706df43409748b3c3a9375ac0a488b1f105df434091cdfa39aa375ac00fc9daf005df4340fc0d2439aa375ac0c365153603df4340c7cc4fbba9375ac0c365153603df4340fd6ce4baa9375ac0814875f002df434033e83a43a7375ac04087f9f202df4340fe47a643a7375ac0759abb4c03df43407b0d66b8a6375ac00a5a924d03df4340da2ca8b9a6375ac0f1af2f2306df434087e69546a7375ac05cf0582206df4340",-104.86965924166667,39.74232994166667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Bk=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Lf=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Rt=((W2+CU,D2+CV),(-W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.55)
    s.roof_gable(CU+W2-7.5,CU+W2+0.6,CV-D2+1.2,CV+D2-1.2,4.6,7.8,axis='u',over=0.5)
    s.box(CU+W2-2.6,CU+W2+0.4,CV-D2+0.6,CV+D2-0.6,0.45,1.25,mat='wall')
    # STAGE2 openings/features
    s.win(F,0.5,1.5,0.6,3.4,'door')
    for t in (0.22,0.78):
        s.win(F,t,1.9,1.3,3.7)
    for t in (0.42,0.58):
        s.win(F,t,0.85,5.4,6.7)
    for seg in (Lf,Rt):
        for t in (0.3,0.62,0.88):
            s.win(seg,t,1.4,1.4,3.7)
    for t in (0.35,0.65):
        s.win(Bk,t,1.3,1.5,3.6)
    # STAGE3 materials/refinement
    for v in (CV-D2+1.1,CV-1.9,CV+1.9,CV+D2-1.1):
        s.box(CU+W2-0.75,CU+W2-0.05,v-0.42,v+0.42,1.25,4.45,mat='wall')
    s.steps(F,0.5,w=2.6,top=0.6,n=4)
    s.chimney(CU+W2-4.5,CV-D2+1.4,6.4,9.0,0.95)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.85,mat='accent',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 8.2m 1.5-story; Overture 7.6m close to ridge.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
