#!/usr/bin/env python3
"""Hubbell, Lorenzo, Trading Post and Warehouse (02001383), 523 W. Second St., Winslow.
Evidence: One-story 50x99ft red-brick trading post/warehouse, north front stepped parapet, central entry, large fixed display window + double-hung windows, moderately sloped gable roof asbestos shingles/clay ridge, sandstone foundation, one brick chimney, large sliding warehouse doors, c.1944 vault NW corner. Photo 1 viewed (signage not lettered).
MATCH: Named candidate 'Lorenzo Hubbell Trading Post and Warehouse' score20.2 dist183.2m area494.8 (15x30m fits 50x99ft); nearer unnamed footprints rejected by exact-name+size convergence; NRHP point offset flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.6m at -24.8deg, v depth 30.0m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="02001383"; NAME="Hubbell, Lorenzo, Trading Post and Warehouse"; GERS="52866568-ccf0-4b37-a698-965ad23dbbba"
ANG=-24.8; EAVE=5.2; TOTAL=9.3; W=16.6; D=30.0
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.22, 0.2, 0.19, 1]; TEXTURE="brick"
ANCHOR=(-110.7032378,35.02508853)
FOOTPRINTS=[{'gersId': '52866568-ccf0-4b37-a698-965ad23dbbba', 'version': 2, 'outline': [[-110.7030867, 35.0251804], [-110.7032524, 35.0252421], [-110.7033889, 35.0249967], [-110.7032232, 35.0249349], [-110.7030867, 35.0251804]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002ab05b5fffac5bc00740811c3983414058b55a1602ad5bc0befd14223b834140a477e05204ad5bc004818417338341407672e19b01ad5bc0b7031a11318341402ab05b5fffac5bc00740811c39834140",-110.7032378,35.02508853)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: stepped sign parapet raised to tower over the north front
    # as in the photo (was barely above the eave).
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,7.6,axis='v',over=0.3)
    s.win(F,0.5,1.4,0.2,2.8,'door')
    s.win(F,0.22,2.6,0.8,3.2)
    s.win(F,0.78,1.0,1.0,3.0)
    for t in (0.2,0.4,0.6,0.8):
     s.win(Lf,t,0.9,1.6,3.4); s.win(Rt,t,0.9,1.6,3.4)
    s.win(Bk,0.5,3.2,0.2,3.6,'door')
    # three-step parapet: full-width base, raised centre, top step
    s.box(-W2,W2,D2-0.05,D2+0.3,5.2,7.3,mat='wall')
    s.box(-4.2,4.2,D2-0.05,D2+0.35,7.3,8.5,mat='wall')
    s.box(-2.0,2.0,D2-0.05,D2+0.4,8.5,9.3,mat='wall')
    s.box(-3.6,3.6,D2+0.3,D2+0.48,6.1,7.1,mat='accent')  # sign band on parapet face
    s.box(-W2,W2,D2+0.28,D2+0.42,7.15,7.35,mat='trim')   # parapet coping line
    s.chimney(2.5,-6,6.5,8.2,0.45)
    s.steps(F,0.5,w=2.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 9.3m (stepped parapet; roof ridge 7.6m) from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
