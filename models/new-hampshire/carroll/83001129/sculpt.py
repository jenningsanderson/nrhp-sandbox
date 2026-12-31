#!/usr/bin/env python3
"""Brewster Memorial Hall (83001129), S. Main and Union Sts., Wolfeboro.
Evidence read/viewed: NPS nomination Section 7 (OCR text) + Photos PDF page 1 rendered/viewed. Romanesque Revival brick (common bond Flemish variation, red cement), slate roofs, copper ridge/finials; two-story hip-roofed main block, 101 ft SW clock tower square plan projecting south/west with pyramidal roof, shorter three-story SE tower pyramidal, 1.5-story gable rear wing offset east with two cross gables; south facade five storefronts with plate glass/transoms, five large 12/2 arched second-story windows with 8-pane tympanums and brick hoodmoulds, central brick gable dormer; tower entry compound semicircular arch, granite steps, balconied arched window, clock faces in recessed arched panels with louvers/columns, sawtooth brick courses. Photo 1 viewed from SW: clock tower left, hip roof, east tower, wing gable right with tall chimney.
MATCH: confident reassignment: REJECTED top 7b74707d (2065m2, class school, merged school block, point-in) for candidate 099547f2 named Wolfeboro Town Hall, 685m2, 15.8m, main-block+NE-wing shape matching Section 7. Chosen 099547f2-452e-49c7-bfdd-bd9a0148145b v2 score 24.2 dist 15.8m area 685m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean, never NRHP point [-71.20984856499996, 43.58494896700006].
Frame: u at -3.4deg, front toward +v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001129"; NAME="Brewster Memorial Hall"; GERS="099547f2-452e-49c7-bfdd-bd9a0148145b"
ANG=-3.4; EAVE=9.0; TOTAL=30.8
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.23, 0.25, 0.28, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-71.21018898333334,43.58479526666667)
FOOTPRINTS=[
 {'gersId': '099547f2-452e-49c7-bfdd-bd9a0148145b', 'version': 2, 'outline': [[-71.2104385, 43.5848453], [-71.2104528, 43.5846687], [-71.2103296, 43.5846635], [-71.2103271, 43.5846944], [-71.210063, 43.5846831], [-71.2100586, 43.5847372], [-71.2100881, 43.5847385], [-71.2100795, 43.5848444], [-71.2100537, 43.5848433], [-71.2100417, 43.5849928], [-71.210161, 43.5849979], [-71.2101742, 43.5848341], [-71.2104385, 43.5848453]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000006fd40ad377cd51c0125cf635dcca45408156050f78cd51c057bf886cd6ca45405e58480a76cd51c01bd5e940d6ca45409afdcbff75cd51c0c1131f44d7ca454061c614ac71cd51c00f8354e5d6ca4540964fa09971cd51c0976027abd8ca4540d7b15b1572cd51c0261b0fb6d8ca4540d88349f171cd51c0d79f692edcca4540d8f9128571cd51c072642f25dcca4540f612be5271cd51c09f32480be1ca454042791f4773cd51c0455d1036e1ca4540a1dd7c7e73cd51c0f58a02d8dbca45406fd40ad377cd51c0125cf635dcca4540",-71.21018898333334,43.58479526666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: main block u -20.4..8.5 v -11.8..5.9; SW clock tower square
    # u -20.4..-13.4 v -15.2..-8.2; east tower u 5.0..10.9 v -11.8..5.9;
    # rear library wing u 0.9..10.6 v 5.9..22.5.
    s.walls(-20.4,8.5,-11.8,5.9,0,9.0); s.roof_hip(-20.4,8.5,-11.8,5.9,9.0,14.0,7.0,over=0.4)
    s.walls(-20.4,-13.4,-15.2,-8.2,0,23.0); s.pyramid(-16.9,-11.7,3.9,3.9,23.0,30.8)
    # Stage-5: SE tower is a square tower at the south end (was a 17.7 m
    # long block under an elongated pyramid); the east range behind it is a
    # lower hip-roofed annex at main-block eave height.
    s.walls(5.0,10.9,-11.8,-5.9,0,12.0); s.pyramid(7.95,-8.85,3.25,3.25,12.0,16.4)
    s.walls(5.0,10.9,-5.9,5.9,0,9.0); s.roof_hip(5.0,10.9,-5.9,5.9,9.0,12.6,4.0,over=0.35)
    s.walls(0.9,10.6,5.9,22.5,0,6.0); s.roof_gable(0.9,10.6,5.9,22.5,6.0,9.8,axis="v",over=0.35)
    s.roof_gable(6.0,12.2,10.0,17.0,5.6,8.6,axis="u",over=0.25)  # east cross gable
    # STAGE2 openings/features
    F=((-13.4,-11.8),(5.0,-11.8))
    for i in range(5):
        t=0.1+i*0.2; s.win(F,t,2.9,0.3,3.7); s.win(F,t,1.9,5.0,8.3,'arch')
    s.win(((-20.4,-15.2),(-13.4,-15.2)),0.5,2.2,0.8,4.2,'door')
    s.win(((-20.4,-15.2),(-13.4,-15.2)),0.5,1.8,5.2,8.4,'arch')
    s.win(((-20.4,-8.2),(-20.4,-15.2)),0.35,1.6,1.2,4.0,'arch'); s.win(((-20.4,-8.2),(-20.4,-15.2)),0.7,1.6,1.2,4.0,'arch')
    s.win(((-20.4,-8.2),(-20.4,-15.2)),0.5,1.6,5.2,8.4,'arch')
    for t in (0.22,0.5,0.78):
        s.win(((5.0,-11.8),(10.9,-11.8)),t,1.3,4.6,10.8,'arch')
        s.win(((10.9,-11.8),(10.9,-5.9)),t,1.3,4.6,10.8,'arch')
        s.win(((10.9,-5.9),(10.9,5.9)),t,1.3,4.6,8.3,'arch')
        s.win(((5.0,-11.8),(10.9,-11.8)),t,2.2,0.3,3.7)
    s.win(((-20.4,5.9),(-20.4,-8.2)),0.45,1.8,5.0,8.3,'arch')
    s.win(((-20.4,5.9),(-20.4,-8.2)),0.75,1.1,6.0,7.4,'disc')
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(((8.5,5.9),(-20.4,5.9)),t,1.9,5.0,8.3,'arch')
    # wing: north gable tall windows, east arched group, south arch entry
    for t in (0.2,0.4,0.6,0.8): s.win(((0.9,22.5),(10.6,22.5)),t,1.4,1.0,5.2)
    for t in (0.25,0.5,0.75): s.win(((10.6,5.9),(10.6,22.5)),t,1.4,1.2,5.0,'arch')
    s.dormer(-4.2,-9.6,'S',9.2,w=2.6,h=2.2,depth=2.2)  # central south dormer
    s.dormer(-4.2,3.8,'N',9.2,w=2.2,h=1.8,depth=2.0)
    # STAGE3 refinement: clock faces, sawtooth/cornice bands, balcony, steps, finials
    # Stage-5: clock faces recessed in arched panels (were 3 m discs):
    # arched panel + smaller dial + louver slats below each face
    for seg in (((-20.4,-15.2),(-13.4,-15.2)),((-20.4,-8.2),(-20.4,-15.2)),
                ((-13.4,-15.2),(-13.4,-8.2))):
        s.win(seg,0.5,1.9,17.4,21.6,'arch',mat='trim')
        s.win(seg,0.5,1.35,18.55,21.05,'disc')
        for h in (17.75,18.05): s.win(seg,0.5,1.2,h,h+0.16,mat='accent')
    for h in (14.6,22.3): s.band(-20.4,-13.4,-15.2,-8.2,h,h+0.45,mat='accent',off=0.12)
    s.band(-20.4,8.5,-11.8,5.9,8.55,9.0,mat='accent',off=0.14)
    s.band(5.0,10.9,-11.8,-5.9,11.55,12.0,mat='accent',off=0.14)
    s.band(5.0,10.9,-5.9,5.9,8.55,9.0,mat='accent',off=0.14)
    s.band(0.9,10.6,5.9,22.5,5.6,6.0,mat='accent',off=0.12)
    s.box(-18.3,-15.5,-16.1,-15.2,4.9,5.25,mat='trim'); s.rail(((-18.3,-16.05),(-15.5,-16.05)),5.25,6.1,n=7)
    s.steps(((-20.4,-15.2),(-13.4,-15.2)),0.5,w=3.2,top=0.8,n=4)
    s.cone(-16.9,-11.7,0.28,30.8,32.0,mat='accent',seg=8); s.cone(7.95,-8.85,0.24,16.4,17.4,mat='accent',seg=8)
    s.chimney(9.2,18.5,7.5,11.5,w=1.3,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 30.8m from nomination form, stated dimensions where given, and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
