#!/usr/bin/env python3
"""Anderson, Arthur Olaf and Helen S., House (12001101), 5505 N. Camino Escuela, Tucson.
Evidence: 1937 Joesler Rancho Revival inverted-U, 2336 sq ft, pale-gold stucco burnt-adobe, Mission-tile cross-gables, projecting living-room gable wing, covered entry porch, trapezoidal bay, textured brick chimney, shutters. Section 7 read.
MATCH: score39.6 dist0.4m area462m2; inverted-U footprint extent fits. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 18m at 69.4deg, v depth 16m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="12001101"; NAME="Anderson, Arthur Olaf and Helen S., House"; GERS="5e4bf671-a9d2-4765-9b99-0df18041343b"
ANG=69.4; EAVE=3.7; TOTAL=6.0; W=18; D=16
WALL=[0.86, 0.74, 0.52, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.14, 0.16, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-110.93144055,32.30642200)
FOOTPRINTS=[{'gersId': '5e4bf671-a9d2-4765-9b99-0df18041343b', 'version': 2, 'outline': [[-110.9314733, 32.3065488], [-110.9315684, 32.306498], [-110.9314537, 32.3063445], [-110.9315763, 32.306279], [-110.931541, 32.3062317], [-110.9313436, 32.3063371], [-110.9313813, 32.3063876], [-110.9312715, 32.3064462], [-110.9313371, 32.306534], [-110.9314266, 32.3064863], [-110.9314733, 32.3065488]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000382630429dbb5bc06450b7fd3c2740402cff10d19ebb5bc00b2593533b2740403fcffaef9cbb5bc09d67ec4b36274040a38e33f29ebb5bc0ce397826342740408578245e9ebb5bc0ce3fb09932274040b1d52f229bbb5bc09706d90d36274040c8e64fc09bbb5bc031f378b537274040990cc7f399bb5bc0e37d0ba1392740404b83ec069bbb5bc0588e90813c274040f767507e9cbb5bc006966df13a274040382630429dbb5bc06450b7fd3c274040",-110.93144055,32.30642200)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # documented 2336 sq ft = 217 m2 inverted-U: back bar + two legs (courtyard void) + projecting gable wing
    s.walls(-9,9,2,8,0,3.7)
    s.walls(-9,-4,-6,2,0,3.5); s.walls(4,9,-6,2,0,3.5)
    s.walls(-3,3,8,12.5,0,3.9)
    s.roof_gable(-9,9,2,8,3.7,6.0,axis='u',over=0.45)
    s.roof_gable(-9,-4,-6,2.4,3.5,5.4,axis='v',over=0.35)
    s.roof_gable(4,9,-6,2.4,3.5,5.4,axis='v',over=0.35)
    s.roof_gable(-3,3,8,12.5,3.9,6.2,axis='v',over=0.4)
    # trapezoidal bay on projecting wing front: three glass facets + tile cap
    bay=[(-2.4,12.5),(-1.5,14.1),(1.5,14.1),(2.4,12.5)]
    s.prism(bay,0,2.9,mat='wall')
    s.win((bay[1],bay[2]),0.5,2.2,0.7,2.6); s.win((bay[0],bay[1]),0.5,1.1,0.7,2.6); s.win((bay[2],bay[3]),0.5,1.1,0.7,2.6)
    s.prism([(-2.7,12.4),(-1.7,14.4),(1.7,14.4),(2.7,12.4)],2.9,3.25,mat='roof',cap='roof')
    # front windows with shutters (dark accent panels, slat lines in trim)
    for u in (-6.5,-4.8,4.8,6.5):
        s.win(((-9,8),(9,8)),(u+9)/18,1.25,1.0,2.8)
        for sx in (-0.85,0.85):
            s.box(u+sx-0.26,u+sx+0.26,8.02,8.14,0.95,2.85,mat='accent')
            for h in (1.35,1.8,2.25): s.box(u+sx-0.26,u+sx+0.26,8.14,8.18,h,h+0.06,mat='trim')
    for seg in (((-9,-6),(-4,-6)),((4,-6),(9,-6))): s.win(seg,0.5,1.7,0.9,2.8)
    for seg in (((-4,-6),(-4,2)),((4,2),(4,-6))):  # courtyard faces
        s.win(seg,0.35,1.3,1.0,2.7); s.win(seg,0.72,1.3,1.0,2.7)
    # covered entry porch in courtyard
    for u in (-2.2,0,2.2): s.column(u,0.6,0,3.0,0.12,mat='trim')
    s.box(-3.2,3.2,0.3,2.1,3.0,3.3,mat='roof')
    s.win(((-9,2),(9,2)),0.5,1.3,0.15,2.8,'door')
    s.chimney(0,10.2,4.6,6.9,1.1,mat='roof')  # textured brick chimney (tile-red mat) + bands
    for h in (5.3,5.9,6.5): s.box(-0.62,0.62,9.58,10.82,h,h+0.12,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.4m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
