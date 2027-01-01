#!/usr/bin/env python3
"""Aitkin Carnegie Library (82002924), 121 2nd St., NW, Aitkin.
Evidence: 1911 Carnegie library, buff brick one-storey rectangle, elevated basement/stone watertable, concrete foundation, low-pitched hipped red-tile roof with ornamental hip knobs, symmetrical central classical pedimented portico/recessed entry flanked by two sets of three double-hung windows, similar triple windows sides, single rear window. Photo viewed.
MATCH: chosen candidate idx0 score 90.0 dist 0.0m area 299.7m2 margin_vs_other 64.7 sources OpenStreetMap,Microsoft ML Buildings name=Jaques Art Center; footprint 21.2x16.5m at 0deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 21.2m at 0deg, v depth 16.5m, centre offset (1.44,-2.49).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002924"; NAME='Aitkin Carnegie Library'; GERS="8f7b96fb-4bfb-4d45-b493-c30f24103c0b"
ANG=0; EAVE=5.2; TOTAL=7.4; W=21.2; D=16.5; CU=1.44; CV=-2.49
WALL=[0.78, 0.66, 0.48, 1]; ROOF=[0.55, 0.22, 0.16, 1]; ACCENT=[0.85, 0.82, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-93.70936730,46.53318222)
FOOTPRINTS=[{'gersId': '8f7b96fb-4bfb-4d45-b493-c30f24103c0b', 'version': 2, 'outline': [[-93.7093456, 46.5332344], [-93.709427, 46.533234], [-93.7094267, 46.5332048], [-93.7094869, 46.5332045], [-93.7094856, 46.533085], [-93.70921, 46.5330863], [-93.7092113, 46.5332047], [-93.7093453, 46.5332041], [-93.7093456, 46.5332344]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f06316eb656d57c0148d5a064144474090f98040676d57c0c18eff024144474030da3e3f676d57c0fd080d0e40444740301cbe3b686d57c03eca880b40444740e83e4a36686d57c07c7e18213c444740c1ff56b2636d57c00b39002c3c44474009ddcab7636d57c06849360d404447409044d4e9656d57c0ebcb2d0840444740f06316eb656d57c0148d5a0641444740",-93.70936730,46.53318222)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.2,over=0.45)
    # Stage 2: openings/features
    for t in (0.14,0.24,0.34,0.66,0.76,0.86): s.win(F,t,1.15,1.7,4.4)
    s.win(F,0.5,1.7,0.9,3.9,'door')
    for seg in (Lf,Rt):
        for t in (0.32,0.5,0.68): s.win(seg,t,1.15,1.7,4.4)
    s.win(Bk,0.5,1.15,1.7,4.4)
    for t in (0.25,0.75): s.win(F,t,1.3,0.25,1.15)  # basement windows
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0,1.25,mat='trim',off=0.09); s.band(-W2,W2,-D2,D2,4.85,5.2,mat='trim',off=0.1)
    for u in (-1.7,1.7): s.column(u,D2+1.5,0.9,4.9,0.24,mat='trim')
    s.box(-2.5,2.5,D2,D2+1.9,4.9,5.25,mat='trim'); s.pyramid(0,D2+0.95,2.5,0.95,5.25,6.1,mat='roof')
    s.steps(F,0.5,w=2.6,top=0.9,n=4)
    for u,v in ((-W2+1,-D2+1),(W2-1,-D2+1),(-W2+1,D2-1),(W2-1,D2-1)): s.column(u,v,EAVE+0.7,EAVE+1.35,0.16,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 7.4m from nomination form + photo proportion; Overture height 5.614699840545654 noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
