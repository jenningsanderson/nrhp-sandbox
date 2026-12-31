#!/usr/bin/env python3
"""Clearfield Farm (SR 485, 1.5 mi. N of Smyrna Landing, Smyrna).
Evidence: Text Sec.7 + Photos pp.1-2 viewed. 'four-bay, two-story plus attic structure, one room deep. A lower wing continues the axis of the main body, and is joined to a cross-axis rear wing'; west front Flemish bond, belt course, beveled water course; entry 'north center bay' with rectangular light + 'simple pedimented portico'; 'roof is symmetrically balanced with two dormers and two chimneys which occur at the north and south walls'; 'north and south facades are stuccoed and lack fenestration on the two main floors'; rear east 3 bays, one dormer. Photos: white-painted brick, blank stucco gable ends with small attic window, tall end chimneys, lower white wing with chimney and row of small windows.
MATCH: Top candidate accepted: exact name 'Clearfield Farm', dist 2.2 m, score 62.8, 178.8 m2 = main + lower/cross wing in one L footprint.
Form: Main u[-3.2,11.9] v[-7.0,0.9] (u=NW-to-SE axis, front v- side), gable axis u; lower wing u[-7.4,-1.3] v[-1.4,2.2] gable axis u continuing main axis, joined to cross-axis rear wing u[-7.4,-1.3] v[2.2,7.6] gable axis v, both pale and low.
Uncertainties: Wing split at v=2.2 between lower-axis and cross-axis parts inferred from Sec.7 + Photo p.2 within footprint NW arm; compass labels rotated ~45 deg vs footprint; rear window sizes varied per text, approximated; anchor unverified.
Frame u at -50 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000540"; NAME="Clearfield Farm"; GERS="d96d8959-157a-40fb-8056-1ed9df216ebc"
ANG=-50; EAVE=6.4; TOTAL=9.8
# white-painted brick vs cream wing trim
WALL=[0.88, 0.86, 0.80, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.13, 0.16, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.60146205555556, 39.328907655555554)
FOOTPRINTS=[
 {'gersId': 'd96d8959-157a-40fb-8056-1ed9df216ebc', 'version': 2, 'outline': [[-75.6015412, 39.3288916], [-75.6014252, 39.3287854], [-75.6013537, 39.3288321], [-75.6014523, 39.3289224], [-75.6013915, 39.3289621], [-75.6014401, 39.3290065], [-75.6015222, 39.3289528], [-75.6014911, 39.3289244], [-75.6015412, 39.3288916]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000954ca9a67fe652c0edf6b41e19aa4340603f1fc07de652c07e33d6a315aa434008b53a947ce652c000b0952b17aa4340a8a6c9317ee652c0ff7513211aaa4340ea25c6327de652c0ce8f1a6e1baa434031009efe7de652c0f1d58ee21caa43405a34f8567fe652c0bdf616201baa434072d586d47ee652c09f6dda311aaa4340954ca9a67fe652c0edf6b41e19aa4340",-75.60146205555556,39.328907655555554)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-3.4,12.1,-7.2,1.1,0,0.4,mat='trim'); s.box(-7.6,-1.1,-1.6,7.8,0,0.4,mat='trim')
    s.walls(-3.2,11.9,-7.0,0.9,0,6.4)  # main block, white-painted brick, 4 bays, 2 story + attic
    s.roof_gable(-3.2,11.9,-7.0,0.9,6.4,9.8,axis="u",over=0.4)
    s.walls(-7.4,-1.3,-1.4,2.2,0,3.5,mat='trim')  # lower wing continuing main axis (Sec.7), one story
    s.roof_gable(-7.4,-1.3,-1.4,2.2,3.5,5.1,axis="u",over=0.3,gable='trim')  # ridge along u, as main
    s.walls(-7.4,-1.3,2.2,7.6,0,3.5,mat='trim')  # cross-axis rear wing (Sec.7, Photo p.2)
    s.roof_gable(-7.4,-1.3,2.2,7.6,3.5,5.3,axis="v",over=0.3,gable='trim')  # ridge along v: cross axis, gable end at rear
    s.box(-1.3,1.5,-1.4,2.6,0,2.6,mat='trim')  # shed link main-to-wing (Photo p.2)
    s.roof_shed_v(-1.3,1.5,-1.6,2.8,3.2,2.6,over=0.15)
def openings(s):
    bays=[-1.0,2.6,6.2,9.8]  # four front bays; entry north-center = NW-center bay u=2.6 in uv
    for i,u in enumerate(bays):
        if i==1: s.win(((u-0.6,-7.0),(u+0.6,-7.0)),0.5,1.2,0.4,3.0,"door")
        else: s.win(((u-0.55,-7.0),(u+0.55,-7.0)),0.5,1.1,1.1,3.2)
        s.win(((u-0.55,-7.0),(u+0.55,-7.0)),0.5,1.1,4.0,6.0)
    for u in (0.5,5.5,10.0):  # rear 3 bays, varied sizes
        s.win(((u-0.45,0.9),(u+0.45,0.9)),0.5,0.9,1.2,2.9); s.win(((u-0.5,0.9),(u+0.5,0.9)),0.5,1.0,4.0,5.9)
    s.win(((4.9,0.9),(6.1,0.9)),0.5,1.1,0.4,2.8,"door")
    # blank stucco gable ends: only small attic window (Photos)
    s.win(((-3.2,-3.5),(-3.2,-2.6)),0.5,0.8,7.2,8.3); s.win(((11.9,-3.5),(11.9,-2.6)),0.5,0.8,7.2,8.3)
    for u in (-6.6,-5.4,-4.2,-3.0): s.win(((u-0.4,-1.4),(u+0.4,-1.4)),0.5,0.8,1.6,2.7)  # wing small-window row (Photo p.2)
    for v in (3.6,6.2): s.win(((-7.4,v-0.45),(-7.4,v+0.45)),0.5,0.9,1.2,2.9)  # cross-wing side
    for u in (-6.2,-5.2): s.win(((u-0.4,7.6),(u+0.4,7.6)),0.5,0.8,1.6,2.7)  # rear gable-end small windows (Photo p.2)
    s.win(((-3.9,7.6),(-2.9,7.6)),0.5,1.0,0.2,2.5,"door")  # rear gable-end door
    s.win(((-4.75,7.6),(-3.95,7.6)),0.5,0.8,3.8,4.7)  # rear gable attic window
def refine(s):
    s.band(-3.2,11.9,-7.0,0.9,3.7,3.92,mat='trim',off=0.07)  # belt course below 2nd-story windows
    s.band(-3.2,11.9,-7.0,0.9,0.4,0.75,mat='trim',off=0.09)  # beveled water course
    for u in (0.8,7.8): s.dormer(u,-6.2,"S",6.7,w=1.1,h=1.3,depth=1.3)  # two front dormers
    s.dormer(7.5,0.1,"N",6.7,w=1.1,h=1.3,depth=1.3)  # one rear dormer between south bays
    s.chimney(-3.0,-3.05,8.6,10.6,w=1.15); s.chimney(11.7,-3.05,8.6,10.6,w=1.15)  # tall gable-end chimneys
    s.chimney(-4.35,4.9,4.6,6.4,w=0.8,mat='trim')  # wing chimney on cross-axis ridge (Photo p.2)
    # pedimented portico at entry
    s.roof_gable(1.3,3.9,-8.6,-6.9,3.35,4.15,axis="v",over=0.15)
    s.column(1.55,-8.35,0.4,3.35,0.09); s.column(3.65,-8.35,0.4,3.35,0.09)
    s.box(1.2,4.0,-8.7,-6.9,0.15,0.4,mat='trim'); s.steps(((3.2,-7.0),(2.0,-7.0)),0.5,w=1.6,top=0.4,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.4/ridge 9.8 m (2 story + attic, tall gable chimneys Photos pp.1-2), lower/cross wings eave 3.5/ridge 5.1-5.3 (stage-5 lowering + cross axis, Photo p.2); Overture height 3.27 m is far below ridge, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # wall factor so white-painted brick reads
if __name__=="__main__":
    main()
