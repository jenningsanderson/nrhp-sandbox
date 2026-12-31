#!/usr/bin/env python3
"""Busiel--Seeburg Mill (71000047), Mill St., Laconia, NH.
Evidence: Text + Photos viewed: Busiel-Seeburg granite hosiery mill begun 1853, eastern half + 1878 western half, 3 stories + attic over basement, brick, granite sills/lintels, dentiled cornice/gable banding, arched attic window west end, square attic windows east end, south stair tower offset into earlier half with double door, 3 front windows, arched top-story windows with dentil/keystone, heavy cornice, octagonal cupola pointed roof. Photo gable end from SW + tower confirms dormer/monitor row.
MATCH: Reassigned confident: REJECTED top 4807b6f0 'Belknap Mill' (that is 71000046, point-in-footprint there); chose f84992c0 score50.0 exact OSM name 'Busiel-Seeburg Mill' area361.2m2 dist62.7m to locator point across Mill St/river bend. Parking footprint b7c8b6d7 rejected.
Frame: u at -13 deg from east, explicit dimensions rooted in Overture footprint
f84992c0-d15d-4aae-b2a7-58eb982872f3 v2 area 361.2 m2 score 50.0 dist 62.7 m.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="71000047"; NAME="Busiel--Seeburg Mill"; GERS="f84992c0-d15d-4aae-b2a7-58eb982872f3"
ANG=-13; EAVE=11.0; TOTAL=14.6
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.95, 0.94, 0.9, 1]; TEXTURE="brick"
ANCHOR=(-71.468174767,43.527947167)
FOOTPRINTS=[{'gersId': 'f84992c0-d15d-4aae-b2a7-58eb982872f3', 'version': 2, 'outline': [[-71.4679728, 43.5278994], [-71.4679433, 43.5279903], [-71.4683537, 43.5280603], [-71.4683832, 43.5279694], [-71.4682051, 43.527939], [-71.4682125, 43.5279163], [-71.4681873, 43.527912], [-71.4681612, 43.5279075], [-71.4681538, 43.5279303], [-71.4679728, 43.5278994]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000b9da2f44f3dd51c0fd49213592c34540787874c8f2dd51c0788da72f95c345407a1dcc81f9dd51c07168db7a97c34540bc7f87fdf9dd51c0f624558094c3454082148612f7dd51c038a4518193c3454005c58f31f7dd51c03ec3e5c292c34540c379ddc7f6dd51c03e95d39e92c3454064d0645af6dd51c014e8137992c34540e11f5b3bf6dd51c0a388563893c34540b9da2f44f3dd51c0fd49213592c34540",-71.468174767,43.527947167)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-16.9,17.1,-1.4,8.9,0,11.0)
    s.roof_gable(-16.9,17.1,-1.4,8.9,11.0,14.6,axis='u',over=0.28)
    s.walls(-2.2,2.1,-4.0,-1.4,0,13.2)
    s.box(-2.45,2.35,-4.25,-1.2,13.2,13.7,mat='trim')
    # Openings/features
    for u in (-14.5,-11.5,-8.5,-5.5,4.5,7.5,10.5,13.5,15.8):
        for h0,h1 in ((1.0,3.0),(4.0,6.2),(7.2,9.4)):
            s.win(((-16.9,-1.4),(17.1,-1.4)),(u+16.9)/34.0,1.2,h0,h1)
    for u in (-14.5,-11.0,-7.5,-4.0,0.0,4.0,7.5,11.0,14.5):
        for h0,h1 in ((1.0,3.0),(4.0,6.2),(7.2,9.4)):
            s.win(((17.1,8.9),(-16.9,8.9)),(17.1-u)/34.0,1.2,h0,h1)
    s.win(((-2.2,-4.0),(2.1,-4.0)),0.5,1.7,0.2,2.9,'door')
    for h0,h1 in ((3.8,6.0),(7.0,9.2)): s.win(((-2.2,-4.0),(2.1,-4.0)),0.5,1.15,h0,h1)
    s.win(((-2.2,-4.0),(2.1,-4.0)),0.5,1.15,10.6,12.7,'arch')
    for v in (0.8,3.8,6.8):
        for h0,h1 in ((1.0,3.0),(4.0,6.2),(7.2,9.4)):
            s.win(((-16.9,8.9),(-16.9,-1.4)),(8.9-v)/10.3,1.15,h0,h1)
            s.win(((17.1,-1.4),(17.1,8.9)),(v+1.4)/10.3,1.15,h0,h1)
    s.win(((-16.9,8.9),(-16.9,-1.4)),0.5,1.1,11.4,13.4,'arch')
    # Materials/refinement
    s.cyl(0.0,-2.7,1.55,13.7,15.6,mat='trim',seg=8)
    s.cone(0.0,-2.7,1.95,15.6,18.6,mat='roof',seg=8)
    s.box(-0.08,0.08,-2.78,-2.62,18.6,19.5,mat='accent')
    for u in (-12.0,-8.0,6.0,10.0,14.0): s.dormer(u,-0.6,'S',11.3,w=1.2,h=1.4,depth=1.6)
    s.band(-16.9,17.1,-1.4,8.9,10.5,11.0,mat='trim',off=0.1)
    s.chimney(15.8,3.8,12.6,15.4,w=0.95,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 14.6m from nomination form/photo proportion (Overture height 12.465235710144043 not used as sole source).",photo_credit="NRHP nomination Photos PDF / web evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
