#!/usr/bin/env python3
"""Bross Hotel (15000780), 312 Onarga Ave., Paonia, Colorado.
Evidence: Section7 (photos embedded): 1906 2.5-story Late Victorian brick hotel 30x50ft sandstone foundation, modest gambrel fishscale gables, two-story full-width east porch 5 columns/spindles, segmental-arch 1/1 windows stone sills, off-centre main door transom.
MATCH: score105.3 point-in+name Bross Hotel; text dims+porch modelled in complex outline.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 1.3deg, W=18.4m D=9.1m centred CU=2.0 CV=0.0 (footprint extents); front facade E side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="15000780"; NAME='Bross Hotel'; GERS="489d2a00-9623-4dc8-9057-86ac90d80144"
ANG=1.3; EAVE=6.4; TOTAL=10.2; W=18.4; D=9.1; CU=2.0; CV=0.0
WALL=[0.6, 0.36, 0.3, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-107.59691791666667,38.86886688333333)
FOOTPRINTS=[
 {'gersId': '489d2a00-9623-4dc8-9057-86ac90d80144', 'version': 1, 'outline': [[-107.5967654, 38.8689341], [-107.596968, 38.8689304], [-107.5969719, 38.868921], [-107.5970369, 38.86892], [-107.5970376, 38.8688872], [-107.5970019, 38.8688921], [-107.5969948, 38.8688529], [-107.5969527, 38.868841], [-107.5969617, 38.8687993], [-107.5968219, 38.8688003], [-107.5967511, 38.8688032], [-107.5967511, 38.8688211], [-107.5967654, 38.8689341]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000009918816731e65ac089f08a3b396f43408c3045b934e65ac00740811c396f434062c8a0c934e65ac060e7a6cd386f4340560042da35e65ac0906b43c5386f4340de9e31dd35e65ac0def41db2376f43409709754735e65ac05aa038db376f43407478ad2935e65ac073446392366f434092f0187934e65ac04436902e366f4340bb9dd89e34e65ac0d324c2d0346f434057827b5432e65ac0a3a025d9346f43408896862b31e65ac0805479f1346f43408896862b31e65ac09149a187356f43409918816731e65ac089f08a3b396f4340",-107.59691791666667,38.86886688333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Bk=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Lf=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Rt=((W2+CU,D2+CV),(-W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(CU-W2,CU+W2,CV-D2-0.65,CV-D2+1.6,5.7,6.45,mat='roof')
    s.box(CU-W2,CU+W2,CV+D2-1.6,CV+D2+0.65,5.7,6.45,mat='roof')
    # STAGE2 openings/features
    s.win(F,0.46,1.5,0.5,3.5,'door'); s.win(F,0.5,1.4,4.0,6.3,'door')
    for t in (0.16,0.32,0.68,0.84):
        s.win(F,t,1.15,1.2,3.6,'arch'); s.win(F,t,1.15,4.2,6.3,'arch')
    for seg in (Lf,Rt):
        for t in (0.22,0.46,0.7,0.9):
            s.win(seg,t,1.15,1.3,3.6,'arch'); s.win(seg,t,1.15,4.3,6.3,'arch')
    for t in (0.3,0.7):
        s.win(Bk,t,1.15,1.4,3.6,'arch'); s.win(Bk,t,1.15,4.4,6.3,'arch')
    # STAGE3 materials/refinement
    s.box(CU+W2,CU+W2+3.1,CV-D2,CV+D2,3.65,3.9,mat='trim')
    s.box(CU+W2,CU+W2+3.1,CV-D2,CV+D2,0.25,0.5,mat='trim')
    for v in [CV-D2+0.6+i*2.0 for i in range(5)]:
        s.column(CU+W2+2.85,v,0.5,3.65,0.12); s.column(CU+W2+2.85,v,3.9,6.5,0.1)
    s.rail(((CU+W2+2.95,CV-D2+0.3),(CU+W2+2.95,CV+D2-0.3)),3.9,4.85,n=14)
    s.box(CU+W2+2.75,CU+W2+3.0,CV-1.2,CV+1.2,2.9,3.3,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 10.2m 2.5-story gambrel; no Overture height.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
