#!/usr/bin/env python3
"""79000634 Harlan and Hollingsworth Office Building (New Castle County, Delaware).
Evidence: NPS Text Sec.7 + Photos 5-6 exterior (1-4 interior) viewed. Three-story detached rectangular Flemish-bond brick building, two small rear wings, molded copper modillion cornice, facade stepped up to centre with granite name block in central parapet (lettering not modelled), centred entry with classical pediment and stone pillars, two large decorated copper-faced bay windows projecting from each face of the right (east) corner of the second story, other windows very large multi-paned casements, triangular skylights on third floor (roof, not modelled as geometry beyond low ridges).
Footprint UV (ang -25): main bar u-18.76..18.52 v-3.9..11.64 with central facade projection u-6.36..6.36 to v12.79; connector u-9.9..9.86 v-6..-3.7; rear-wing bar u-12..12.44 v-16.19..-5.92; courtyards either side of connector. Facade v+.
Anchor = footprint ring vertex-mean, never the NRHP point. Bespoke
sculpt.py, no procedural generator; explicit dimensions from evidence.
Stages: massing / openings / refine (stage-1/2/3 in rounds/)."""
import sys
from pathlib import Path
REF="79000634"; NAME="Harlan and Hollingsworth Office Building"; GERS="853dcad8-2056-43cf-ab3a-8603c97f3c81"
ANG=-25; EAVE=11.4; TOTAL=13.0
WALL=[0.52, 0.3, 0.23, 1]; ROOF=[0.3, 0.32, 0.34, 1]; ACCENT=[0.14, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.55603865, 39.738414475)
FOOTPRINTS=[
 {'gersId': '853dcad8-2056-43cf-ab3a-8603c97f3c81', 'version': 2, 'outline': [[-75.5561978, 39.738411], [-75.5562457, 39.7383276], [-75.5559884, 39.7382356], [-75.5559362, 39.7383184], [-75.5559638, 39.7383278], [-75.5559516, 39.7383461], [-75.5558606, 39.7383137], [-75.5557862, 39.7384386], [-75.5559146, 39.7384853], [-75.5559088, 39.738494], [-75.5560413, 39.7385431], [-75.5560486, 39.738534], [-75.5561796, 39.7385816], [-75.5562565, 39.7384543], [-75.5561628, 39.7384202], [-75.5561759, 39.7384003], [-75.5561978, 39.738411]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000011000000dc46a8be98e352c0da006c4084de43409a82908799e352c0f9ddcf8481de434025bd5e5095e352c0195f0f817ede4340676a6d7594e352c07c04a33781de4340a2b030e994e352c0235d7d8681de43402b0a05b694e352c08850002082de4340a388563893e352c029d8351081de43405c24480092e352c0518df22785de43409c97d41a94e352c0d309b2af86de4340c0e3800294e352c06825adf886de43406cae3f2e96e352c0de978e9488de434024ffdd4c96e352c0f67d384888de4340f32c527298e352c0b4b684d789de4340ffebdcb499e352c0980ba6ab85de43401d50db2b98e352c057da988d84de4340b254cd6298e352c0a5eda9e683de4340dc46a8be98e352c0da006c4084de4340",-75.55603865,39.738414475)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-18.76,18.52,-3.9,11.64,0,11.4)  # main three-story bar
    s.walls(-6.36,6.36,11.64,12.79,0,11.4)  # central facade projection
    s.walls(-9.9,9.86,-6.0,-3.7,0,10.6)  # connector
    s.walls(-12.0,12.44,-16.19,-5.92,0,10.6)  # rear-wing bar
    s.box(-18.9,18.66,-4.04,11.78,11.4,12.0,mat='wall')  # parapet cap, main
    s.box(-6.5,6.5,11.5,12.93,11.4,12.55,mat='wall')  # stepped central parapet
    s.box(-4.2,4.2,11.5,12.93,12.55,13.0,mat='wall')
    s.box(-12.14,12.58,-16.33,-5.78,10.6,11.15,mat='wall')  # rear parapet
    s.box(-18.4,18.2,-3.5,11.3,11.95,12.08,mat='roof')  # flat roof field
    s.box(-11.7,12.15,-15.9,-6.2,11.1,11.22,mat='roof')
def openings(s):
    bays=[-16.2,-13.0,-9.8,-6.6,-3.3,0.0,3.3,6.6,9.8,13.0,16.2]
    for u in bays:  # facade: very large multi-paned casements
        v=12.79 if abs(u)<=6.36 else 11.64
        if u!=0.0: s.win(((u-1.05,v),(u+1.05,v)),0.5,2.0,0.9,4.1)
        s.win(((u-1.05,v),(u+1.05,v)),0.5,2.0,4.9,8.1)
        s.win(((u-0.8,v),(u+0.8,v)),0.5,1.5,8.9,10.9)
    s.win(((-1.1,12.79),(1.1,12.79)),0.5,2.0,0.15,3.6,"door")  # double doors, iron grille
    for u in (-16.2,-12.5,-8.8,8.8,12.5,16.2):  # main rear (courtyard) faces
        s.win(((u-1.0,-3.9),(u+1.0,-3.9)),0.5,1.9,0.9,4.1)
        s.win(((u-1.0,-3.9),(u+1.0,-3.9)),0.5,1.9,4.9,8.1)
        s.win(((u-0.75,-3.9),(u+0.75,-3.9)),0.5,1.4,8.9,10.9)
    for u in (-9.5,-6.0,-2.5,1.0,4.5,8.0,11.0):  # rear-wing bar, south face
        s.win(((u-1.0,-16.19),(u+1.0,-16.19)),0.5,1.9,0.9,4.0)
        s.win(((u-1.0,-16.19),(u+1.0,-16.19)),0.5,1.9,4.8,7.9)
        s.win(((u-0.75,-16.19),(u+0.75,-16.19)),0.5,1.4,8.7,10.3)
    for v in (0.5,4.0,7.5):  # end walls
        s.win(((-18.76,v-1.0),(-18.76,v+1.0)),0.5,1.9,0.9,4.1)
        s.win(((-18.76,v-1.0),(-18.76,v+1.0)),0.5,1.9,4.9,8.1)
        s.win(((18.52,v-1.0),(18.52,v+1.0)),0.5,1.9,0.9,4.1)
    s.win(((18.52,6.5),(18.52,8.5)),0.5,1.9,8.9,10.9)
def refine(s):
    s.band(-18.76,18.52,-3.9,11.64,11.05,11.4,mat='trim',off=0.16)  # copper modillion cornice line
    s.band(-18.76,18.52,-3.9,11.64,4.45,4.75,mat='trim',off=0.08)  # string courses
    s.band(-18.76,18.52,-3.9,11.64,8.45,8.7,mat='trim',off=0.08)
    s.band(-12.0,12.44,-16.19,-5.92,10.3,10.6,mat='trim',off=0.12)
    # copper-faced corner bay windows, second story, east corner both faces
    s.box(15.1,17.6,11.64,12.55,4.75,8.3,mat='accent'); s.box(14.95,17.75,11.55,12.7,8.3,8.6,mat='trim')
    s.box(18.52,19.43,8.6,11.1,4.75,8.3,mat='accent'); s.box(18.43,19.58,8.45,11.25,8.3,8.6,mat='trim')
    # centred entry: stone pillars + classical pediment
    s.column(-1.7,13.55,0.15,3.9,0.22); s.column(1.7,13.55,0.15,3.9,0.22)
    s.box(-2.3,2.3,12.79,13.85,3.9,4.25,mat='trim')
    s.roof_gable(-2.3,2.3,12.79,13.85,4.25,5.0,axis="v",over=0.1,mat='trim',gable='trim')
    s.steps(((-1.1,13.85),(1.1,13.85)),0.5,w=2.6,top=0.3,n=2)
    s.box(-2.6,2.6,12.79,12.9,12.0,12.5,mat='trim')  # granite name block (lettering not modelled)
    # low triangular skylight ridges, third floor
    s.roof_gable(-14,14,0.5,3.5,12.08,12.55,axis="u",over=0.05,mat='accent',gable='accent')
    s.roof_gable(-14,14,5.0,8.0,12.08,12.55,axis="u",over=0.05,mat='accent',gable='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Three stories: parapet 12.0 m, stepped central parapet 13.0 m from Photo 6 proportions; Overture height 8.0 m / 3 floors understates parapet, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
