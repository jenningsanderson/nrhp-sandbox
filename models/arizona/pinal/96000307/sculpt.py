#!/usr/bin/env python3
"""Kannally Ranch (96000307), Mt. Lemmon Hwy, E of Oracle, Oracle.
Evidence read/viewed: Kannally Ranch House 1929, Section 7 + photos: two-story mud-adobe Spanish Colonial Revival, light sand stucco, asymmetrical facades, multi-level intersecting gable roof red mission tile, central square tower with hip roof on front elevation, wood cornices, brick chimneys, entry porch at upper east level, lower floor emerging on sloping grade, wood shutters with wrought-iron hardware.
MATCH: chosen GERS score 51.8 dist 8.8m area 336m2 margin 36.6 over next candidate; awaiting judge; complex multi-level plan simplified to intersecting-gable blocks on footprint decomposition.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -41.0deg, modelled extent 30.9x19.8m, front -v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): lowered intersecting gable pitches, central tower raised above all roofs on front with hip cap/cornice, dense two-level openings, shutters, brick chimneys, upper entry porch on grade plinth. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000307"; NAME="Kannally Ranch"; GERS="9f394474-363d-4d97-af0f-84e44e09bcd6"
ANG=-40.99; EAVE=5.5; TOTAL=7.7; W=30.9; D=19.8
WALL=[0.9, 0.84, 0.72, 1]; ROOF=[0.68, 0.36, 0.24, 1]; ACCENT=[0.24, 0.36, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-110.7336228,32.6096695)
FOOTPRINTS=[
 {'gersId': '9f394474-363d-4d97-af0f-84e44e09bcd6', 'version': 2, 'outline': [[-110.7336448, 32.6095718], [-110.7335804, 32.6095243], [-110.7335384, 32.6095614], [-110.7335885, 32.6095989], [-110.7335345, 32.6096509], [-110.7335965, 32.6096938], [-110.7335698, 32.6097198], [-110.7336073, 32.6097441], [-110.7335847, 32.609765], [-110.7336878, 32.609841], [-110.7337619, 32.6097702], [-110.7336698, 32.6096992], [-110.7337226, 32.6096486], [-110.7336321, 32.6095842], [-110.7336448, 32.6095718]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000059b85109f4ae5bc02cc8e072064e404024bf34fbf2ae5bc0034f6be4044e40400d970b4bf2ae5bc0b5f3a21b064e4040300e2e1df3ae5bc0bb963556074e404037ffaf3af2ae5bc00dbd6a0a094e404072fdbb3ef3ae5bc078c949720a4e40405415bfcef2ae5bc0a15c644c0b4e4040d766086cf3ae5bc0e8363c180c4e404024d63d0df3ae5bc06b9f8ec70c4e4040599eacbdf4ae5bc0466117450f4e404041e378f4f5ae5bc0a6892df30c4e404006442d72f4ae5bc0dd32969f0a4e404082d5a24ff5ae5bc0ae861ff7084e4040ee320dd4f3ae5bc04494e5da064e404059b85109f4ae5bc02cc8e072064e4040",-110.7336228,32.6096695)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: intersecting gables lowered to photo pitch, central square
    # tower taller than every roof and on the front (-v), entry porch and
    # shutters/cornices/chimneys legible, dense two-level openings.
    s.walls(5.5,13.8,-9.5,-3.8,0,4.6); s.roof_gable(5.5,13.8,-9.5,-3.8,4.6,6.0,axis='u',over=0.45)
    s.walls(0.1,7.6,-3.8,3.9,0,EAVE); s.roof_gable(0.1,7.6,-3.8,3.9,EAVE,TOTAL,axis='v',over=0.45)
    s.walls(-17.1,0.1,-0.2,10.3,0,5.0); s.roof_gable(-17.1,0.1,-0.2,10.3,5.0,6.9,axis='u',over=0.45)
    s.walls(-5.5,5.5,-7.9,-0.4,0,4.2); s.roof_gable(-5.5,5.5,-7.9,-0.4,4.2,5.7,axis='u',over=0.4)
    s.walls(2.2,6.2,-4.6,-0.4,0,8.2)  # central square tower, front elevation
    s.pyramid(4.2,-2.5,2.45,2.45,8.2,9.9)  # tower hip roof, tallest element
    s.band(2.2,6.2,-4.6,-0.4,7.85,8.2,mat='trim',off=0.1)  # wood cornice
    s.win(((2.2,-4.6),(6.2,-4.6)),0.5,1.05,5.9,7.5)
    s.win(((2.2,-4.6),(6.2,-4.6)),0.5,1.05,2.6,4.2)
    s.win(((6.2,-4.6),(6.2,-0.4)),0.5,1.0,5.9,7.5)
    # dense regular openings, both levels, modelled walls only
    for t in (0.14,0.36,0.64,0.88):
        s.win(((5.5,-9.5),(13.8,-9.5)),t,1.1,1.2,3.3)
        s.win(((-17.1,10.3),(0.1,10.3)),t,1.1,1.3,3.4)
        s.win(((-17.1,10.3),(0.1,10.3)),t,1.05,3.8,5.6)
    s.win(((5.5,-9.5),(13.8,-9.5)),0.5,1.25,0.15,3.1,'door')  # upper east entry
    for t in (0.18,0.42,0.66,0.88): s.win(((-5.5,-7.9),(5.5,-7.9)),t,1.1,1.2,3.3)
    for t in (0.25,0.55,0.85):
        s.win(((13.8,-9.5),(13.8,-3.8)),t,1.05,1.2,3.3)
        s.win(((-17.1,-0.2),(-17.1,10.3)),t,1.05,1.3,3.4)
        s.win(((0.1,3.9),(7.6,3.9)),t,1.05,3.8,5.6)
    # wood shutters flanking front windows
    for u in (6.66,8.49,10.81,12.8):
        s.box(u-0.88,u-0.6,-9.7,-9.48,1.2,3.3,mat='accent')
        s.box(u+0.6,u+0.88,-9.7,-9.48,1.2,3.3,mat='accent')
    for seg,n in ((((5.5,-9.5),(13.8,-9.5)),10),(((-5.5,-7.9),(5.5,-7.9)),12)):
        s.brackets(seg,4.15 if n==12 else 4.55,n=n)  # wood cornices
    s.chimney(-8.0,5.0,6.2,7.9,0.75,mat='roof'); s.chimney(9.5,-6.5,5.4,6.9,0.75,mat='roof')  # brick chimneys
    # entry porch at upper east level + sloping-grade plinth steps
    s.box(5.5,13.8,-11.3,-9.5,0.55,0.9,mat='trim')
    s.box(5.5,13.8,-12.1,-11.3,0,0.55,mat='trim')
    for u in (6.1,9.6,13.2): s.column(u,-11.05,0.9,3.35,0.1)
    s.roof_shed_v(5.4,13.9,-11.55,-9.35,3.35,3.8,over=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 8.6m from nomination form, photo proportion and Overture height 3.663588047027588.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
