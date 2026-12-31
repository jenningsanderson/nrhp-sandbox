#!/usr/bin/env python3
"""Farmers Bank of Carson Valley (1597 Esmeralda Ave., Minden).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1916-18 Farmers Bank (successor) 2-story beige brick S/E red N/W, flat roof low parapet, soldier-course cornice terra-cotta Greek fret + garlands, monumental engaged portico piers+Ionic columns principal elevations, recessed central entry S terra-cotta surround, diamond-light transoms 1st (Photo 1).
MATCH: score 39.3 at 0.7m margin 19.2. Chosen GERS 7fb37111-6d34-4181-95e8-dabdf4c89b86 v2, 740.5 m2,
dist 0.7 m, score 39.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 0.7m'].
Anchor = footprint ring vertex-mean (-119.76377497499999, 38.953608875), never NRHP point.
Frame u at 63 deg (footprint long axis), front -v. Heights eave 8.4 /
total 9.2 m from text/photos/Overture height 9.559706687927246.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="86002264"; NAME="Farmers Bank of Carson Valley"; GERS="7fb37111-6d34-4181-95e8-dabdf4c89b86"
ANG=63; EAVE=8.4; TOTAL=9.2
WALL=[0.8, 0.66, 0.5, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.62,0.34,0.26,1]; TEXTURE="brick"
ANCHOR=(-119.76377497499999, 38.953608875)
FOOTPRINTS=[
 {'gersId': '7fb37111-6d34-4181-95e8-dabdf4c89b86', 'version': 2, 'outline': [[-119.763725, 38.9534388], [-119.7635693, 38.9536785], [-119.763825, 38.9537789], [-119.7639806, 38.9535393], [-119.763725, 38.9534388]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ce88d2dee0f05dc0665e58480a7a4340b2eec451def05dc0fd321823127a434080b74082e2f05dc0b48e4f6d157a4340d2f1e20ee5f05dc0b27966930d7a4340ce88d2dee0f05dc0665e58480a7a4340",-119.76377497499999,38.953608875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: monumental engaged portico integral to S/E facades.
    s.box(-13.69,13.70,-11.40,11.40,0,0.35,mat='trim')
    s.walls(-13.44,13.45,-11.15,11.15,0.35,8.40)  # beige brick S/E
    s.seg((-13.44,11.15),(13.45,11.15),0.35,8.40,'accent',off=0.03)  # red N
    s.seg((-13.44,11.15),(-13.44,-11.15),0.35,8.40,'accent',off=0.03)  # red W
    s.box(-13.44,13.45,-11.15,11.15,8.40,8.80,mat='roof')
    s.band(-13.44,13.45,-11.15,11.15,7.55,8.05,mat='accent',off=0.10)  # terra-cotta fret/garland band
    for t in [0.12,0.28,0.44,0.56,0.72,0.88]: s.win(((13.45,-11.30),(-13.44,-11.30)),t,0.55,7.62,8.0,'disc')  # garland medallions
    s.band(-13.44,13.45,-11.15,11.15,8.05,8.40,mat='trim',off=0.14)  # soldier-course cornice
    # engaged piers + Ionic columns, front (S, -v)
    for u in [-12.6,-8.4,-4.2,4.2,8.4,12.6]: s.box(u-0.55,u+0.55,-11.85,-11.15,0.35,7.55,mat='wall')
    for u in [-10.5,-6.3,6.3,10.5]:
        s.column(u,-11.62,0.55,7.15,0.30); s.box(u-0.45,u+0.45,-12.07,-11.17,7.15,7.55,mat='trim')  # Ionic capital
    s.box(-13.44,13.45,-12.0,-11.15,7.55,8.05,mat='trim')  # portico entablature S
    # engaged piers + columns, east (+u)
    for v in [-10.2,-6.1,-2.0,2.0,6.1,10.2]: s.box(13.45,14.15,v-0.55,v+0.55,0.35,7.55,mat='wall')
    for v in [-8.15,-4.05,4.05,8.15]:
        s.column(13.82,v,0.55,7.15,0.30); s.box(13.37,14.27,v-0.45,v+0.45,7.15,7.55,mat='trim')
    s.box(13.45,14.30,-11.15,11.15,7.55,8.05,mat='trim')  # entablature E
    s.box(-2.10,2.10,-11.95,-11.15,0.35,4.30,mat='accent')  # terra-cotta entry surround
    s.win(((13.45,-11.95),(-13.44,-11.95)),0.5,2.2,0.35,3.90,'door')  # recessed central entry
    for t in [0.16,0.34,0.66,0.84]:
        s.win(((13.45,-11.15),(-13.44,-11.15)),t,1.6,0.95,3.45,'rect')
        s.win(((13.45,-11.30),(-13.44,-11.30)),t,0.6,3.55,4.15,'disc')  # diamond-light transom cue
        s.win(((13.45,-11.15),(-13.44,-11.15)),t,1.25,4.85,6.95,'rect')
    for t in [0.25,0.5,0.75]: s.win(((13.45,11.15),(13.45,-11.15)),t,1.4,1.0,3.4,'rect')
    s.steps(((13.45,-11.15),(-13.44,-11.15)),0.5,w=3.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4/total 9.2 m from Section 7/photos; Overture height 9.559706687927246. Match: score 39.3 at 0.7m margin 19.2",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
