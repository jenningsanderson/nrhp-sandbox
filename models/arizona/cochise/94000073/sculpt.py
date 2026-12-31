#!/usr/bin/env python3
"""Martinez, W. D., General Merchadise Store (94000073), 180 San Pedro St., Benson.
Evidence: 1921 Martinez store: 1-story rectangular ~1688+100 sq ft, poured concrete stucco walls, corrugated metal gable roof, stepped parapet on San Pedro facade, chamfered corner entry SE with 10ft double carved doors, large 4-light storefront windows, 2/2 DH, wrap-around porch corrugated roof 4x4 posts, rear office addition shed roof (Section 7 + photo).
MATCH: nearest 548m2 at 10.8m merged/oversize vs documented ~166m2; modelled documented-size block at footprint anchor, merged flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15m at -103.6deg, v depth 11m (documented ~166m2 within merged footprint), front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000073"; NAME="Martinez, W. D., General Merchadise Store"; GERS="645427b7-be06-496a-9a53-5c513fe037f6"
ANG=-103.65; EAVE=4.0; TOTAL=6.4; W=15; D=11; OX=0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.55, 0.56, 0.58, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-110.29559139,31.96738865)
FOOTPRINTS=[
 {'gersId': '645427b7-be06-496a-9a53-5c513fe037f6', 'version': 1, 'outline': [[-110.2957138, 31.9675166], [-110.2957884, 31.9672541], [-110.295658, 31.9672261], [-110.2956295, 31.9673279], [-110.2955847, 31.9673196], [-110.2955802, 31.9673411], [-110.2955438, 31.9673339], [-110.2955412, 31.9673411], [-110.2955088, 31.967335], [-110.2954971, 31.9673763], [-110.2955257, 31.9673824], [-110.2955043, 31.9674682], [-110.2955386, 31.9674759], [-110.2955334, 31.9674957], [-110.2956548, 31.9675205], [-110.2956599, 31.967504], [-110.2957138, 31.9675166]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000075fe92f9ec925bc04d56fb2aaff73f4051227832ee925bc0036cf6f69df73f404033880fec925bc06f5633219cf73f40e78efe97eb925bc024021fcda2f73f40acec16dcea925bc0a1c7de41a2f73f40171637c9ea925bc0a09394aaa3f73f4047e28a30ea925bc0e8cfc831a3f73f40b827a325ea925bc0a09394aaa3f73f4088ebbd9de9925bc0b2463d44a3f73f400624ab6ce9925bc0ed6c23f9a5f73f402928a0e4e9925bc0dbb97a5fa6f73f40f414de8ae9925bc084ebf6feabf73f40296dbb1aea925bc00d2b2680acf73f400bf8eb04ea925bc0488556ccadf73f40f2391c02ec925bc0a6b5696caff73f40464f8017ec925bc0cbbf9657aef73f4075fe92f9ec925bc04d56fb2aaff73f40",-110.29559139,31.96738865)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    # chamfered SE corner entry: prism plan, gable end to San Pedro (front)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2-2.4),(W2-2.4,D2),(-W2,D2)],0,EAVE,mat='wall')
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.22)
    s.box(-0.14,0.14,-D2-0.2,D2+0.2,TOTAL-0.08,TOTAL+0.14,mat='accent')  # ridge cap
    s.win(F,0.2,2.7,0.55,3.15)  # large 4-light storefront window
    s.win(F,0.56,2.2,0.55,3.15)
    s.win(((W2,D2-2.4),(W2-2.4,D2)),0.5,1.95,0.15,3.05,'door')  # 10ft double doors on chamfer wall
    s.win(F,0.82,0.9,1.2,2.9)  # 2/2 double-hung beside chamfer
    s.win(Lf,0.25,0.95,1.05,2.75); s.win(Rt,0.25,0.95,1.05,2.75)
    s.win(Lf,0.5,0.95,1.05,2.75); s.win(Rt,0.5,0.95,1.05,2.75)
    s.win(Lf,0.75,0.95,1.05,2.75); s.win(Rt,0.75,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    # wrap-around corrugated porch on both major facades (front + right side)
    s.box(-W2+0.3,W2-1.2,D2,D2+2.0,0,0.3,mat='trim')
    for u in (-W2+0.8,-3,0.5,3.6): s.column(u,D2+1.8,0.3,3.15,0.09)
    s.roof_shed_v(-W2+0.1,W2-1.0,D2-0.2,D2+2.2,3.6,3.22)
    s.box(W2,W2+2.0,-D2+0.5,D2-2.6,0,0.3,mat='trim')
    for v in (-3.6,-0.8,2.0): s.column(W2+1.8,v,0.3,3.15,0.09)
    s.roof_shed_u(W2-0.2,W2+2.2,-D2+0.3,D2-2.4,3.6,3.22)
    for i,hh in enumerate((4.7,5.5,6.25)):  # stepped San Pedro parapet in front of gable
        s.box(-4.4+i*1.35,2.2-i*1.1,D2-0.12,D2+0.24,EAVE,hh,mat='wall')
    s.box(-4,2,-D2-2.2,-D2,0,2.9,mat='wall'); s.roof_shed_v(-4.2,2.2,-D2-2.4,-D2+0.2,2.75,3.1)  # rear addition
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 6.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
