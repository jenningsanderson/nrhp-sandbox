#!/usr/bin/env python3
"""Willcox Women's Club (87000740), 312 W. Stewart, Willcox.
Evidence: 1936 WPA Pueblo Revival public building (inventory form in Photos PDF; Text PDF not digitized): 1 story, 90x90 ft, adobe/stucco, flat roof, curvilinear parapet, chimney left, 3/3 wood + metal casement windows, off-center panel door with sidelights/transom, no porch. Photo viewed.
MATCH: point-in-footprint, name 'Willcox Community Center' = same building in later use; footprint 977m2 larger than 90x90ft documented (additions/merged), modelled main block within footprint, merged flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 27.4m (documented 90ft) at -120.0deg, v depth 27.4m (90ft), front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000740"; NAME="Willcox Women's Club"; GERS="cb1333e9-cdf1-4764-97d8-b0c9b3760a5d"
ANG=-120.04; EAVE=4.6; TOTAL=5.4; W=27.4; D=27.4; OX=0.0
WALL=[0.87, 0.8, 0.68, 1]; ROOF=[0.76, 0.7, 0.6, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-109.83458901,32.25469963)
FOOTPRINTS=[
 {'gersId': 'cb1333e9-cdf1-4764-97d8-b0c9b3760a5d', 'version': 2, 'outline': [[-109.8347069, 32.2548216], [-109.8348122, 32.2546665], [-109.8347284, 32.2546258], [-109.834761, 32.2545778], [-109.8346081, 32.2545035], [-109.8345755, 32.2545516], [-109.8344731, 32.2545018], [-109.8343259, 32.2547184], [-109.8344115, 32.25476], [-109.8344531, 32.2546988], [-109.834512, 32.2547274], [-109.8345485, 32.2547452], [-109.8346045, 32.2547724], [-109.8345629, 32.2548336], [-109.8346494, 32.2548756], [-109.8346912, 32.254814], [-109.8347069, 32.2548216]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000b74f7dd66b755bc03e2883fe9d204040515326906d755bc0827170e998204040b7c2aa306c755bc0e2db0594972040407bbe66b96c755bc0d1a45e0196204040829e17386a755bc0d89b189293204040bea25baf69755bc07e929625952040401279dc0168755bc0f6e2d583932040402bad759865755bc040d8ce9c9a20404001fa7dff66755bc01b2ac6f99b204040efa2f9ad67755bc04c2a64f899204040a70705a568755bc093324ee89a204040419b1c3e69755bc010689f7d9b2040400b26fe286a755bc033f6ca619c2040401d7d827a69755bc002f62c639e204040112851e56a755bc031467fc39f2040409390a3946b755bc00f48c2be9d204040b74f7dd66b755bc03e2883fe9d204040",-109.83458901,32.25469963)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_shed_v(-W2+OX,W2+OX,-D2,D2,EAVE+0.28,EAVE-0.02,over=0.12)
    for t in (0.1,0.22,0.58,0.7,0.82,0.92): s.win(F,t,1.15,1.0,2.85)
    s.win(F,0.4,1.3,0.22,2.5,'door')  # off-centre panel door
    s.win(F,0.352,0.38,0.7,2.5); s.win(F,0.448,0.38,0.7,2.5)  # sidelights on front wall
    s.win(F,0.4,1.9,2.62,3.05)  # transom
    for t in (0.16,0.38,0.62,0.84):
        s.win(Lf,t,1.05,1.0,2.85); s.win(Rt,t,1.05,1.0,2.85)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    # parapeted flat roof: stucco parapet ring hides the pale roof plane
    s.band(-W2,W2,-D2,D2,EAVE-0.2,EAVE+0.55,mat='wall',off=0.16)
    s.box(-W2+0.4,W2-0.4,-D2+0.4,D2-0.4,EAVE-0.05,EAVE+0.18,mat='roof')
    # curvilinear (undulating) front parapet, explicit segment heights
    for i,hh in enumerate((5.25,5.55,5.85,6.0,5.85,5.55,5.25)):
        u0=-W2+i*(W/7); s.box(u0,u0+W/7+0.02,D2-0.22,D2+0.22,EAVE,hh,mat='wall')
    s.chimney(-W2+3,2,EAVE,TOTAL+0.9,0.9)
    for u in (-11,-7.5,-4,4,7.5,11): s.box(u-0.16,u+0.16,D2,D2+0.65,EAVE-0.6,EAVE-0.28,mat='accent')  # documented vigas
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
