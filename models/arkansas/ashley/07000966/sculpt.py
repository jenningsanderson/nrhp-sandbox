#!/usr/bin/env python3
"""Crossett Municipal Building (07000966), 307-309 Main St., Crossett, Ashley County, Arkansas.
Evidence: 1953 Art Deco brick municipal building, continuous concrete foundation, mainly flat roof, center crowned by pyramidal roof with decorative (copper) cupola over historic jail; north end library/police, center offices/courtroom, south fire department; west front: projecting north and south ends with limestone friezes, recessed wings with six three-paned awning windows each side of showpiece center entrance (limestone surround/frieze, flowerbeds, flagpole), limestone sills/accents; south facade large fire-truck/ambulance bays; east rear entrance and 1980s east extensions of north/south ends in similar materials. Section 7 read; photo pages viewed.
MATCH: nearest candidate, dist 12.5 m, score 27.5, margin 8.0, area 1677.0 m2, 32-point outline: merged footprint including east extensions (and possibly adjacent mass) - identity_held, footprint_problem merged. West Main St front and N-S linear plan fit; model occupies western/central portion, east additions lower.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000966"; NAME="Crossett Municipal Building"; GERS="dc713823-b032-49a7-90de-312991b42cfe"
ANG=0; EAVE=5.0; TOTAL=10.4
WALL=[0.52, 0.32, 0.26, 1]; ROOF=[0.42, 0.44, 0.45, 1]; ACCENT=[0.78, 0.74, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-91.96177489,33.1287163)
FOOTPRINTS=[
 {'gersId': 'dc713823-b032-49a7-90de-312991b42cfe', 'version': 4, 'outline': [[-91.9617525, 33.1287485], [-91.9617486, 33.1286621], [-91.9619912, 33.1286546], [-91.9619496, 33.1285705], [-91.9617556, 33.1285766], [-91.9617544, 33.12855], [-91.9618729, 33.1285088], [-91.9618631, 33.1285415], [-91.9619934, 33.1284962], [-91.9619898, 33.1284155], [-91.9616562, 33.1284258], [-91.9615695, 33.1284559], [-91.9615723, 33.1285183], [-91.9617099, 33.128514], [-91.9617129, 33.1285836], [-91.9615513, 33.1285886], [-91.9615535, 33.1286397], [-91.9617143, 33.1286737], [-91.9617177, 33.1287515], [-91.9616602, 33.1287714], [-91.961754, 33.1289607], [-91.9615252, 33.1289679], [-91.9615286, 33.1290453], [-91.9618216, 33.1290362], [-91.9618246, 33.1291045], [-91.9619242, 33.1291014], [-91.9619709, 33.1289461], [-91.9617632, 33.1289526], [-91.9617589, 33.1288562], [-91.9620331, 33.1288476], [-91.9620284, 33.12874], [-91.9617525, 33.1287485]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002000000029965b5a8dfd56c05c74b2d47a90404053feff498dfd56c00adeebff779040408cc2894391fd56c06fbd01c1779040409e190e9590fd56c07d5d86ff74904040ac2f5c678dfd56c0f403b232759040402fb253628dfd56c04df38e5374904040281a5a538ffd56c0c59ff2f972904040ab6e3f2a8ffd56c0e256410c74904040f1fdc34c91fd56c084544090729040407a85aa3d91fd56c056664aeb6f904040b83f72c68bfd56c0387bb1417090404030d5cc5a8afd56c037bd303e71904040544f8b668afd56c001b8a34973904040532faea78cfd56c0018a9125739040400b6943b48cfd56c0a6666a6d7590404048bb760e8afd56c0b8d15b9775904040adf6b0178afd56c0cf3b0444779040401da622ba8cfd56c07bad3a6178904040ff5e65c88cfd56c0cde7dced7a904040593739d78bfd56c07fd4cb947b9040400533a6608dfd56c0117cc2c881904040e911fea089fd56c0ed5d280582904040cbca40af89fd56c0ec996f8e8490404087252f7c8efd56c00480194284904040405fc4888efd56c01aa20a7f86904040c80e852a90fd56c0156f09658690404009cd64ee90fd56c02f39494e81904040c39f3c878dfd56c0f9ddcf8481904040c48833758dfd56c08471265c7e904040d98a47f391fd56c0841502147e904040aff490df91fd56c0f1d7648d7a90404029965b5a8dfd56c05c74b2d47a904040",-91.96177489,33.1287163)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: long N-S municipal block, projecting ends, recessed center, east additions
    s.walls(-20.0,5.0,14.0,36.0,0,5.0); s.box(-20.2,5.2,13.8,36.2,5.0,5.35,mat='roof')
    s.walls(-20.0,6.0,-33.0,-14.0,0,5.0); s.box(-20.2,6.2,-33.2,-13.8,5.0,5.35,mat='roof')
    s.walls(-16.5,6.0,-14.0,14.0,0,5.8)
    s.pyramid(-5.2,0,11.5,14.5,5.8,8.6)  # central pyramidal roof
    s.walls(5.0,22.5,18.0,35.5,0,4.4); s.box(4.8,22.7,17.8,35.7,4.4,4.7,mat='roof')  # 1980s east extension N
    s.walls(6.0,20.0,-22.0,-8.0,0,4.4); s.box(5.8,20.2,-22.2,-7.8,4.4,4.7,mat='roof')  # east extension S
    # STAGE2 openings/features
    Wc=((-16.5,14.0),(-16.5,-14.0)); Wn=((-20.0,36.0),(-20.0,14.0)); Ws=((-20.0,-14.0),(-20.0,-33.0))
    s.win(Wc,0.5,2.0,0.2,3.2,'door')  # main entrance, limestone surround
    for t in (0.08,0.18,0.28,0.72,0.82,0.92): s.win(Wc,t,1.7,1.6,3.4)  # six+six awning windows
    for seg in (Wn,Ws):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.7,1.6,3.4)
    Sf=((6.0,-33.0),(-20.0,-33.0))
    for t in (0.25,0.55,0.82): s.win(Sf,t,4.2,0.15,4.1,'door')  # fire/ambulance bays
    E=((6.0,-14.0),(6.0,14.0)); s.win(E,0.5,1.8,0.2,3.0,'door')
    for t in (0.2,0.8): s.win(E,t,1.7,1.6,3.4)
    # STAGE3 materials/refinement
    s.cyl(-5.2,0,1.5,8.6,9.6,mat='trim',seg=8)  # cupola drum
    s.cone(-5.2,0,1.9,9.6,10.7,mat='accent',seg=8)  # copper cupola cap
    for v0,v1 in ((14.0,36.0),(-33.0,-14.0)):
        s.band(-20.0,5.0,v0,v1,4.55,5.0,mat='trim',off=0.09)  # limestone frieze/parapet
    s.band(-16.5,6.0,-14.0,14.0,5.35,5.8,mat='trim',off=0.09)
    s.box(-17.6,-16.4,-3.2,3.2,3.35,3.85,mat='trim')  # entrance frieze (lettering not modelled)
    s.column(-18.6,0,0,7.5,0.06,mat='trim')  # flagpole
    for v in (-4.2,4.2): s.box(-17.8,-16.6,v-1.4,v+1.4,0,0.55,mat='trim')  # limestone flowerbeds
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 10.4m from nomination form/photo proportion (see README gaps).",photo_credit="NRHP nomination Text PDF photo pages / secondary as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
