#!/usr/bin/env python3
"""Gully Homestead (86000022), 200 S. Chambers Rd., Aurora, Colorado.
Evidence: Nomination + Photo 1 viewed: full-width front porch slender columns, three brick chimneys, one-story rear gabled section, wood siding shingle gable, loft windows; stable not modelled.
MATCH: score56 dist9m name margin38; 70m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -1.4deg, W=8.0m D=11.4m centred CU=-0.11 CV=1.12 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86000022"; NAME='Gully Homestead'; GERS="d33cf1d0-7056-4afd-95fe-33e3b194da9d"
ANG=-1.4; EAVE=3.1; TOTAL=5.2; W=8.0; D=11.4; CU=-0.11; CV=1.12
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.45, 0.4, 0.35, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-104.80959015,39.712317033333335)
FOOTPRINTS=[
 {'gersId': 'd33cf1d0-7056-4afd-95fe-33e3b194da9d', 'version': 1, 'outline': [[-104.8095656, 39.7123362], [-104.8095642, 39.7123784], [-104.8096048, 39.7123792], [-104.8096061, 39.712338], [-104.8096372, 39.7123385], [-104.8096388, 39.7122887], [-104.8096371, 39.7122887], [-104.8096375, 39.7122762], [-104.8095503, 39.7122746], [-104.80955, 39.7122851], [-104.8095459, 39.7122851], [-104.8095443, 39.7123357], [-104.8095656, 39.7123362]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000D000000DDFD3BECCF335AC0E36025D52DDB4340CBC05CE6CF335AC03B3025372FDB4340D1ABA690D0335AC0E22CDB3D2FDB434018891A96D0335AC05AD93EE42DDB434000E88B18D1335AC0429770E82DDB4340A7E4411FD1335AC0BAE7AF462CDB434036882018D1335AC0BAE7AF462CDB43405F07CE19D1335AC00D5CD4DD2BDB4340E3BD0FACCF335AC0C06268D02BDB4340849ECDAACF335AC0CCF67C282CDB434019479B99CF335AC0CCF67C282CDB4340724AE592CF335AC0FAA2F3D02DDB4340DDFD3BECCF335AC0E36025D52DDB4340",-104.80959015,39.712317033333335)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=2
    for i,(h0,h1) in enumerate([(0.9, 2.55)]):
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
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+1.9,2.7,2.92,mat='roof')
    for u in (CU-W2+0.4,CU,CU+W2-0.4): s.column(u,CV+D2+1.7,0.35,2.7,0.1)
    s.chimney(CU-W2+0.8,CV,4.2,6.2,0.55); s.chimney(CU+W2-0.8,CV,4.2,6.2,0.55)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story+loft form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
