#!/usr/bin/env python3
"""Garber House (85001313), Willey Hill Rd., Goshen. Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF p.1. c.1835 1.5-story plank farmhouse, granite foundation, gable; main 32x20ft 5x2 bays 6/6 sash, Federal central entry fluted surrounds/corner blocks/diamond panel/4-pane sidelights; ell+connected garage 42x15ft west set back 7ft with open porch bracketed posts, garage 4-pane transom; barn SE separate. Photo: dark clapboard main right, white entry, porch+garage left, light roof.
MATCH: Chosen 620a4ba1 267.1m2 dist21.4 score18.6 nearest <=25m assumptive identity_held: L-outline 24.0m long = main+ell/garage (74ft=22.6m), east block deeper/front south, west ell front recessed with porch notch as nominated; area >> nomination ~118m2 (merged rear/barn-side mass), model main+ell only within outline, depths enlarged to footprint. Anchor=footprint ring vertex-mean, never NRHP point [-72.13176400199995, 43.27883494000008].
Frame: u at -1.6deg, explicit blocks in build(); front/openings per evidence. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001313"; NAME="Garber House"; GERS="620a4ba1-175d-4956-9d7d-520a073ed785"
ANG=-1.6; EAVE=3.4; TOTAL=7.0
WALL=[0.42, 0.27, 0.21, 1]; ROOF=[0.62, 0.6, 0.56, 1]; ACCENT=[0.93, 0.91, 0.86, 1]; TEXTURE="clapboard"
ANCHOR=(-72.1321625, 43.278697550000004)
FOOTPRINTS=[{"gersId": "620a4ba1-175d-4956-9d7d-520a073ed785", "version": 2, "outline": [[-72.1320108, 43.2787617], [-72.1323068, 43.2787679], [-72.13231, 43.2786879], [-72.1321651, 43.2786849], [-72.1321667, 43.278643], [-72.1320156, 43.2786399], [-72.1320108, 43.2787617]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000012e6ddd720852c04d70a076aea3454075c2f0b6770852c059d6a2aaaea34540c3bb5cc4770852c03d258c0baca345400b8b9b64750852c0ccb161f2aba34540b287516b750852c03221e692aaa34540f5238ff1720852c02ceee478aaa34540012e6ddd720852c04d70a076aea34540",-72.1321625,43.278697550000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing: footprint-rooted blocks, gable roofs per nomination/photo
    # Stage 5 fix: depths cut to nomination inside merged outline (main 20ft=6.1m, ell/garage 15ft=4.6m); fronts/porch notch kept, merged rear mass not modelled
    s.walls(0.3,10.05,-6.3,-0.2,0,3.4)  # stage6: main 9.75m=32ft nominated (was 38ft)
    s.roof_gable(0.3,10.05,-6.3,-0.2,3.4,7.0,axis="u",over=0.32)
    s.walls(-12.5,0.3,-1.1,3.5,0,3.0)  # ell+garage 12.8m=42ft nominated
    s.roof_gable(-12.5,0.3,-1.1,3.5,3.0,6.0,axis="u",over=0.32)
    # Stage 2 openings/features per Section 7/photo bay rhythm
    s.win(((10.05,-6.3),(0.3,-6.3)),0.5,1.15,0.25,2.65,'door')
    s.win(((10.05,-6.3),(0.3,-6.3)),0.14,0.85,1.0,2.65)
    s.win(((10.05,-6.3),(0.3,-6.3)),0.31,0.85,1.0,2.65)
    s.win(((10.05,-6.3),(0.3,-6.3)),0.69,0.85,1.0,2.65)
    s.win(((10.05,-6.3),(0.3,-6.3)),0.86,0.85,1.0,2.65)
    s.win(((0.3,-1.1),(-12.5,-1.1)),0.45,1.0,0.2,2.5,'door')
    s.win(((0.3,-1.1),(-11.9,-1.1)),0.22,0.85,1.0,2.5)
    s.win(((0.3,-1.1),(-11.9,-1.1)),0.88,2.6,0.1,2.45,'door')
    s.win(((10.05,-6.3),(10.05,-0.2)),0.45,0.85,1.0,2.65)
    s.win(((10.05,-6.3),(10.05,-0.2)),0.5,0.7,3.9,5.0)
    for t in (0.3,0.7): s.win(((0.3,-0.2),(10.05,-0.2)),t,0.85,1.0,2.6)  # main rear, regular
    for t in (0.3,0.7): s.win(((-12.5,3.5),(0.3,3.5)),t,0.85,1.0,2.5)  # ell rear, regular
    # Stage 3 materials/refinement: chimneys, foundation/eave bands, porch/steps
    s.chimney(5.2,-3.25,3.4,7.7,w=0.85,mat='wall')  # stage6: brick (wall) chimney, was white trim
    s.band(0.3,10.05,-6.3,-0.2,0,0.55,mat='trim',off=0.07)
    s.band(-12.5,0.3,-1.1,3.5,0,0.5,mat='trim',off=0.07)
    s.box(-12.2,0.1,-3.3,-1.1,2.68,2.9,mat='trim')
    s.column(-11.8,-3.05,0.15,2.68,0.09)
    s.column(-8.4,-3.05,0.15,2.68,0.09)
    s.column(-5.6,-3.05,0.15,2.68,0.09)
    s.column(-2.8,-3.05,0.15,2.68,0.09)
    s.column(-0.2,-3.05,0.15,2.68,0.09)
    # Federal entry: fluted pilasters + header + diamond panel + 4-pane sidelights (was solid box)
    s.box(4.36,4.61,-6.52,-6.3,0.2,2.82,mat='trim'); s.box(5.75,6.0,-6.52,-6.3,0.2,2.82,mat='trim')
    s.box(4.28,6.08,-6.55,-6.3,2.82,3.08,mat='trim')
    s.win(((10.05,-6.3),(0.3,-6.3)),0.545,0.3,0.7,2.55); s.win(((10.05,-6.3),(0.3,-6.3)),0.455,0.3,0.7,2.55)
    s.win(((10.05,-6.3),(0.3,-6.3)),0.5,0.34,2.78,3.06,'disc')
    s.steps(((10.05,-6.3),(0.3,-6.3)),0.5,w=1.9,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 7.0m from 1.5-story (Giffin 1-story) form, nomination dimensions and photo roof pitch; Overture height not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
