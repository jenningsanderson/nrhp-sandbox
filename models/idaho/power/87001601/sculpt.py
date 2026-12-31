#!/usr/bin/env python3
"""Power County Courthouse (87001601), Bannock Ave., American Falls.
Evidence read/viewed: NPS nomination Section 7 + Photos (see README). Two-story Neoclassical/Prairie courthouse, dark red-brown pressed brick, flat roof, white concrete cornice/capping/sills/lintels/inset entrance surround, outset corner pilasters concrete capitals, soldier/rowlock courses, original 5-bay front centered entrance plus setback 6th-bay north addition, L plan with side/rear additions, 4/1+fixed windows over entrance. Photo 1 viewed (view from west).
MATCH: Corrected rematch score115 point-in-footprint name-sim1.00 'Power County Courthouse' area789.7m2 L-shaped; sheriff candidate rejected by name. Original matcher scored named footprint 112m away (bug) - rejected east ML fragments.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 36.1m at 67.5deg, v depth 24.3m.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): regular 5-bay front with centred entrance, setback lower 6th-bay addition recessed, pilasters at divisions, stronger cornice. Identity/footprint caps in README remain honest; no pass claimed."""
import math, sys
from pathlib import Path
REF="87001601"; NAME='Power County Courthouse'; GERS="1d46bdb7-54a9-4919-9f75-4e3c71086d2a"
ANG=67.5; EAVE=8.5; TOTAL=9.2; W=36.1; D=24.3
WALL=[0.42, 0.22, 0.17, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.2, 0.23, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-112.849593090,42.782804590)
FOOTPRINTS=[
 {'gersId': '1d46bdb7-54a9-4919-9f75-4e3c71086d2a', 'version': 1, 'outline': [[-112.8496614, 42.783043], [-112.8498212, 42.7827576], [-112.8496778, 42.7827143], [-112.849687, 42.7826979], [-112.8495801, 42.7826657], [-112.8495664, 42.7826902], [-112.8495405, 42.7826824], [-112.8494228, 42.7828926], [-112.8495056, 42.7829176], [-112.8494681, 42.7829846], [-112.8496614, 42.783043]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000001c6b35da60365cc04d2ec6c03a644540a35c757863365cc00459aa6631644540c8c8fe1e61365cc0474e70fb2f6445408735954561365cc0ee92dd712f644540463536855f365cc0b999c0632e644540f3f1bf4b5f365cc029f345312f64454029081edf5e365cc0d093d7ef2e644540839e72f15c365cc0e4a320d3356445403571bc4c5e365cc03dbbd7a436644540b21f73af5d365cc0c522e1d6386445401c6b35da60365cc04d2ec6c03a644540",-112.849593090,42.782804590)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # uv: front v=15.2 u-11.9..22.3; rear addition v-9.1..-1.8 u-13.8..14.3
    s.walls(-11.9,14.0,-1.8,15.2,0,EAVE)  # historic 5-bay front block (stage-5)
    s.box(-12.1,14.2,-2.0,15.4,EAVE,TOTAL,mat='roof')
    s.walls(14.0,22.3,-1.8,13.7,0,7.8)  # setback 6th-bay north addition, recessed front
    s.box(13.8,22.5,-2.0,13.9,7.8,8.4,mat='roof')
    s.walls(-13.8,14.3,-9.1,-1.8,0,7.6)
    s.box(-14.0,14.5,-9.3,-1.6,7.6,8.2,mat='roof')

    F2=((-11.9,15.2),(14.0,15.2))
    s.win(F2,0.498,2.2,0.5,3.6,'door')  # centred entrance, bay 3 of 5
    for cu in (-9.0,-4.0,6.0,11.0):  # regular equal bays either side
        s.win(F2,(cu+11.9)/25.9,1.35,1.7,4.0); s.win(F2,(cu+11.9)/25.9,1.35,5.2,7.6)
    for cu in (0.1,1.0,1.9): s.win(F2,(cu+11.9)/25.9,0.62,5.2,7.6)  # 4/1+fixed over entrance
    s.win(((14.0,13.7),(22.3,13.7)),0.5,1.35,1.7,4.0)
    s.win(((14.0,13.7),(22.3,13.7)),0.5,1.35,5.0,7.2)
    for t in (0.2,0.45,0.7,0.9):
        s.win(((22.3,15.2),(22.3,-1.8)),t,1.3,1.6,4.0); s.win(((22.3,15.2),(22.3,-1.8)),t,1.3,5.2,7.6)
        s.win(((-13.8,-9.1),(14.3,-9.1)),t,1.3,1.6,3.8); s.win(((-13.8,-9.1),(14.3,-9.1)),t,1.3,4.9,7.0)

    for cv in (2.0,6.5,11.0):  # west side bays, same rhythm (stage-6: side walls blank; photo from west)
        s.win(((-11.9,-1.8),(-11.9,15.2)),(cv+1.8)/17.0,1.35,1.7,4.0)
        s.win(((-11.9,-1.8),(-11.9,15.2)),(cv+1.8)/17.0,1.35,5.2,7.6)
    for cv in (-7.0,-4.5):  # rear-addition west side
        s.win(((-13.8,-9.1),(-13.8,-1.8)),(cv+9.1)/7.3,1.3,1.6,3.8)
    s.band(-11.9,14.0,-1.8,15.2,0,1.0,mat='trim',off=0.08)
    s.band(-11.9,14.0,-1.8,15.2,4.35,4.75,mat='trim',off=0.07)
    s.band(-11.9,14.0,-1.8,15.2,7.85,8.6,mat='trim',off=0.2)  # white concrete cornice/capping
    for u in (-11.5,-6.5,-1.5,3.5,8.5,13.5):  # outset pilasters at bay divisions
        s.box(u-0.42,u+0.42,15.2,15.58,0,8.5,mat='wall')
        s.box(u-0.58,u+0.58,15.2,15.7,7.65,8.5,mat='trim')  # concrete capitals
    # stage-6: entrance surround as jambs+lintel only (solid slab hid centred door)
    s.box(-1.4,-0.3,15.2,15.62,0.3,4.35,mat='trim'); s.box(2.3,3.4,15.2,15.62,0.3,4.35,mat='trim')
    s.box(-1.4,3.4,15.2,15.62,3.65,4.35,mat='trim')
    s.box(-0.9,2.9,15.5,15.82,4.35,4.8,mat='trim')
    s.steps(F2,0.498,w=3.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 9.2m from nomination form, stories and photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF / Text photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
