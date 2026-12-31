#!/usr/bin/env python3
"""St. John's Episcopal Church (77000234), 175 E. Oak St., Globe.
Evidence: Stone Episcopal church, steep front gable with cross, tall Gothic-arched stained-glass window in gable facade, side Gothic windows, lower gabled parish wing, small entry porch. Text PDF scanned/illegible in extraction; photos viewed.
MATCH: Named candidate score 50.0 dist 15.0m area 237.0m2; near-duplicate 237.1m2 outline adjacent noted. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.4m at 22.1deg, v depth 18.9m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="77000234"; NAME="St. John's Episcopal Church"; GERS="1298a7cb-2b50-4724-8f46-0fe7e6f9fa1f"
ANG=22.1; EAVE=5.2; TOTAL=8.8; W=16.4; D=18.9
WALL=[0.6, 0.55, 0.48, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.25, 0.2, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-110.78639482,33.39641935)
FOOTPRINTS=[{'gersId':'1298a7cb-2b50-4724-8f46-0fe7e6f9fa1f','version':2,'outline':[[-110.7863832, 33.3963347], [-110.7863845, 33.3963373], [-110.7862917, 33.3963689], [-110.7863248, 33.3964365], [-110.7863059, 33.396443], [-110.7863362, 33.3965049], [-110.7863551, 33.3964985], [-110.7863677, 33.3965242], [-110.7864682, 33.3964899], [-110.7864556, 33.3964642], [-110.7864736, 33.3964581], [-110.7864433, 33.3963961], [-110.7864253, 33.3964023], [-110.7864117, 33.3963744], [-110.7864555, 33.3963595], [-110.7864348, 33.3963171], [-110.7863832, 33.3963347]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000ed87331a54b25bc08e626f18bbb240403465a71f54b25bc0acd73e2ebbb2404071276c9a52b25bc064535337bcb240402902412553b25bc06938656ebeb24040b849fbd552b25bc033ddeba4beb240404caa115553b25bc0141a2dacc0b24040bd6257a453b25bc0df347d76c0b240405e8830d953b25bc04a89134ec1b240400496b77e55b25bc0dfd8582ec0b240406370de4955b25bc07484c256bfb24040b6ca5d9555b25bc0fddd9623bfb24040226a471655b25bc087e17e1bbdb24040cf0fc8ca54b25bc09347814fbdb24040462cbd9154b25bc05e7c7665bcb240409910734955b25bc0befa78e8bbb24040ec9ba0f254b25bc03baccb84bab24040ed87331a54b25bc08e626f18bbb24040",-110.78639482,33.39641935)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: narrow nave + lower parish wing, entry porch, no chimney
    s.walls(-5.5,0.5,-8.5,7.0,0,EAVE)
    s.roof_gable(-5.5,0.5,-8.5,7.0,EAVE,TOTAL,axis='v',over=0.32)  # steep nave gable
    s.walls(0.5,8.2,-6.0,4.0,0,3.7)  # lower parish wing
    s.roof_gable(0.5,8.2,-6.0,4.0,3.7,5.9,axis='u',over=0.3)
    Fn=((-5.5,7.0),(0.5,7.0))
    s.win(Fn,0.5,1.5,1.4,6.9,'gothic')  # tall stained-glass gable window
    s.win(Fn,0.5,1.1,0.12,2.5,'door')
    for t in (0.18,0.42,0.66,0.88):
        s.win(((-5.5,-8.5),(-5.5,7.0)),t,0.95,1.2,4.7,'gothic')
    Fp=((0.5,4.0),(8.2,4.0))
    for t in (0.25,0.55,0.85):
        s.win(Fp,t,0.95,1.0,3.1,'gothic')
    s.win(((8.2,4.0),(8.2,-6.0)),0.5,0.95,1.0,3.1,'gothic')
    # small entry porch in front of nave door
    s.walls(-3.7,-1.3,7.0,9.35,0,2.75)
    s.roof_gable(-3.7,-1.3,7.0,9.35,2.75,3.85,axis='v',over=0.18)
    s.win(((-3.7,9.35),(-1.3,9.35)),0.5,1.05,0.12,2.45,'door')
    s.box(-0.07-2.5,0.07-2.5,6.93,7.07,TOTAL-0.2,TOTAL+0.9,mat='trim')
    s.box(-0.42-2.5,0.42-2.5,6.93,7.07,TOTAL+0.35,TOTAL+0.5,mat='trim')  # gable cross
    s.steps(((-3.7,9.35),(-1.3,9.35)),0.5,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.8m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
