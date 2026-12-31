#!/usr/bin/env python3
"""Carpenter and Bean Block (02001548), 1382-1414 Elm St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed).
1883 vernacular Italianate brick 3-story multi-family block, NW corner Elm/Dow, L-plan long elevation on Elm; original facade 16 bays in four 4-bay sections divided by brick strips, segmental-arch recessed entries, segmental-arch 1/1 windows with rowlock lintels linked by brick bands, granite sills, decorative brick+metal cornice; c.1892 4-story 7-bay addition north, windows grouped 2-3-2; Dow St south elevation 4 sections. Photo 1 viewed (Elm/Dow corner).
MATCH: confident: point-in-footprint score 90, 933.6m2, 49m Elm frontage; adjacent Smith & Dow footprint north is separate ref 02001549. OSM outline courtyard/porch detail simplified to L massing, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 97.9deg from east.
Heights eave 10.5m/total 14.0m estimated from story count + photo proportion.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="02001548"; NAME="Carpenter and Bean Block"; GERS="90652711-3097-4bfd-a9b9-13cb09fe0f17"
ANG=97.9; EAVE=10.5; TOTAL=14.0
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.75, 0.73, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-71.464240492,42.997937376)
FOOTPRINTS=[
 {'gersId': '90652711-3097-4bfd-a9b9-13cb09fe0f17', 'version': 1, 'outline': [[-71.4641245, 42.9981405], [-71.4642638, 42.9981266], [-71.4643755, 42.9981154], [-71.4643645, 42.998057], [-71.4642703, 42.9980665], [-71.4642726, 42.998079], [-71.4642278, 42.9980835], [-71.4642191, 42.998037], [-71.4643125, 42.9980276], [-71.4642957, 42.9979384], [-71.4641966, 42.9979483], [-71.4641908, 42.9979176], [-71.4642298, 42.9979136], [-71.4642127, 42.9978222], [-71.4641743, 42.9978261], [-71.4641622, 42.9977617], [-71.4642018, 42.9977578], [-71.4642081, 42.9977914], [-71.4643227, 42.9977799], [-71.4643273, 42.9978047], [-71.464422, 42.9977952], [-71.4643978, 42.9976662], [-71.4640218, 42.9977039], [-71.4641022, 42.9981329], [-71.4641159, 42.9981414], [-71.4641245, 42.9981405]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001a0000006e313f37b4dd51c013286211c37f4540de6d837fb6dd51c04322c89cc27f454013640454b8dd51c02651d43ec27f4540193be125b8dd51c09e45ef54c07f454043c0c69ab6dd51c0d95da0a4c07f4540735b6ca4b6dd51c085e97b0dc17f454038b984e8b5dd51c0af963b33c17f45406d2b07c4b5dd51c0569929adbf7f4540f0a7c64bb7dd51c0b0404f5ebf7f454019cb4f05b7dd51c017b60b72bc7f454085faa765b5dd51c0a5cc17c5bc7f4540a946544db5dd51c0290d90c3bb7f45400835e8f0b5dd51c0e71d02a2bb7f4540d3382fa9b5dd51c0841c4aa3b87f454032891f08b5dd51c0304c01c4b87f454086425fd5b4dd51c0c659c7a7b67f4540a36f777bb5dd51c01a2a1087b67f45407302e495b5dd51c0729deba0b77f454096d28e76b7dd51c0968d7340b77f4540f508da89b7dd51c0c6257d10b87f4540bf620d17b9dd51c08a0dccc0b77f454066d58cb1b8dd51c08ca9aa86b37f454063e87d88b2dd51c0bbcbeac2b47f45401bc0b6d9b3dd51c0e447a1d1c27f45406e032d13b4dd51c04fe4ee18c37f45406e313f37b4dd51c013286211c37f4540",-71.464240492,42.997937376)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-28.0,2.0,-14.1,2.0,0,10.5); s.box(-28.2,2.2,-14.3,2.2,10.5,10.95,mat='roof')
    s.walls(2.0,21.0,-14.1,1.0,0,13.5); s.box(1.8,21.2,-14.3,1.2,13.5,13.95,mat='roof')
    s.walls(-28.0,-16.0,2.0,16.8,0,10.5); s.box(-28.2,-15.8,1.8,17.0,10.5,10.95,mat='roof')
    E=((-28.0,-14.1),(21.0,-14.1)); So=((-28.0,-14.1),(-28.0,16.8))
    for i in range(14):
        u=-26.2+i*2.05; t=(u+28.0)/49.0
        for h0,h1 in ((1.3,3.0),(4.4,6.2),(7.6,9.4)): s.win(E,t,1.0,h0,h1,'arch')
    for i in range(7):
        u=4.2+i*2.35; t=(u+28.0)/49.0
        for h0,h1 in ((1.3,3.0),(4.4,6.2),(7.6,9.4),(10.7,12.5)): s.win(E,t,1.0,h0,h1,'arch')
    for u in (-24.0,-16.5,-9.0,-1.5): s.win(E,(u+28.0)/49.0,1.4,0.1,3.0,'arch')
    for t in (0.15,0.35,0.55,0.75,0.92):
        for h0,h1 in ((1.3,3.0),(4.4,6.2),(7.6,9.4)): s.win(So,t,1.0,h0,h1,'arch')
    s.band(-28.0,2.0,-14.1,2.0,9.85,10.5,mat='trim',off=0.12)
    s.band(2.0,21.0,-14.1,1.0,12.85,13.5,mat='trim',off=0.12)
    s.band(-28.0,2.0,-14.1,2.0,3.35,3.65,mat='accent',off=0.06)
    s.band(-28.0,2.0,-14.1,2.0,6.55,6.85,mat='accent',off=0.06)
    for u in (-28.0,-20.5,-13.0,-5.5,2.0): s.box(u-0.28,u+0.28,-14.45,-14.1,0,10.5,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 14.0m from nomination story count + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
