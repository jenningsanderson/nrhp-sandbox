#!/usr/bin/env python3
""" Ritch--Carter--Martin House (98001484), Jct. of US 341, GA 27, and Tillman St., Odum.
Evidence: c.1915 two-story wood-frame Georgian House / Neoclassical Revival, square main plan, hipped roof, full-height entry porch with lower full-width porch on one-story columns/piers, slender round Tuscan columns at upper entry porch, decorative shingle pediment, trabeated first/second entrances, 1/1 windows, brick pier foundation, one interior chimney, rear kitchen addition. Photos 2-3 viewed.
MATCH: score 34.0, dist 6.0 m, area 300.3 m2, margin 18.4; outline = 14.7 m square main block + east rear addition, converging with Georgian square plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -23.4deg from east (footprint axes), dimensions in metres from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="98001484"; NAME='Ritch--Carter--Martin House'; GERS="d2056bc6-2d07-441f-957a-2376cccaab48"
ANG=-23.4; EAVE=7.2; TOTAL=10.6
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.55, 0.32, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-82.02559333,31.66391117)
FOOTPRINTS=[
 {'gersId': 'd2056bc6-2d07-441f-957a-2376cccaab48', 'version': 2, 'outline': [[-82.025581, 31.663896], [-82.025491, 31.663862], [-82.025452, 31.663937], [-82.025684, 31.664023], [-82.025747, 31.663901], [-82.025605, 31.663848], [-82.025581, 31.663896]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000089997d1ea38154c0faf19716f5a93f40e9d500a5a18154c0a20e2bdcf2a93f408ae76c01a18154c0b79a75c6f7a93f40f30181cea48154c0b4ca4c69fda93f4016bebed6a58154c01dc87a6af5a93f404d672783a38154c0d88349f1f1a93f4089997d1ea38154c0faf19716f5a93f40",-82.02559333,31.66391117)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-12.9,1.8,-6.8,7.9,0,EAVE)  # square Georgian main block
    s.roof_hip(-12.9,1.8,-6.8,7.9,EAVE,TOTAL,4.2)
    s.walls(1.8,11.2,-1.1,7.9,0,4.8)  # rear kitchen addition (stage-5: lowered, no longer dominates)
    s.roof_hip(1.8,11.2,-1.1,7.9,4.8,6.6,3.2)
    # Stage 2: openings/features
    F=((-12.9,7.9),(1.8,7.9)); Bk=((1.8,-6.8),(-12.9,-6.8))
    for t in (0.16,0.34,0.66,0.84):
        s.win(F,t,1.05,1.3,3.7); s.win(F,t,1.05,4.7,6.8)
        s.win(Bk,t,1.05,1.3,3.7); s.win(Bk,t,1.05,4.7,6.8)
    s.win(F,0.5,1.5,0.3,3.7,'door'); s.win(F,0.5,1.35,4.5,6.9,'door')
    for seg in (((-12.9,-6.8),(-12.9,7.9)),((11.2,7.9),(11.2,-1.1))):
        for t in (0.28,0.72): s.win(seg,t,1.0,1.3,3.7); s.win(seg,t,1.0,4.7,6.8)
    for t in (0.3,0.7): s.win(((1.8,-1.1),(11.2,-1.1)),t,1.0,1.2,3.4)
    # Stage 3: materials/refinement
    s.box(-12.9,1.8,7.9,11.0,0,0.65,mat='trim')  # lower full-width porch, deepened
    s.box(-15.3,-12.9,-6.8,11.0,0,0.65,mat='trim')  # stage-5: porch wraps the side, Photos 1-2
    s.roof_shed_v(-15.3,1.8,7.9,11.15,4.15,3.45)
    s.roof_shed_u(-15.3,-12.9,-6.8,7.9,3.45,4.15)
    for u in (-12.2,-8.5,-4.8,-1.1,1.1):
        s.box(u-0.32,u+0.32,10.35,10.95,0,1.05,mat='accent')  # brick piers
        s.column(u,10.65,1.05,3.65,0.16)  # one-story columns on piers
    for v in (-5.5,-1.5,2.5,6.5):
        s.box(-15.05,-14.45,v-0.3,v+0.3,0,1.05,mat='accent'); s.column(-14.75,v,1.05,3.65,0.16)
    s.rail(((-12.7,10.85),(1.6,10.85)),0.65,1.5,n=14); s.rail(((-15.15,10.85),(-15.15,-6.5)),0.65,1.5,n=14)
    s.box(-8.3,-2.8,7.9,11.0,4.05,4.35,mat='trim')  # upper entry porch deck, widened to full-height porch scale
    for u in (-7.9,-6.1,-4.3,-3.2): s.column(u,10.65,4.35,7.05,0.14)  # slender round Tuscan columns
    s.rail(((-8.15,10.85),(-2.95,10.85)),4.35,5.2,n=9)
    s.box(-8.6,-2.5,7.9,11.15,7.05,7.4,mat='trim')
    s.roof_gable(-8.6,-2.5,7.9,11.15,7.4,8.85,axis='v',over=0.15,mat='trim',gable='trim')  # decorative-shingle pediment, not pyramid
    s.chimney(-2,0,9.2,11.4,0.85)
    s.band(-12.9,1.8,-6.8,7.9,6.9,7.2,mat='trim',off=0.07)
    s.steps(((-12.9,11.0),(1.8,11.0)),0.5,w=3.2,top=0.65,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/hip 10.6m from two-story, 10 ft ceilings; Overture height 6.06m near eave.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
