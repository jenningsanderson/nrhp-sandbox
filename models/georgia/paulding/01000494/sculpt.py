#!/usr/bin/env python3
"""Hiram Colored School (01000494), W of GA 92 bet. jct. of Fitzgerald and Ragsdale Sts., Hiram.
Evidence: 1930 Rosenwald two-teacher school, one-story wood-frame weatherboard, asymmetrical massing, metal hipped roof with exposed rafter tails/overhanging eaves, interior chimney, integral front porch on brick pier and brick column, continuous brick foundation, two 22x30 ft classrooms with 12 ft ceilings, industrial room 10x20 ft on east side with entrances to front porch/vestibule, historic window openings (original sash replaced). Photos 1-2 viewed (white weatherboard, front porch with brick supports, large classroom windows, raised brick foundation).
MATCH: score 47.9 (>=34), dist 7.2 m, name The Hiram Rosenwald School & Museum, margin 45.9; footprint main block plus east industrial/porch projection. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000494"; NAME='Hiram Colored School'; GERS="e9f875d8-4d8b-4c7d-be56-6462e266a1fb"
ANG=0; EAVE=4.3; TOTAL=6.9
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.4, 0.28, 0.2, 1]; TEXTURE="wood"
ANCHOR=(-84.75987016,33.88152999)
FOOTPRINTS=[
 {'gersId': 'e9f875d8-4d8b-4c7d-be56-6462e266a1fb', 'version': 2, 'outline': [[-84.7598533, 33.8815836], [-84.7598532, 33.8816319], [-84.7599458, 33.8816321], [-84.7599464, 33.8814432], [-84.7598596, 33.881443], [-84.7598596, 33.8814613], [-84.7598219, 33.8814612], [-84.7598215, 33.8815836], [-84.7598533, 33.8815836]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007e50bc6fa13055c050583dbbd7f04040b3f0506fa13055c020ce6850d9f04040e26eb5f3a23055c0494d1652d9f04040a1ad39f6a23055c00ba47a21d3f040404ee3288aa13055c0e124cd1fd3f040404ee3288aa13055c0461850b9d3f0404037d208eca03055c0b15879b8d3f040400d535beaa03055c050583dbbd7f040407e50bc6fa13055c050583dbbd7f04040",-84.75987016,33.88152999)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.0,1.6,-9.6,11.3,0.7,4.9); s.box(-7.0,1.6,-9.6,11.3,0,0.7,mat='accent')
    s.roof_hip(-7.0,1.6,-9.6,11.3,4.9,6.9,4.2,over=0.65)
    s.walls(1.0,4.5,-7.6,5.9,0.7,4.0); s.box(1.0,4.5,-7.6,5.9,0,0.7,mat='accent')
    s.roof_hip(1.0,4.5,-7.6,5.9,4.0,5.5,1.7,over=0.55)
    # Openings/features
    W=((-7.0,11.3),(-7.0,-9.6)); E=((4.5,-7.6),(4.5,5.9))
    # Stage 5 fix (j-ga10): Rosenwald classroom window banks (grouped tall sash), not single windows
    for c in (0.27,0.73):
        for dt in (-0.085,-0.028,0.028,0.085): s.win(W,c+dt,1.05,1.25,4.15)
    for c in (0.25,0.75):
        for dt in (-0.07,0,0.07): s.win(E,c+dt,1.0,1.25,3.95)
    s.win(E,0.5,1.1,0.7,3.2,'door')
    N=((-7.0,11.3),(1.6,11.3)); S=((1.6,-9.6),(-7.0,-9.6))
    for seg in (N,S):
        for dt in (-0.16,0,0.16): s.win(seg,0.5+dt,1.05,1.25,4.15)
    s.win(N,0.5,0.7,5.25,5.95)
    # Materials/refinement
    s.box(4.5,6.3,-2.6,2.6,0.65,0.85,mat='trim')  # front porch deck
    s.roof_shed_u(4.5,6.5,-2.8,2.8,4.15,3.65,over=0.2)
    s.box(6.0,6.45,-2.55,-2.1,0,3.65,mat='accent'); s.box(6.0,6.45,2.1,2.55,0,3.65,mat='accent')
    s.steps(((4.5,-2.6),(4.5,2.6)),0.5,w=1.8,top=0.65,n=3)
    s.chimney(-2.7,0.8,5.6,7.5,0.75)
    s.brackets(W,4.85,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 6.9m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
