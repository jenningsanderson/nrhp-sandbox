#!/usr/bin/env python3
"""Eastburn, Davis, Farm (Corner Ketch Rd. SE of Wilmington-Landenberg Rd., Newark).
Evidence: Text Sec.7 + Photos 27 (dwelling from west),28 (barn, not modelled),29 (tenant house, not modelled) viewed. Farm: c.1825 barn, c.1850 dwelling, stone tenant house, five outbuildings, eight contributing; modelled building is the main house: 'three story, double pile, stuccoed stone building with a pyramidal roof that is crowned by a flat-roofed belvedere. The facade has a symmetrical, four bay arrangement with two center doors... Six-over-six sash windows light the first and second floors, while the upper story has three-over-three sash eyebrow windows. A two bay, shed-roofed porch with four square columns shelters the two facade entrances. A two story, hip-roofed service wing extends from the rear.' Photo 27: pale stucco, shallow pyramidal roof, square belvedere, centre porch, chimneys at side.
MATCH: REASSIGNED from top candidate: top 85541ea1 (score 53.3, 16.7 m, 105.4 m2, unnamed) rejected by size/name as tenant house/outbuilding, not the principal dwelling. Chosen named house candidate 'David Eastburn Farm', class house, 253.6 m2, over equally-scored named barn candidate 00f68dd7 (243.5 m2, class barn) as the principal dwelling; barn/tenant house/outbuildings not modelled (complex rule). Identity confident for house; footprint merges main block, porch bulge and rear service wing.
Frame u at 123 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above. Uncertainties: Porch depth in footprint bulge (~5 m) is over-deep vs Photo 27; modelled at 2.2 m. Rear-wing fenestration and side bays inferred; barn/tenant house excluded."""
import math, sys
from pathlib import Path
REF="86003087"; NAME="Eastburn, Davis, Farm"; GERS="230fadde-941a-4856-9331-963d6676f9ed"
ANG=123; EAVE=9.2; TOTAL=13.9
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-75.73650568461538, 39.746998576923076)
FOOTPRINTS=[
 {'gersId': '230fadde-941a-4856-9331-963d6676f9ed', 'version': 2, 'outline': [[-75.7365758, 39.7469962], [-75.7366222, 39.7469656], [-75.7365838, 39.7469281], [-75.7365329, 39.746957], [-75.7365087, 39.7469364], [-75.7364458, 39.7469681], [-75.7364317, 39.7469544], [-75.7363359, 39.7470094], [-75.7364068, 39.7470931], [-75.7364685, 39.7470663], [-75.7364873, 39.7470828], [-75.7365987, 39.7470279], [-75.7365758, 39.7469962]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000009a01d30e24ef52c03e9e4c929ddf43407ca070d124ef52c0579e9b919cdf4340dcf0603024ef52c051fb08579bdf4340657be35a23ef52c0574277499cdf43400cee62f522ef52c09318a99c9bdf4340b39190ed21ef52c0df5394a69cdf434036cf6cb221ef52c039cda7339cdf4340ba579c2020ef52c0fd6607019edf434054a3fc4921ef52c09cc827bfa0df43403082c64c22ef52c0cc3857de9fdf4340d6daa09b22ef52c0bab3c068a0df4340acb1df6e24ef52c08bd9379c9edf43409a01d30e24ef52c03e9e4c929ddf4340",-75.73650568461538,39.746998576923076)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-7.4,7.0,-6.4,5.0,0,9.2)  # main double-pile block, facade SW (+v)
    s.roof_hip(-7.4,7.0,-6.4,5.0,9.2,12.0,inset=5.2,over=0.45)  # pyramidal roof
    s.walls(-2.0,2.0,-2.7,1.3,11.7,13.6)  # flat-roofed belvedere
    s.box(-2.3,2.3,-3.0,1.6,13.6,13.9,mat='roof')
    s.walls(-6.9,4.5,-12.8,-6.4,0,6.4)  # two-story rear service wing
    s.roof_hip(-6.9,4.5,-12.8,-6.4,6.4,8.6,inset=3.0,over=0.35)
    s.box(-3.1,3.1,5.0,7.2,0,0.35,mat='trim')  # porch deck (footprint bulge over-deep)
    s.roof_shed_v(-3.1,3.1,5.0,7.4,4.3,3.7,over=0.25)  # two-bay shed porch roof
    for u in (-2.8,-0.95,0.95,2.8): s.column(u,7.0,0.35,3.7,0.16)  # four square columns
def openings(s):
    for u in (-1.8,1.8):  # two centre facade doors
        s.win(((u-0.6,5.0),(u+0.6,5.0)),0.5,1.05,0.35,2.9,"door")
    for u in (-5.4,5.4): s.win(((u-0.55,5.0),(u+0.55,5.0)),0.5,0.95,1.1,2.9)
    for u in (-5.4,-1.8,1.8,5.4):  # second floor six-over-six
        s.win(((u-0.55,5.0),(u+0.55,5.0)),0.5,0.95,4.4,6.2)
        s.win(((u-0.45,5.0),(u+0.45,5.0)),0.5,0.8,7.6,8.7)  # eyebrow windows
    for v in (-3.5,1.5):  # side elevations, inferred rhythm
        for h0,h1 in ((1.1,2.9),(4.4,6.2),(7.6,8.7)):
            s.win(((7.0,v-0.5),(7.0,v+0.5)),0.5,0.9,h0,h1)
            s.win(((-7.4,v+0.5),(-7.4,v-0.5)),0.5,0.9,h0,h1)
    for u in (-4.5,-1.0,2.5):  # rear wing windows
        s.win(((u+0.5,-12.8),(u-0.5,-12.8)),0.5,0.9,1.0,2.7)
        s.win(((u+0.5,-12.8),(u-0.5,-12.8)),0.5,0.9,3.9,5.6)
    s.win(((-0.55,1.3),(0.55,1.3)),0.5,0.9,12.1,13.3)  # belvedere window, Photo 27
    s.win(((2.0,-1.2),(2.0,-0.2)),0.5,0.8,12.1,13.3)
    s.win(((-2.0,-0.2),(-2.0,-1.2)),0.5,0.8,12.1,13.3)
def refine(s):
    s.band(-7.4,7.0,-6.4,5.0,8.95,9.25,mat='trim',off=0.1)  # eave cornice
    s.band(-7.4,7.0,-6.4,5.0,0,0.45,mat='trim',off=0.08)  # plinth
    s.chimney(6.2,-0.7,9.2,12.3,0.85,mat='wall'); s.chimney(-6.6,-0.7,9.2,12.3,0.85,mat='wall')
    s.steps(((-3.1,7.2),(3.1,7.2)),0.5,w=3.4,top=0.35,n=2)
    s.band(-2.0,2.0,-2.7,1.3,13.35,13.6,mat='trim',off=0.08)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2 m, pyramidal roof to 12.0 m belvedere base, belvedere to 13.9 m total from Photo 27 proportions (three stories+eyebrow); Overture height 5.23 m is far below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
