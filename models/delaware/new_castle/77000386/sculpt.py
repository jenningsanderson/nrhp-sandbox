#!/usr/bin/env python3
"""Amstel House (Delaware and 4th Sts., New Castle).
Evidence: NPS Text Sec.7 + Photos 1-2 viewed (1 exterior from southeast, 2 interior). Five-bay gable-end facade on Fourth St, moulded brick water table, protruding two-brick belt course, Flemish bond, pedimented broad gable with cove cornices, three gable windows, dormer on south roof slope, segmental arches first floor/basement, 9/9 sash, classical frontispiece with engaged pilasters/broken pediment/fanlight; earlier Delaware-St house now wing, 6/9 windows segmental arches south/flat north, stuccoed connector, kitchen fireplace west end. MATCH: top candidate exact name 'Amstel House Museum', point-in-footprint, score109.4 dist0 area180.7. Frame u(SE)/v(NE): main block u1.9..9.3 v-7.3..7.8 (gable facade SE, long SW side to Delaware), wing arm NW u-5.7..1.9 v-7.3..0.3; decomposition inferred, anchor unverified.
Anchor = footprint ring vertex-mean, never the NRHP point. No procedural
generator; explicit dimensions from evidence above. Frame u at -45 deg
from east, v 90 deg CCW."""
import math, sys
from pathlib import Path
REF="77000386"; NAME="Amstel House"; GERS="a3cb82fa-b28b-436b-8a0d-df6ee4c44c18"
ANG=-45; EAVE=6.2; TOTAL=9.2
WALL=[0.55,0.33,0.27,1]; ROOF=[0.38,0.34,0.30,1]; ACCENT=[0.13,0.18,0.15,1]; TEXTURE="brick"
ANCHOR=(-75.56490702222223, 39.66067918888889)
FOOTPRINTS=[
 {'gersId': 'a3cb82fa-b28b-436b-8a0d-df6ee4c44c18', 'version': 2, 'outline': [[-75.5650142, 39.6606694], [-75.5648903, 39.660574], [-75.5647665, 39.6606694], [-75.5648272, 39.6607161], [-75.5648673, 39.6606852], [-75.564905, 39.6607142], [-75.5649265, 39.6606977], [-75.564952, 39.6607173], [-75.5650142, 39.6606694]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000a3b1513129e452c0e63b9dd090d44340f814a52927e452c0404b57b08dd4434017d8632225e452c0e63b9dd090d443400af9fb2026e452c068b85c5892d443401c052dc926e452c0c279275591d4434033164d6727e452c05c806c4892d4434033897ac127e452c06e0503be91d44340d4f36e2c28e452c062b36d6292d44340a3b1513129e452c0e63b9dd090d44340",-75.56490702222223,39.66067918888889)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-6.0,9.6,-7.6,8.1,0,0.35,mat='trim')
    s.walls(1.9,9.3,-7.3,7.8,0,6.2)  # main house, gable facade SE (u+)
    s.roof_gable(1.9,9.3,-7.3,7.8,6.2,9.2,axis="u",over=0.35)
    s.walls(-5.7,1.9,-7.3,0.3,0,4.8)  # earlier Delaware-St wing, lower
    s.roof_gable(-5.7,1.9,-7.3,0.3,4.8,6.8,axis="u",over=0.3)
    s.walls(-2.6,1.9,0.3,2.9,0,4.2)  # stuccoed connector at join
    s.roof_shed_v(-2.6,1.9,0.3,2.9,4.2,5.0)
def openings(s):
    for t in (0.12,0.31,0.69,0.88):  # five-bay facade, door centre
        s.win(((9.3,-7.3),(9.3,7.8)),t,1.05,1.05,3.15,"arch")
        s.win(((9.3,-7.3),(9.3,7.8)),t,1.05,3.85,5.85)
    s.win(((9.3,-7.3),(9.3,7.8)),0.5,1.25,0.25,3.25,"door")
    s.win(((9.3,-7.3),(9.3,7.8)),0.5,1.05,3.85,5.85)
    for t in (0.35,0.5,0.65): s.win(((9.3,-7.3),(9.3,7.8)),t,0.75,6.55,7.85)  # three gable windows
    for u in (-4.2,-1.8,0.6,3.4,5.6,7.8):  # SW Delaware side, main+wing (Photo 1)
        s.win(((u-0.55,-7.3),(u+0.55,-7.3)),0.5,0.95,1.05,3.0,"arch")
    for u in (3.4,5.6,7.8): s.win(((u-0.55,-7.3),(u+0.55,-7.3)),0.5,0.95,3.85,5.85)
    for u in (-4.2,-1.8): s.win(((u-0.5,-7.3),(u+0.5,-7.3)),0.5,0.9,3.3,4.5)  # wing upper, inferred
    s.win(((1.9,7.8),(9.3,7.8)),0.5,1.0,1.05,3.0,"door")  # garden French door, NE side
    for t in (0.25,0.75): s.win(((-5.7,-7.3),(-5.7,0.3)),t,0.9,1.1,2.9,"arch")  # wing west end
def refine(s):
    s.band(1.9,9.3,-7.3,7.8,3.35,3.62,mat='trim',off=0.10)  # two-brick belt course
    s.band(1.9,9.3,-7.3,7.8,0.55,0.82,mat='trim',off=0.09)  # moulded water table
    s.band(-5.7,1.9,-7.3,0.3,2.95,3.18,mat='trim',off=0.08)  # wing belt course, lower (text)
    s.band(1.9,9.3,-7.3,7.8,5.95,6.25,mat='trim',off=0.13)  # cove cornice
    s.dormer(5.6,-4.6,'S',6.55,w=1.15,h=1.35,depth=1.5)  # south-slope dormer (text/Photo 1)
    s.chimney(2.4,-3.5,6.4,9.5,0.95)  # south chimney against wing
    s.chimney(-5.2,-3.5,5.2,7.6,1.15)  # kitchen fireplace, wing west end
    s.box(9.3,9.75,-1.05,1.05,3.25,3.5,mat='trim')  # broken-pediment frontispiece cap
    s.column(9.62,-0.85,0.25,3.25,0.10); s.column(9.62,0.85,0.25,3.25,0.10)
    s.steps(((9.3,-7.3),(9.3,7.8)),0.5,w=1.9,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2 m, ridge 9.2 m (two stories + pedimented gable, Photo 1); Overture height 7.71 m between eave and ridge, not used as total. Wing eave 4.8/ridge 6.8 m.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
