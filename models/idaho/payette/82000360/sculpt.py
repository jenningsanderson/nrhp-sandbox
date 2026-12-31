#!/usr/bin/env python3
"""Palumbo, J. C., Fruit Company Packing Warehouse Building (82000360), 2nd Ave. and 6th St., Payette, Idaho.
Evidence read/viewed: NPS Section 7 + Photos (southwest, east-southeast) viewed. Four-story red-brick fruit packing/warehouse, nearly unfenestrated profile, deep concrete lintels, openings first floor/shallow basement, multi-light shop windows + loading doors south, one-story brick rear addition, barred basement windows south base, plain parapeted sidewalls, gently sloping shed roof, painted banner (lettering not modelled).
MATCH: Chosen 6382ad17 v1 score112.2 point-in named J.C. Palumbo building 859m2 36.8x23.4m; rejected adjacent unnamed warehouse blocks north/south/east.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82000360"; NAME='Palumbo, J. C., Fruit Company Packing Warehouse Building'; GERS="6382ad17-4ee5-422a-85f1-011822289df3"
ANG=0; EAVE=14.6; TOTAL=15.6; W=36.8; D=23.4; CX=-3.7; CY=0.5
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-116.93758066000001,44.07282528)
FOOTPRINTS=[
 {'gersId': '6382ad17-4ee5-422a-85f1-011822289df3', 'version': 1, 'outline': [[-116.9373967, 44.0729355], [-116.9378566, 44.0729355], [-116.9378566, 44.0727242], [-116.9373967, 44.0727242], [-116.9373967, 44.072807], [-116.9373967, 44.0729355]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000003678ba4efe3b5dc0d49b51f3550946409e55b0d7053c5dc0d49b51f3550946409e55b0d7053c5dc05b50ce064f0946403678ba4efe3b5dc05b50ce064f0946403678ba4efe3b5dc0bef561bd510946403678ba4efe3b5dc0d49b51f355094640",-116.93758066000001,44.07282528)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
FS=((-W2+CX,-D2+CY),(W2+CX,-D2+CY)); FN=((W2+CX,D2+CY),(-W2+CX,D2+CY))
FE=((W2+CX,-D2+CY),(W2+CX,D2+CY)); FW=((-W2+CX,D2+CY),(-W2+CX,-D2+CY))

def massing(s):
    s.walls(CX-W2,CX+W2,CY-D2,CY+D2,0,EAVE)
    s.roof_shed_u(CX-W2,CX+W2,CY-D2,CY+D2,15.6,14.2,over=0.15)
    s.walls(CX+6.0,CX+W2,CY+D2,CY+D2+4.6,0,4.4)
    s.box(CX+5.8,CX+W2+0.2,CY+D2-0.2,CY+D2+4.8,4.4,4.8,mat='roof')
    s.walls(CX+W2-5.2,CX+W2-1.2,CY+4.0,CY+8.6,EAVE,17.0)
def openings(s):
    for t in (0.1,0.24,0.52,0.66,0.9): s.win(FS,t,1.9,1.15,3.6)
    for t in (0.38,0.79): s.win(FS,t,2.5,0.15,3.7,'door')
    s.win(FS,0.585,1.15,0.15,2.7,'door')
    for t in (0.12,0.3,0.48,0.66,0.84): s.win(FS,t,1.35,0.3,0.95)
    for t in (0.3,0.62): s.win(FE,t,1.25,1.2,3.4)
    s.win(FW,0.5,1.35,1.2,3.5)
    for t in (0.22,0.55,0.85): s.win(FN,t,1.3,1.2,3.5)
def refinement(s):
    s.band(CX-W2,CX+W2,CY-D2,CY+D2,3.75,4.1,mat='accent',off=0.12)
    s.band(CX-W2,CX+W2,CY-D2,CY+D2,14.15,14.55,mat='accent',off=0.1)
    s.box(CX-W2+3.0,CX+2.0,CY-D2-0.16,CY-D2,11.6,13.3,mat='accent')
    s.box(CX+3.0,CX+W2-2.5,CY+D2,CY+D2+0.16,11.6,13.3,mat='accent')
    s.chimney(CX+9.0,CY+2.0,14.6,17.4,0.85)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Four industrial stories parapet eave 14.6m/total 15.6m from photos over 23.4m depth.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
