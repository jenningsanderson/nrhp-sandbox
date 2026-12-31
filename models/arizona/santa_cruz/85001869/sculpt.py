#!/usr/bin/env python3
"""Wise, J. E., Building (85001869), 134 Grande, Nogales.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. 1916 J.E. Wise Building, 2-story brick stucco commercial, flat parapet roof, steel casement facade / 8/1 rear, recessed entry/display + glass block, exaggerated quoins rear; originally two matching buildings, only Smith Building remains (form note); photo narrow Herald facade 2 upper windows, deep blank side. Modelled surviving narrow-front deep block within footprint, not full 120x50ft pair.
MATCH: GERS 9a2e7b77-a2a0-4410-9e7f-f3f12d9b3791 v1 score 90.0 dist 0.0m area 623.1m2 margin 53.2; ['point-in-footprint', 'dist 0.0m']. Anchor=footprint ring vertex-mean, never NRHP point [-110.94167230399995, 31.33441749900004].
Frame: u front width 15m at 64.2deg, v depth 32m, front +v, centre offset (0,0). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001869"; NAME='Wise, J. E., Building'; GERS="9a2e7b77-a2a0-4410-9e7f-f3f12d9b3791"
ANG=64.2; EAVE=7.0; TOTAL=7.5; W=15; D=32; CU=0; CV=0
WALL=[0.8, 0.72, 0.62, 1]; ROOF=[0.45, 0.44, 0.45, 1]; ACCENT=[0.3, 0.27, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-110.94182302,31.33444762)
FOOTPRINTS=[{'gersId': '9a2e7b77-a2a0-4410-9e7f-f3f12d9b3791', 'version': 1, 'outline': [[-110.9419647, 31.3346229], [-110.9420216, 31.3344139], [-110.941875, 31.3343462], [-110.9418151, 31.3344528], [-110.9416555, 31.3343763], [-110.9416062, 31.3344736], [-110.9419647, 31.3346229]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000221f4f2649bc5bc020feabd8a9553f400a08f7144abc5bc0ecd33b269c553f40e17a14ae47bc5bc0b88a6ab697553f404158d7b246bc5bc03e0edeb29e553f404e266e1544bc5bc0b70e69af99553f407eada64643bc5bc01960d50fa0553f40221f4f2649bc5bc020feabd8a9553f40",-110.94182302,31.33444762)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE-0.18,EAVE,mat='roof'); s.band(U0,U1,V0,V1,EAVE-0.55,EAVE+0.25,mat='wall',off=0.08)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    for t in (.3,.7): s.win(F,t,1.6,4.0,6.3,'arch')
    s.win(F,.3,2.6,0.5,3.2); s.win(F,.6,1.2,0.2,3.0,'door')
    s.win(F,.85,1.3,0.5,3.2,mat='trim')
    # stage-5: deep side walls left blank as in photo (no invented side fenestration)
    for t in (.3,.7): s.win(Bk,t,1.1,4.0,6.2,'arch')
    # features/materials refinement
    s.band(U0,U1,V0,V1,6.6,7.15,mat='trim',off=0.12)
    s.box(U0+1,U1-1,V1,V1+0.18,6.15,6.85,mat='accent')
    s.band(U0,U1,V0,V1,3.35,3.6,mat='trim',off=0.09)
    # exaggerated rear quoins (documented): alternating corner blocks, rear corners only
    for cu in (U0,U1):
        for i in range(8):
            wdt=0.55 if i%2==0 else 0.38
            s.box(cu-wdt/2,cu+wdt/2,V0-0.14,V0+0.14,0.3+i*0.8,0.95+i*0.8,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.5m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
