#!/usr/bin/env python3
"""US Custom House (87001344), Jct. of International and Terrace Sts., Nogales.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. US Custom House 2 stories 130x100ft brick, hip Mexican clay tile roof, 6/6 steel windows, arcade below 2nd level, unique cupola; photo arched arcade front, tile hip, octagonal cupola, 1-story wing left. Footprint 1637m2 includes wing/arcade; modelled main block + wing on modelled walls.
MATCH: GERS be9661e5-5759-4079-86c1-6567fbc0b252 v1 score 58.1 dist 1.9m area 1636.9m2 margin 28.9; ['dist 1.9m', "name-sim 0.80 'US Customs'"]. Anchor=footprint ring vertex-mean, never NRHP point [-110.94303953599996, 31.33324516600004].
Frame: u front width 42m at -13.4deg, v depth 22m, front +v, centre offset (0,0). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="87001344"; NAME='US Custom House'; GERS="be9661e5-5759-4079-86c1-6567fbc0b252"
ANG=-13.4; EAVE=7.6; TOTAL=10.4; W=42; D=22; CU=0; CV=0
WALL=[0.88, 0.8, 0.68, 1]; ROOF=[0.58, 0.3, 0.2, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-110.94333822,31.33309437)
FOOTPRINTS=[{'gersId': 'be9661e5-5759-4079-86c1-6567fbc0b252', 'version': 1, 'outline': [[-110.9430499, 31.333024], [-110.942995, 31.3332187], [-110.9436599, 31.3333554], [-110.9436949, 31.3332313], [-110.943664, 31.333225], [-110.9436852, 31.3331502], [-110.943304, 31.3330717], [-110.9433319, 31.3329726], [-110.9432023, 31.3329459], [-110.9432023, 31.332955], [-110.943148, 31.3329439], [-110.9431213, 31.3330387], [-110.9430499, 31.333024]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000c0bff7ed5abc5bc07ac8940f41553f40a852b3075abc5bc067ea1ad24d553f40fc427eec64bc5bc0ebf18cc756553f40ba394b7f65bc5bc0ea807fa54e553f40679ab0fd64bc5bc0a835cd3b4e553f4008ee9b5665bc5bc0e6a7dd5449553f40e78bbd175fbc5bc01fb9da2f44553f4082f1c28c5fbc5bc0cf763bb13d553f40c4002e6d5dbc5bc058d647f13b553f40c4002e6d5dbc5bc0280af4893c553f406bd26d895cbc5bc017e7b9cf3b553f404eea70195cbc5bc067cd340642553f40c0bff7ed5abc5bc07ac8940f41553f40",-110.94333822,31.33309437)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL-1.2,7,over=0.5)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    for i in range(7):
     t=.1+i*.133; s.win(F,t,2.2,0.3,4.4,'arch'); s.win(F,t,1.2,5.2,7.0)
    for t in (.25,.5,.75): s.win(Rt,t,1.8,0.3,4.2,'arch'); s.win(Bk,t,1.2,5.2,7.0)
    s.win(F,.5,1.8,0.2,3.4,'door')
    # features/materials refinement
    s.cyl(0,0,1.5,TOTAL-1.6,TOTAL-0.2,mat='wall',seg=10); s.cone(0,0,1.9,TOTAL-0.2,TOTAL+0.7,mat='roof',seg=10)
    s.box(U0-9,U0,V0+2,V1-2,0,4.6,mat='wall'); s.box(U0-9.3,U0+0.3,V0+1.7,V1-1.7,4.6,4.9,mat='roof')
    for i in range(3): s.win(((U0-9,V1-2),(U0,V1-2)),.2+i*.3,1.9,0.3,3.8,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.4m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
