#!/usr/bin/env python3
"""Murfreesboro Cities Service Station (03000400), NE side of the Town Square, Murfreesboro.
Evidence: English Revival Cities Service Station, brick (white-painted in photos) continuous brick foundation, steep intersecting gable roof diamond asphalt shingles, oculus in each of three gables (Cities Service logo), west front two large picture windows flanking door, green fabric awnings, south/north one large window + panelled door + awnings + oculus, east rear four small high windows two vertical muntins. Section 7 read, photos viewed (Photos PDF placeholder).
MATCH: Chosen 3rd candidate score 30.2, dist 9.8m, area 122.6m2 (17.6x7.4m E-W): explicit rejection of nearer 390m2 N-S and 567m2 blocks as far too large/wrong orientation for small station; size/orientation/NE-square position converge. identity_held assumptive (score<34, dist<=25m).
Frame: u at 0deg from east, v=u+90. Anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="03000400"; NAME="Murfreesboro Cities Service Station"; GERS="5cee674a-aa74-4a72-a915-a2af683eff1e"
ANG=0; EAVE=3.4; TOTAL=7.6
WALL=[0.9, 0.88, 0.84, 1]; ROOF=[0.22, 0.22, 0.24, 1]; ACCENT=[0.16, 0.35, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-93.68942385, 34.06255575)
FOOTPRINTS=[{'gersId': '5cee674a-aa74-4a72-a915-a2af683eff1e', 'version': 1, 'outline': [[-93.6893282, 34.0625857], [-93.6895178, 34.0625892], [-93.6895195, 34.0625258], [-93.6893299, 34.0625223], [-93.6893282, 34.0625857]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007acd06f41d6c57c04059e7ce02084140a240440f216c57c0998a43ec02084140139d6516216c57c000146dd800084140eb2928fb1d6c57c0a6e210bb000841407acd06f41d6c57c04059e7ce02084140",-93.68942385,34.06255575)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-8.8,8.8,-3.7,3.7,0,3.4)
    s.roof_gable(-8.8,8.8,-3.7,3.7,3.4,7.0,axis='u',over=0.35)
    s.roof_gable(-8.8,-2.5,-3.7,3.7,3.4,7.6,axis='v',over=0.35)
    # Stage 2: openings/features
    F=((-8.8,3.7),(-8.8,-3.7)); s.win(F,0.5,1.2,0.1,2.7,'door')
    s.win(F,0.18,1.9,0.8,2.7); s.win(F,0.82,1.9,0.8,2.7)
    for seg in [((-8.8,-3.7),(8.8,-3.7)),((8.8,3.7),(-8.8,3.7))]:
        s.win(seg,0.16,1.9,0.8,2.7); s.win(seg,0.42,1.1,0.1,2.7,'door')
    for t in (0.2,0.4,0.6,0.8): s.win(((8.8,-3.7),(8.8,3.7)),t,0.8,2.0,3.0)
    # Stage 3: materials/refinement
    s.win(((-8.85,3.7),(-8.85,-3.7)),0.5,0.85,5.2,6.05,'disc')
    s.win(((-5.6,-3.75),(-5.6,3.75)),0.5,0.8,5.0,5.8,'disc'); s.win(((-5.6,3.75),(-5.6,-3.75)),0.5,0.8,5.0,5.8,'disc')
    s.box(-9.7,-8.8,-3.2,3.2,2.85,3.05,mat='accent')
    s.box(-8.2,-3.5,-4.5,-3.7,2.85,3.05,mat='accent'); s.box(-8.2,-3.5,3.7,4.5,2.85,3.05,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 7.6m from nomination form, photo proportion and footprint scale; Overture height None not directly used.",photo_credit="NRHP nomination Text PDF photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
