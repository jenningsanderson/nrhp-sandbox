#!/usr/bin/env python3
"""Adams, James P. and Sarah, House (11000568), 5201 N. Camino Escuela, Tucson.
Evidence: 1937/38 Joesler Pueblo Revival, 2120 sq ft, cubic stucco mud-adobe forms, rounded parapets varying height, flat roofs, projecting vigas, screened entry porch with hewn frame/parapet, steel casements brown, stepped chimney parapets. Section 7 read.
MATCH: score37.9 dist2.1m area888m2 incl terraces/garage; shrunk to main house cubic mass. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 18m at 11.0deg, v depth 13m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000568"; NAME="Adams, James P. and Sarah, House"; GERS="f8ea6950-8976-4feb-b306-f23422819e35"
ANG=11.0; EAVE=3.9; TOTAL=5.0; W=18; D=13
WALL=[0.9, 0.85, 0.76, 1]; ROOF=[0.8, 0.76, 0.7, 1]; ACCENT=[0.14, 0.11, 0.09, 1]; TEXTURE="stucco"
ANCHOR=(-110.93624100,32.30331430)
FOOTPRINTS=[{'gersId': 'f8ea6950-8976-4feb-b306-f23422819e35', 'version': 2, 'outline': [[-110.9362514, 32.3033566], [-110.9364262, 32.303358], [-110.9364268, 32.3033006], [-110.9365393, 32.3033016], [-110.9365402, 32.303226], [-110.9363348, 32.3032243], [-110.9363353, 32.3031787], [-110.9361012, 32.3031768], [-110.9361006, 32.303232], [-110.9360123, 32.3032313], [-110.9360111, 32.3033393], [-110.9360856, 32.3033399], [-110.936084, 32.3034849], [-110.9361722, 32.3034856], [-110.9361734, 32.3033751], [-110.9362512, 32.3033758], [-110.9362514, 32.3033566]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000064f5fd8aebbb5bc04c039a63d426404086072868eebb5bc0707d586fd42640404546ac6aeebb5bc0b8edd68dd2264040cd3a8842f0bb5bc088693a96d2264040ea984e46f0bb5bc001a60c1cd0264040d406cce8ecbb5bc01eedc90dd0264040c8e5e4eaecbb5bc001ac448fce264040c4ef0115e9bb5bc0f673547fce26404006b17d12e9bb5bc0e38c614ed0264040d74922a0e7bb5bc0d14f8248d02640405acc199be7bb5bc0b78b7ad2d32640406b9093d3e8bb5bc0340983d7d3264040c493ddcce8bb5bc0382adc97d8264040299bcd3eeabb5bc04a67bb9dd8264040a618d643eabb5bc0da75cafed4264040cf35278aebbb5bc0ecb2a904d526404064f5fd8aebbb5bc04c039a63d4264040",-110.93624100,32.30331430)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # documented 2120 sq ft = 197 m2: three cubic blocks totalling ~188 m2, centred
    blocks=[(-9,3,-5,3,3.9),(-1,7,-5,2,3.5),(-9,-3,3,7.5,4.4)]
    for u0,u1,v0,v1,h in blocks:
        s.walls(u0,u1,v0,v1,0,h)
        s.box(u0-0.25,u1+0.25,v0-0.25,v1+0.25,h,h+0.24,mat='roof')
        for cu,cv in ((u0,v0),(u0,v1),(u1,v0),(u1,v1)):
            s.cyl(cu,cv,0.42,0,h,mat='wall',seg=10)  # softly rounded parapet corners
    for t in (0.2,0.55,0.85): s.win(((-3,3),(3,3)),t,1.4,1.0,2.9)
    for t in (0.20,0.50,0.80): s.win(((3,-5),(-9,-5)),t,1.3,1.1,2.8)
    s.win(((-1,2),(7,2)),0.6,1.4,1.0,2.7); s.win(((7,2),(7,-5)),0.5,1.4,1.0,2.7)
    s.win(((-9,7.5),(-3,7.5)),0.5,1.3,1.1,2.8)
    for u in range(-8,8,2): s.box(u-0.13,u+0.13,3.0,3.7,3.35,3.62,mat='trim')  # vigas
    # OPEN L-shaped screened entry porch (not solid): hewn dark frame, screen panels, 45-degree entry face
    px,py=3,3
    posts=[(px,py+3.2),(px+3.4,py+3.2),(px+5.2,py+1.4),(px+5.2,py-1.6)]
    for cu,cv in posts: s.box(cu-0.14,cu+0.14,cv-0.14,cv+0.14,0,3.1,mat='accent')
    screens=[(posts[0],posts[1]),(posts[1],posts[2]),(posts[2],posts[3])]  # middle = 45deg entry face
    for (a,b) in screens:
        s.seg(a,b,0.35,2.75,mat='accent',off=0.02)
        for t in (0.25,0.5,0.75):
            cu,cv=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
            s.box(cu-0.05,cu+0.05,cv-0.05,cv+0.05,0.3,2.8,mat='trim')
        s.seg(a,b,1.45,1.55,mat='trim',off=0.05)
    s.box(px-0.3,px+3.7,py+2.9,py+3.5,3.1,3.55,mat='wall'); s.box(px+4.9,px+5.5,py-1.9,py+3.5,3.1,3.55,mat='wall'); s.box(px-0.3,px+5.5,py+2.9,py+3.5,2.95,3.12,mat='trim')  # L parapet cap only, open below
    s.win(((px,py),(px+3,py)),0.5,1.25,0.15,2.8,'door')
    # stepped chimney parapets
    for cu,cv,h in ((-7,1,5.0),(5,-3,4.6)):
        s.chimney(cu,cv,h-1.2,h,1.0); s.box(cu-0.65,cu+0.65,cv-0.65,cv+0.65,h-0.55,h-0.32,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 5.0m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
