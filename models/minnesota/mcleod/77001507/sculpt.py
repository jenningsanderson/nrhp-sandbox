#!/usr/bin/env python3
"""Hutchinson Carnegie Library (77001507), Main St., Hutchinson. Evidence: 1904 Neo-Classical Carnegie library: one story on high basement, rectangular buff brick+limestone, five-bay front, combination gable/hip asphalt roof crested ridges, full pediment over recessed entry, Roman Doric columns, corner pilasters, limestone sill course/lintels, full entablature. Photos viewed (rear/west: tall windows, chimney, basement windows). MATCH: REJECT point-in 35ff1891 (78.1m2, 9.9x8.2m - too small for five-bay library, likely square structure); choose de2f0e49 score28.3 dist11.7m area234.8m2 15.7x14.9m by size/form convergence, assumptive <=25m identity_held. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at 1.4deg, footprint extent 15.7x14.9m, front per body comments. No procedural generator; explicit dimensions from evidence."""
import math,sys
from pathlib import Path
REF="77001507"; NAME='Hutchinson Carnegie Library'; GERS="de2f0e49-bae7-4083-8d6b-ea3f7e601903"
ANG=1.4; EAVE=6.4; TOTAL=8.8; W=15.65; D=14.92; CU=0.00; CV=0.00
WALL=[0.76, 0.68, 0.52, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.25, 0.28, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-94.37296722,44.88861562)
FOOTPRINTS=[{'gersId':'de2f0e49-bae7-4083-8d6b-ea3f7e601903','version':4,'outline':[[-94.3728658, 44.8885499], [-94.3728703, 44.8886847], [-94.3730687, 44.8886814], [-94.3730641, 44.8885465], [-94.3728658, 44.8885499]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor,footprint_from_wkb,uv_transform,ModelSpec,write_model
PTS=footprint_from_wkb("0103000000010000000500000000338408dd9757c09aaecc00bc7146409509641bdd9757c0507a956bc0714640526a8a5be09757c021c8e64fc0714640f2333f48e09757c0d53c47e4bb71464000338408dd9757c09aaecc00bc714640",-94.37296722,44.88861562)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # centre model on footprint uv bbox centre
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.2,over=0.45)
    s.box(-2.6,2.6,D2-0.2,D2+0.7,0,5.6,mat='wall')  # recessed entry pavilion mass
#S2
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,1.15,2.5,5.4); s.win(F,t,0.9,0.55,1.7)
    s.win(((-2.6,D2+0.7),(2.6,D2+0.7)),0.5,1.7,1.55,4.6,'door')
    for t in (0.18,0.38,0.58,0.78):
        s.win(Lf,t,1.05,2.5,5.4); s.win(Rt,t,1.05,2.5,5.4); s.win(Bk,t,1.05,2.5,5.4)
        s.win(Lf,t,0.85,0.55,1.7); s.win(Rt,t,0.85,0.55,1.7)
#S3
    s.band(-W2,W2,-D2,D2,5.75,6.4,mat='trim',off=0.12)  # entablature
    s.band(-W2,W2,-D2,D2,2.05,2.35,mat='trim',off=0.09)  # sill course
    s.band(-W2,W2,-D2,D2,0,0.5,mat='trim',off=0.08)
    for u in (-W2+0.35,W2-0.35): s.box(u-0.32,u+0.32,D2-0.05,D2+0.22,0.5,5.75,mat='trim')  # corner pilasters
    for u in (-1.9,1.9): s.column(u,D2+0.85,1.55,5.15,0.21)
    s.box(-2.7,2.7,D2+0.35,D2+1.15,5.15,5.5,mat='trim')
    s.prism([(-2.7,D2+1.12),(2.7,D2+1.12),(0,D2+1.12)],5.5,5.5,mat='trim') if False else None
    s.roof_gable(-2.7,2.7,D2+0.3,D2+1.15,5.5,6.35,axis='v',over=0.08)  # entry pediment roof
    s.chimney(W2-2.2,-D2+2.4,7.4,9.5,0.85)
    s.steps(((-2.6,D2+0.7),(2.6,D2+0.7)),0.5,w=3.0,top=1.55,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.8m from nomination form, photo proportion and footprint extent; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
