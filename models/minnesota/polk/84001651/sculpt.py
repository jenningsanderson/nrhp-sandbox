#!/usr/bin/env python3
"""Hamm Brewing Company Beer Depot (84001651), 401 DeMers Ave., East Grand Forks.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1907 Hamm Brewing beer depot, 50x120ft, three sections: two-story east and west sections flank central one-story section, symmetrical corner site, street facades red brick, remainder yellow brick, faces DeMers Ave backing to spur track, flat parapeted roof broken by pediment projection centered in one-story section, metal cornice over decorated frieze of raised brick panels, chimney above west two-story roof, raised brick belt courses and decorative panels, Hamm eagle logo in red sandstone in central pediment and SW corner, windows mostly glass block / two bricked over, single entries and loading doors, post-1926 single-bay garage added east side. Photo 1 viewed.
MATCH: score 32.4, dist 7.6m, area 704.4m2, margin 14.9; nearest <=25m assumptive (identity_held). Footprint 36x19.5m vs nominated 36.6x15.2m plus east garage addition explains extra depth. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 49.5deg from east, coordinates in metres about anchor; explicit sub-masses in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84001651"; NAME="Hamm Brewing Company Beer Depot"; GERS="7e87092a-203a-48ca-9fc3-ce6d20e61e22"
ANG=49.5; EAVE=7.6; TOTAL=8.6
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.62, 0.38, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-97.02470507,47.93025635)
FOOTPRINTS=[
 {'gersId': '7e87092a-203a-48ca-9fc3-ce6d20e61e22', 'version': 2, 'outline': [[-97.0246489, 47.9304363], [-97.024961, 47.9301901], [-97.0247612, 47.9300764], [-97.0244492, 47.9303226], [-97.0246489, 47.9304363]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000079d8fad8934158c070c1638918f747403bab05f6984158c00f481d7810f747406c0d00b0954158c0056454be0cf74740759a6093904158c066dd9acf14f7474079d8fad8934158c070c1638918f74740",-97.02470507,47.93025635)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-18,-7,-9.7,9.7,0,EAVE); s.box(-18.25,-6.75,-9.95,9.95,EAVE,EAVE+0.5,mat='wall')
    s.walls(7,18,-9.7,9.7,0,EAVE); s.box(6.75,18.25,-9.95,9.95,EAVE,EAVE+0.5,mat='wall')
    s.walls(-7,7,-9.7,9.7,0,4.6); s.box(-7.2,7.2,-9.9,9.9,4.6,5.0,mat='wall')
    # Stage 2: openings/features
    for u in (-15.5,-12.5,-9.5,9.5,12.5,15.5):
        t=(u+18)/36
        s.win(((-18,9.7),(18,9.7)),t,1.25,4.7,6.9); s.win(((-18,9.7),(18,9.7)),t,1.25,1.0,3.2)
    for u in (-4.5,-1.5,1.5,4.5):
        s.win(((-18,9.7),(18,9.7)),(u+18)/36,1.3,1.0,3.4)
    for t in (0.25,0.55,0.85):
        s.win(((-18,-9.7),(-18,9.7)),t,1.2,1.0,3.2); s.win(((-18,-9.7),(-18,9.7)),t,1.2,4.7,6.9)
    s.win(((-18,9.7),(18,9.7)),0.5,1.2,0.2,3.0,'door')
    s.win(((-18,-9.7),(18,-9.7)),0.72,3.2,0.1,3.6,'door')  # rear loading door
    # Stage 3: materials/refinement
    s.pyramid(0,9.7,3.4,0.55,4.9,7.0,mat='wall')  # central pediment projection
    s.win(((-3.4,10.25),(3.4,10.25)),0.5,1.5,5.15,6.65,'disc')  # Hamm eagle logo medallion, lettering not modelled
    s.band(-18,-7,-9.7,9.7,6.95,7.55,mat='accent',off=0.1); s.band(7,18,-9.7,9.7,6.95,7.55,mat='accent',off=0.1)
    s.band(-18,18,-9.7,9.7,3.85,4.15,mat='accent',off=0.08)
    s.chimney(-12,0,7.8,10.2,1.0)
    s.win(((-18,9.7),(-18,-9.7)),0.12,1.4,4.9,6.3,'disc')  # SW corner logo
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.6m from nomination form, documented dimensions where given, and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
