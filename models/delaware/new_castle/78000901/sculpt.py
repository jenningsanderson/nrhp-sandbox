#!/usr/bin/env python3
"""Dean, Joseph, & Son Woolen Mill (Race and Deandale Sts., Newark).
Evidence: Nomination Sec.7: 'The four-story stone structure has twelve-over-twelve light sash, set into segmentally-arched frames. A corbelled brick cornice caps the wall; the roof is flat. It is approximately 200' x 62' and has a brick fifth story over half its length. Abutted to this is a 100' x 112' structure... also of stone, and is four stories with a brick cornice and flat roof... windows have elliptical frames with double twelve-over-twelve sash.' Photos 1-3 viewed: long stone mill range from north, alley/south wall, elevated walkways; Photos 4-8 shipping building/carriage house are other complex buildings, not modelled.
MATCH: Top candidate accepted: exact Overture name 'Joseph Dean & Son Woolen Mill', score 79.2, dist 11.1 m, area 2133.1 m2, polygon-overlap 1.00. Footprint is the merged Buildings 1+2 stone range (97x32 m); frame additions Nos.3-4, shipping No.6 and carriage house are outside this footprint and flagged, not modelled.
Form: West stone Building 1 (4 stories, flat roof, brick fifth story over western/central half) abutted by wider east stone Building 2 (4 stories, flat roof), segmental/elliptical arched 12/12 sash rows, corbelled brick cornice bands, arched race opening at west end.
Uncertainties: Exact Building 1/2 split and fifth-story extent inferred from footprint step at u~24 and Photo 1; unseen south bays follow north rhythm; elevated walkways/fire escapes not modelled.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000901"; NAME="Dean, Joseph, & Son Woolen Mill"; GERS="f743f791-c8a8-4f39-bff5-bafc9e72715a"
ANG=0; EAVE=14.0; TOTAL=17.5
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.16, 0.2, 0.26, 1]; TEXTURE="stone"
ANCHOR=(-75.7455610111111, 39.68950141666667)
FOOTPRINTS=[
 {'gersId': 'f743f791-c8a8-4f39-bff5-bafc9e72715a', 'version': 2, 'outline': [[-75.7448995, 39.6894105], [-75.7449218, 39.689668], [-75.7452819, 39.6896495], [-75.7452762, 39.6895846], [-75.7455466, 39.6895707], [-75.7455496, 39.6896055], [-75.7456028, 39.6896028], [-75.7455999, 39.6895691], [-75.7460057, 39.6895483], [-75.7460009, 39.689493], [-75.7460386, 39.689491], [-75.7460328, 39.6894243], [-75.7459946, 39.6894263], [-75.7459905, 39.6893792], [-75.7454087, 39.6894091], [-75.7454077, 39.6893975], [-75.7452708, 39.6894046], [-75.7452696, 39.6893915], [-75.7448995, 39.6894105]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000013000000a2d3f36eacef52c06f826f9a3ed84340f5447cccacef52c0828c800a47d843403fb3dab2b2ef52c0f419506f46d843402e5ff29ab2ef52c0a269e44e44d8434037291609b7ef52c0d1634ada43d84340f062ab15b7ef52c024d236fe44d843409673cef4b7ef52c0729d90e744d84340a899a4e8b7ef52c0846adecc43d843404b08b18ebeef52c096c1621e43d8434057128f7abeef52c014e97e4e41d843406f23af18bfef52c073f1b73d41d84340926f5b00bfef52c0aac8320e3fd84340877f2260beef52c04bc0f91e3fd843401c28f04ebeef52c07545df933dd84340d929b1c6b4ef52c04b08b18e3ed84340f16b7fc2b4ef52c0da38622d3ed843407b2a4c84b2ef52c0225bf1683ed84340feac437fb2ef52c0f8510dfb3dd84340a2d3f36eacef52c06f826f9a3ed84340",-75.7455610111111,39.68950141666667)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-41,57,-13.5,18.5,0,0.35,mat='trim')
    s.walls(-40,24,-10,8,0,14)  # Building 1, 200x62 ft stone, 4 stories
    s.box(-40,24,-10,8,14,14.35,mat='roof')  # flat roof
    s.walls(-38,-6,-8,6,14,17.5,mat='wall')  # brick fifth story, half length
    s.box(-38,-6,-8,6,17.5,17.8,mat='roof')
    s.walls(24,56,-10,18,0,14)  # Building 2, 100x112 ft stone
    s.box(24,56,-10,18,14,14.35,mat='roof')

def openings(s):
    for z in (1.2,4.7,8.2,11.2):
        for u in range(-36,22,6): s.win(((-40,8),(24,8)),(u+40)/64,1.5,z,z+2.1,"arch")
        for u in range(-36,22,6): s.win(((24,-10),(-40,-10)),(24-u)/64,1.5,z,z+2.1,"arch")
        for u in range(28,54,5): s.win(((24,18),(56,18)),(u-24)/32,1.7,z,z+2.1,"arch")
        for u in range(28,54,5): s.win(((56,-10),(24,-10)),(56-u)/32,1.7,z,z+2.1,"arch")
    for u in range(-34,-8,6): s.win(((-38,6),(-6,6)),(u+38)/32,1.4,14.7,16.6,"arch")
    s.win(((-40,8),(-40,-10)),0.5,3.2,0,3.6,"arch")  # race arch, west end
    s.win(((56,-10),(56,18)),0.5,2.0,0,3.2,"door")

def refine(s):
    s.band(-40,24,-10,8,13.55,14.0,mat='trim',off=0.16)  # corbelled brick cornice
    s.band(24,56,-10,18,13.55,14.0,mat='trim',off=0.16)
    s.band(-38,-6,-8,6,17.1,17.5,mat='trim',off=0.12)
    for u in (-30,-14,2,18,34,48): s.box(u-0.35,u+0.35,7.8,8.25,0,14,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Four-story stone mills eave 14 m, brick fifth story to 17.5 m (Photos 1-3; Overture height 19.8 m includes fifth story/roof plant).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
