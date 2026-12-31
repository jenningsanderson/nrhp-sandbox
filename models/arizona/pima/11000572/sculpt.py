#!/usr/bin/env python3
"""Hall, Lewis D.W., House (11000572), 3160 E. Via Celeste, Tucson.
Evidence: 1953 Joesler Ranch, 2550 sq ft elongated white burnt-adobe box, large tall steel casements dark brown, overhanging hipped red Mission tile roof open soffits, large imposing front chimney. Section 7 read.
MATCH: identity_held: nearest 9.2m score30.8 area612m2 incl carport/office links; shrunk to documented house. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 20m at 74.9deg, v depth 9m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000572"; NAME="Hall, Lewis D.W., House"; GERS="0e052d83-ddde-436e-97ec-50787e0784d5"
ANG=74.9; EAVE=3.5; TOTAL=5.2; W=20; D=9
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.64, 0.32, 0.22, 1]; ACCENT=[0.12, 0.14, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-110.92553660,32.30419762)
FOOTPRINTS=[{'gersId': '0e052d83-ddde-436e-97ec-50787e0784d5', 'version': 4, 'outline': [[-110.9254754, 32.304007], [-110.925468, 32.3040078], [-110.9253912, 32.3044068], [-110.9254383, 32.3044132], [-110.9254464, 32.3043708], [-110.9255076, 32.3043637], [-110.9255041, 32.3043417], [-110.9255135, 32.3042928], [-110.9255518, 32.3042883], [-110.9255464, 32.3042552], [-110.9255599, 32.3041854], [-110.925711, 32.304168], [-110.9256966, 32.3040792], [-110.9256458, 32.3040722], [-110.9255998, 32.3040775], [-110.925591, 32.3040229], [-110.9254754, 32.304007]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000029102cfd3abb5bc0a6608db3e9264040a65f22de3abb5bc04d5d43bae92640406600039c39bb5bc00b5751cdf6264040d03d90613abb5bc0403c0103f7264040dc8c89833abb5bc0beed539ff5264040c48c3a843bbb5bc077cbc463f526404017748c753bbb5bc08f2738abf42640406aa0f99c3bbb5bc042340411f326404040f09d3d3cbb5bc0198744ebf22640408ebbf7263cbb5bc0a8d19ad5f12640404c3f975f3cbb5bc0d975148cef2640400aa359d93ebb5bc0af3e1efaee2640402dc1f39c3ebb5bc069b23511ec26404081abe1c73dbb5bc0b74f7dd6eb264040c98bf1063dbb5bc087f9f202ec264040349e08e23cbb5bc0175eee38ea26404029102cfd3abb5bc0a6608db3e9264040",-110.92553660,32.30419762)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # documented 2550 sq ft = 237 m2: 20x9 main (180) + small office link; carport OPEN
    s.walls(-10,10,-4.5,4.5,0,3.5)
    s.roof_hip(-10,10,-4.5,4.5,3.5,5.2,4.0,over=0.7)
    s.walls(-14.5,-10,-3,2,0,3.0); s.roof_hip(-14.5,-10,-3,2,3.0,4.2,2.0,over=0.4)
    # open carport east: posts + tile roof slab only, storage box at back
    for cu,cv in ((10.6,3.6),(16.4,3.6),(16.4,-3.6),(10.6,-3.6)):
        s.column(cu,cv,0,2.9,0.14,mat='trim')
    s.box(10.2,17,-4.1,4.1,2.9,3.18,mat='roof')
    s.box(10.2,11.4,-4.1,-1.5,0,2.9,mat='wall')
    for t in (0.12,0.30,0.68,0.84,0.95): s.win(F,t,1.7,0.55,3.0)
    for t in (0.18,0.42,0.66,0.88): s.win(Bk,t,1.4,0.8,2.8)
    s.win(F,0.48,1.2,0.15,2.8,'door')
    s.win(((-14.5,2),(-10,2)),0.5,1.4,0.9,2.6)
    s.chimney(-2,4.9,0,6.1,1.7,mat='wall')
    s.band(-10,10,-4.5,4.5,3.15,3.5,mat='trim',off=0.07)
    for u in range(-10,11,2):  # open-soffit rafter tails both eaves
        s.box(u-0.09,u+0.09,4.5,5.25,3.18,3.42,mat='trim'); s.box(u-0.09,u+0.09,-5.25,-4.5,3.18,3.42,mat='trim')
    s.steps(F,0.48,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 5.2m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
