#!/usr/bin/env python3
"""Oklahoma Publishing Company Building (78002249), 500 N. Broadway, Oklahoma City.
Evidence: 1909 Oklahoma Publishing Co Building, five-story+basement Batesville marble/limestone, classical, composite capitals with federal eagles on full-height columns NW4+Broadway, entablature/frieze 4th-5th, terra-cotta frieze oval lights, balustrade dividers, copper spandrels, two Broadway entrances with clock/star. Overture name 'Buick Building'.
MATCH: chosen GERS 6779357a-0a34-40f1-a7ad-ad28e8b04898 v3, score 90.0, dist 0.0m, area 1360m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 90.0 over next candidate. awaiting judge
Frame: u axis -1.4deg from east, model 43.4x31.3m centred (4.3,-1.3) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002249"; NAME='Oklahoma Publishing Company Building'; GERS="6779357a-0a34-40f1-a7ad-ad28e8b04898"
ANG=-1.37; EAVE=19.5; TOTAL=21.0; W=43.41; D=31.33; CU=4.34; CV=-1.32
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.82, 0.79, 0.72, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.6, 0.48, 0.34, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51398668,35.47212324)
FOOTPRINTS=[{'gersId': '6779357a-0a34-40f1-a7ad-ad28e8b04898', 'version': 3, 'outline': [[-97.5136957, 35.4722473], [-97.5141743, 35.4722567], [-97.5141767, 35.4721748], [-97.5141827, 35.4719734], [-97.513704, 35.471964], [-97.5136957, 35.4722473]]}]
OUTLINE_UV=[[26.04, 14.34], [-17.36, 14.34], [-17.36, 5.29], [-17.37, -16.98], [26.04, -16.98]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000022e6ed63e06058c0e98f7a9972bc414065bc523be86058c090e854e872bc41405fb76345e86058c067ff4d3970bc4140d12a8e5ee86058c07dcad69f69bc4140c3f4bd86e06058c0d671fc5069bc414022e6ed63e06058c0e98f7a9972bc4140",-97.51398668,35.47212324)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def bays(s,seg,n,w,h0,h1,kind='rect',skip=()):
    for i in range(n):
        if i in skip: continue
        s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th)
    def flat(u0=U0,u1=U1,v0=V0,v1=V1,h=EAVE):
        s.box(u0,u1,v0,v1,h-0.18,h,mat='roof'); s.band(u0,u1,v0,v1,h-0.55,h,mat='trim',off=0.07)
    s.walls(U0,U1,V0,V1,0,EAVE); flat()
    # STAGE2
    for f in range(4):
     lv=4.6+f*3.4; bays(s,F,10,1.8,lv,lv+2.3); bays(s,Bk,10,1.8,lv,lv+2.3); bays(s,Lf,7,1.8,lv,lv+2.3); bays(s,Rt,7,1.8,lv,lv+2.3)
    bays(s,F,8,2.2,0.7,4.0,'arch'); bays(s,Rt,5,2.2,0.7,4.0,'arch')
    s.win(Rt,0.35,2.0,0.1,3.8,'door'); s.win(Rt,0.65,2.0,0.1,3.8,'door')
    # STAGE3
    for i in range(11): s.column(U0+1.5+i*(W-3)/10,V1+0.4,0.6,15.6,0.4)
    s.band(U0,U1,V0,V1,15.6,18.2,mat='trim',off=0.12); s.band(U0,U1,V0,V1,18.8,19.5,mat='accent',off=0.14)
    s.win(Rt,0.5,1.5,5.0,6.5,'disc')  # clock
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
