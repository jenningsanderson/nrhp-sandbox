#!/usr/bin/env python3
"""Shumaker Naval Ammunition Depot (NAD) 500-Man Barracks (100002448), S side of AR 274 between Spellman Rd. & AR 203, East Camden.
Evidence: 1952 Z-shape two-story 500-Man Barracks (18-A/18-B, two contributing buildings), blonde brick, cast-concrete foundation, red shingle roof wide overhanging eaves, paired/single 6-over-3 awning windows aligned both floors, cast-concrete cantilevered sun shades over first-floor windows, standing-seam metal door awnings (red in photos), large red-framed glass-wall entry protrusions, concrete entry porch/steps. Section 7 read, colour photos/maps in Text PDF viewed (Photos PDF placeholder).
MATCH: score 23.4, dist 16.6m, area 2330.0m2, margin 23.4; nearest <=25m, huge Z outline (u -78..70 at 17deg, offset bars) converges uniquely with Z-plan barracks; assumptive identity_held: this footprint is one of the two contributing barracks (18-A/18-B), second building not in this footprint.
Frame: u at 17deg from east, v=u+90. Anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="100002448"; NAME="Shumaker Naval Ammunition Depot (NAD) 500-Man Barracks"; GERS="5e7fe8ea-77f6-4f5f-9785-1687f38924a9"
ANG=17; EAVE=6.2; TOTAL=7.9
WALL=[0.82, 0.76, 0.62, 1]; ROOF=[0.55, 0.22, 0.16, 1]; ACCENT=[0.62, 0.16, 0.12, 1]; TEXTURE="brick"
ANCHOR=(-92.71580998888889, 33.627718288888886)
FOOTPRINTS=[{'gersId': '5e7fe8ea-77f6-4f5f-9785-1687f38924a9', 'version': 4, 'outline': [[-92.7166355, 33.6275526], [-92.7165823, 33.6274131], [-92.7165405, 33.6274241], [-92.7155089, 33.627695], [-92.7155395, 33.6277759], [-92.7150851, 33.6278952], [-92.7151297, 33.6280129], [-92.7156454, 33.6278776], [-92.715623, 33.6278182], [-92.7166355, 33.6275526]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000c4e9245bdd2d57c088c2c2a453d040401ed9017cdc2d57c07eca8c124fd040409b70afccdb2d57c0721cd36e4fd04040ce5fd7e5ca2d57c06e6e4c4f58d04040c2df2f66cb2d57c0c6dbeff55ad04040d7964bf4c32d57c05ea8b2de5ed040407e795cafc42d57c0aa7b09ba62d040401a225d22cd2d57c00bf20e4b5ed04040fc5069c4cc2d57c0b36ac6585cd04040c4e9245bdd2d57c088c2c2a453d04040",-92.71580998888889,33.627718288888886)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-78,26,-11,4,0,6.2); s.roof_hip(-78,26,-11,4,6.2,7.9,10,over=0.7)
    s.walls(20,70,-1,12.5,0,6.2); s.roof_hip(20,70,-1,12.5,6.2,7.9,8,over=0.7)
    # Stage 2: openings/features
    for seg,n in [(((-76,4),(18,4)),16),(((-76,-11),(24,-11)),17),(((28,12.5),(68,12.5)),8),(((28,-1),(68,-1)),8)]:
        for i in range(n):
            t=(i+0.5)/n; s.win(seg,t,1.7,1.0,2.6); s.win(seg,t,1.7,3.9,5.5)
    for seg,t in [(((-76,4),(18,4)),0.18),(((-76,4),(18,4)),0.82),(((28,12.5),(68,12.5)),0.5),(((-76,-11),(24,-11)),0.62)]:
        s.win(seg,t,1.3,0.1,2.7,'door')
    s.win(((-78,4),(-78,-11)),0.5,1.4,3.9,5.5); s.win(((70,-1),(70,12.5)),0.5,1.4,1.0,2.6); s.win(((70,-1),(70,12.5)),0.5,1.4,3.9,5.5)
    # Stage 3: materials/refinement
    s.band(-78,26,-11,4,3.05,3.3,mat='trim',off=0.45); s.band(20,70,-1,12.5,3.05,3.3,mat='trim',off=0.45)
    s.box(16,24,4,7.5,0,3.4,mat='accent'); s.box(15.6,24.4,3.8,7.9,3.4,3.65,mat='trim')
    for u in (-58,2,48): s.box(u-1.1,u+1.1,4.0,5.4,2.85,3.05,mat='accent')
    s.chimney(-30,-3,7.2,8.8,0.9); s.dormer(-2,-10.6,'S',6.0,w=1.4,h=1.1,depth=1.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 7.9m from nomination form, photo proportion and footprint scale; Overture height 5.991515159606934 not directly used.",photo_credit="NRHP nomination Text PDF photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
