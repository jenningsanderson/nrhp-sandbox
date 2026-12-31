#!/usr/bin/env python3
"""Pond Creek Station (72000528), east of Wallace on U.S. 40, Kansas.
Evidence: NPS nomination Section 7 + Photos PDF viewed (front gable elevation).
1865 Butterfield Overland Dispatch home station, moved to Fort Wallace
Memorial Park; two-story rectangular frame building approx. 16x32 ft, 4x6
framing with wooden pins, yellow-pine vertical siding with narrow battens over
joints, four rectangular window openings on the front plus a double door,
simple gable roof with wood shingles, painted red with white trim. Photo:
front is the gable end, double door centered with transom, one tall window
each side on ground floor, two windows above, sign board between floors,
small window high on side wall.
MATCH: chosen GERS score 36.5, dist 3.5 m, area 63.1 m2, bbox 6.6x9.5 m;
margin 6.2 over 85.9 m2 neighbour at 9.7 m (rejected: squarer/oversize vs
documented 4.9x9.8 m) and Fort Wallace Museum 1026.7 m2 at 12.5 m explicitly
rejected as wrong building. Depth matches 32 ft; width oversize flagged.
Anchor = footprint ring vertex-mean, never the NRHP point.
Frame: u east (6.6 m), v north (9.5 m), front gable facade at -v (south).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000528"; NAME="Pond Creek Station"; GERS="8f770a6f-e478-48f1-807d-a82c841180f9"
ANG=0.0; EAVE=5.4; TOTAL=7.6; W=4.9; D=9.5  # stage-5: documented 16ft front centred in 6.6m oversize footprint
WALL=[0.45,0.16,0.12,1]; ROOF=[0.40,0.33,0.26,1]; ACCENT=[0.88,0.86,0.80,1]; TEXTURE="siding"
ANCHOR=(-101.58324635,38.9103579)
FOOTPRINTS=[
 {'gersId':'8f770a6f-e478-48f1-807d-a82c841180f9','version':1,'outline':[[-101.5832081,38.9103151],[-101.5832081,38.9104007],[-101.5832846,38.9104007],[-101.5832846,38.9103151],[-101.5832081,38.9103151]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c9101148536559c009c7873485744340c9101148536559c0b460980288744340ab50ee88546559c0b460980288744340ab50ee88546559c009c7873485744340c9101148536559c009c7873485744340",-101.58324635,38.9103579)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (two-story block, front-gable roof)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis="v",over=0.35)
    # STAGE2
    # Stage 2: openings -- front double door + 2+2 windows, sparse sides/rear
    s.win(F,0.5,1.65,0.18,2.75,"door")
    s.win(F,0.5,1.65,2.8,3.15)  # transom over double door
    for t in (0.2,0.8):
        s.win(F,t,0.95,0.95,2.75); s.win(F,t,0.95,3.75,5.15)
    s.win(Lf,0.78,0.7,3.9,4.9)  # small high side window in photo
    s.win(Lf,0.35,0.85,1.1,2.6); s.win(Rt,0.35,0.85,1.1,2.6); s.win(Rt,0.7,0.85,3.8,5.1)
    s.win(Bk,0.5,1.0,0.18,2.5,"door"); s.win(Bk,0.5,0.85,3.8,5.1)  # rear inferred
    # STAGE3
    # Stage 3: materials/refinement -- sign board, batten strips, steps, skirt
    s.band(-W2,W2,-D2,D2,0,0.4,mat="accent",off=0.06)
    s.box(-1.05,1.05,-D2-0.1,-D2,3.22,3.68,mat="accent")  # 'Stage Station 1865' sign (lettering not modelled)
    for u in (-1.85,-0.95,0.95,1.85):  # battens also on sides (documented vertical siding)  # vertical batten strips, front
        s.box(u-0.05,u+0.05,-D2-0.05,-D2,0.4,EAVE,mat="wall")
    for v in (-3.2,-1.6,0.0,1.6,3.2):
        s.box(-W2-0.05,-W2,v-0.05,v+0.05,0.4,EAVE,mat="wall")
        s.box(W2,W2+0.05,v-0.05,v+0.05,0.4,EAVE,mat="wall")
    s.steps(F,0.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.6m from two-story form and photo proportion vs 16ft front width; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
