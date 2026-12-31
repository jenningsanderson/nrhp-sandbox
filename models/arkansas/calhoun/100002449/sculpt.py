#!/usr/bin/env python3
"""Shumaker Naval Ammunition Depot (NAD) Administration Building (100002449), 6415 Spellman Rd., East Camden.
Evidence: 1944-45 U-shape two-story blonde-brick Administration Building (Manning Hall), cast-concrete foundation, red shingle hipped roofs, small hipped dormers all elevations, south front central gabled bay with double doors/transom, flat porch roof, round eagle medallion, three second-floor 2/2 windows, flanking bays 12 evenly spaced 2/2 windows per floor, west protruding bay, inner U legs 14 windows/floor. Section 7 read, colour photos/maps in Text PDF viewed (Photos PDF placeholder).
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 1992.1m2, margin 90; U outline (south base + north wings, courtyard) and Overture name Manning Hall converge. Identity confident.
Frame: u at 0deg from east, v=u+90. Anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="100002449"; NAME="Shumaker Naval Ammunition Depot (NAD) Administration Building"; GERS="acbedc21-fad7-4a24-a3f9-4b6a6059ba0f"
ANG=0; EAVE=6.4; TOTAL=8.6
WALL=[0.84, 0.76, 0.58, 1]; ROOF=[0.55, 0.22, 0.16, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-92.72163083333334, 33.62849863333333)
FOOTPRINTS=[{'gersId': 'acbedc21-fad7-4a24-a3f9-4b6a6059ba0f', 'version': 6, 'outline': [[-92.7218672, 33.6287295], [-92.7219931, 33.6287294], [-92.7220037, 33.6283593], [-92.7220056, 33.6282926], [-92.7216095, 33.628288], [-92.7212229, 33.628277], [-92.7212214, 33.6283284], [-92.7212103, 33.6287157], [-92.7213696, 33.6287189], [-92.7213787, 33.6284045], [-92.7218485, 33.6284139], [-92.7218395, 33.6287264], [-92.7218672, 33.6287295]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000087037c12332e57c0e54350357ad04040031c8c22352e57c0508479347ad04040d3c5014f352e57c098d1d9136ed04040d9e1f956352e57c0cfa854e46bd04040e8be9cd92e2e57c0103cbebd6bd0404015281884282e57c01cea77616bd04040398bcd7d282e57c0f292a4106dd0404074023f4f282e57c0aafd8cc179d04040081566eb2a2e57c045f064dc79d04040fc2191112b2e57c06214048f6fd04040aa0a0dc4322e57c0086ddedd6fd04040815d4d9e322e57c0df104f1b7ad0404087037c12332e57c0e54350357ad04040",-92.72163083333334,33.62849863333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-35,39,-24.5,-9.5,0,6.4); s.roof_hip(-35,39,-24.5,-9.5,6.4,8.4,9,over=0.6)
    s.walls(-35,-20,-24.5,25.5,0,6.4); s.roof_hip(-35,-20,-24.5,25.5,6.4,8.4,7,over=0.6)
    s.walls(23.5,39,-24.5,24.3,0,6.4); s.roof_hip(23.5,39,-24.5,24.3,6.4,8.4,7,over=0.6)
    s.walls(-6,10,-25.2,-9.5,0,6.4); s.roof_gable(-6,10,-25.2,-9.5,6.4,8.6,axis='v',over=0.4)
    # Stage 2: openings/features
    F=((-34,-24.5),(38,-24.5))
    for i in range(24):
        t=(i+0.5)/24
        if 0.42<t<0.58: continue
        s.win(F,t,1.1,1.0,2.9); s.win(F,t,1.1,3.9,5.8)
    s.win(F,0.5,2.0,0.1,2.9,'door')
    for t in (0.455,0.5,0.545): s.win(F,t,1.1,3.9,5.8)
    for seg,n in [(((-35,24),(-35,-22)),14),(((39,-22),(39,22)),14),(((-20,-8),(-20,24)),12),(((23.5,22),(23.5,-8)),12),(((-19,-9.5),(22,-9.5)),10)]:
        for i in range(n):
            t=(i+0.5)/n; s.win(seg,t,1.1,1.0,2.9); s.win(seg,t,1.1,3.9,5.8)
    for seg in [((-34,25.5),(-21,25.5)),((24,24.3),(38,24.3))]:
        for t in (0.25,0.5,0.75): s.win(seg,t,1.1,1.0,2.9); s.win(seg,t,1.1,3.9,5.8)
    # Stage 3: materials/refinement
    s.box(-1,5,-26.2,-24.5,3.1,3.3,mat='trim'); s.win(((-6,-25.25),(10,-25.25)),0.5,0.9,3.25,4.1,'disc')
    for u in (-28,-16,16,28): s.dormer(u,-23.8,'S',6.1,w=1.2,h=1.0,depth=1.5)
    for v in (-14,2,16): s.dormer(-34.3,v,'W',6.1,w=1.2,h=1.0,depth=1.5); s.dormer(38.3,v,'E',6.1,w=1.2,h=1.0,depth=1.5)
    s.band(-35,39,-24.5,-9.5,6.15,6.4,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.6m from nomination form, photo proportion and footprint scale; Overture height 5.622488021850586 not directly used.",photo_credit="NRHP nomination Text PDF photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
