#!/usr/bin/env python3
"""Mille Lacs County Courthouse (77000756), 635 2nd St.SE, Milaca. Evidence: 1923 Renaissance Revival courthouse, 2 storeys on full basement, symmetrical facades, rusticated basement, ashlar Bedford stone over concrete, parapet cap, only projection central north entrance pavilion with urns, carved wreath/swag, high central multi-pane window pilasters/entablature, balustraded balcony, granite base/steps. Photo from northwest viewed. MATCH: Point-in f658aaaf score90 area772.3m2 34.7x21.5m, margin73.6; confident. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at 8.6deg, footprint extent 34.7x23.9m, front per body comments. No procedural generator; explicit dimensions from evidence."""
import math,sys
from pathlib import Path
REF="77000756"; NAME='Mille Lacs County Courthouse'; GERS="f658aaaf-a89e-419b-9f28-ec3e0df315b0"
ANG=8.6; EAVE=11.0; TOTAL=11.9; W=34.73; D=23.92; CU=0.04; CV=-4.76
WALL=[0.74, 0.7, 0.62, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.28, 0.31, 0.36, 1]; TEXTURE="stone"
ANCHOR=(-93.64318996,45.75433292)
FOOTPRINTS=[{'gersId':'f658aaaf-a89e-419b-9f28-ec3e0df315b0','version':1,'outline':[[-93.6432589, 45.7543685], [-93.6434195, 45.7543514], [-93.6433776, 45.75416], [-93.6429362, 45.754207], [-93.6429785, 45.7543996], [-93.6431403, 45.7543824], [-93.6431449, 45.7544036], [-93.6432638, 45.7543909], [-93.6432589, 45.7543685]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor,footprint_from_wkb,uv_transform,ModelSpec,write_model
PTS=footprint_from_wkb("010300000001000000090000001a9760272b6957c0f850a2258fe04640f486fbc82d6957c08d5830968ee04640a7be3d192d6957c0c6f99b5088e04640871ae0dd256957c007b5dfda89e04640fe614b8f266957c0c80e852a90e0464056cfee35296957c0c8563c9a8fe04640b5053a49296957c00afe124c90e04640d8eced3b2b6957c033f389e18fe046401a9760272b6957c0f850a2258fe04640",-93.64318996,45.75433292)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # centre model on footprint uv bbox centre
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.25,EAVE,mat='roof')  # flat roof behind parapet
    s.walls(-3.4,3.4,D2-0.4,D2+1.1,0,EAVE)  # north entrance pavilion
#S2
    for t in (0.07,0.16,0.25,0.34,0.66,0.75,0.84,0.93):
        s.win(F,t,1.25,1.0,3.0); s.win(F,t,1.25,4.2,6.9); s.win(F,t,1.25,7.8,10.2)
        s.win(Bk,t,1.25,4.2,6.9); s.win(Bk,t,1.25,7.8,10.2)
    s.win(F,0.5,2.0,0.35,3.6,'door'); s.win(F,0.5,1.9,5.2,10.0)
    for t in (0.2,0.4,0.6,0.8):
        s.win(Lf,t,1.2,4.2,6.9); s.win(Rt,t,1.2,4.2,6.9); s.win(Lf,t,1.2,7.8,10.2); s.win(Rt,t,1.2,7.8,10.2)
#S3
    s.band(-W2,W2,-D2,D2,10.35,11.0,mat='trim',off=0.18)  # parapet/cornice
    s.band(-W2,W2,-D2,D2,3.45,3.9,mat='trim',off=0.12)
    s.band(-W2,W2,-D2,D2,0,0.65,mat='trim',off=0.14)  # granite base
    s.box(-2.2,2.2,D2+1.0,D2+1.75,4.55,4.8,mat='trim')  # balcony
    s.rail(((-2.2,D2+1.72),(2.2,D2+1.72)),4.8,5.65,n=11)
    for u in (-3.1,3.1): s.cyl(u,D2+0.75,0.34,11.0,11.9,mat='trim')  # urns simplified
    for u in (-1.65,1.65): s.box(u-0.26,u+0.26,D2+0.95,D2+1.22,5.0,10.3,mat='trim')  # pavilion pilasters
    s.box(-2.5,2.5,D2+0.9,D2+1.3,10.3,10.75,mat='trim')
    s.steps(F,0.5,w=3.6,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 11.9m from nomination form, photo proportion and footprint extent; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
