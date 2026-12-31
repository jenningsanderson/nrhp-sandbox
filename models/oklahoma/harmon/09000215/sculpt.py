#!/usr/bin/env python3
"""United States Post Office Hollis (09000215), 120 N. 2nd St., Hollis.
Evidence: 1930s Art Deco/Modern Movement one-story buff-brick post office with basement, nearly square plan, east symmetrical facade in three sections, seven steps to double-door entry with transom, large flanking windows, concrete center section with stamped name and three stylized wheat shafts, tall slender windows with concrete panels below, north/south five window spaces, west chimney. Text read; Photos PDF exterior pages not in rendered set, interior mural photos viewed - exterior from Section 7.
MATCH: Chosen candidate 0 score 37.6 dist 2.4m area 442.2m2, margin 33.1 over next; footprint L-shape (main east block + west wing) modelled as documented. Anchor = footprint ring vertex-mean, never NRHP point.
Frame angle 0 deg; explicit dimensions/features from evidence; no procedural generator."""
import math, sys
from pathlib import Path
REF="09000215"; NAME='United States Post Office Hollis'; GERS="e81cddb2-e70e-4bcc-9ac6-3d6922ebe08a"
ANG=0; EAVE=5.2; TOTAL=5.7
WALL=[0.82, 0.74, 0.58, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.35, 0.3, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-99.92013724,34.68252244)
FOOTPRINTS=[{'gersId': 'e81cddb2-e70e-4bcc-9ac6-3d6922ebe08a', 'version': 4, 'outline': [[-99.9201641, 34.6824825], [-99.9201648, 34.6824406], [-99.9199529, 34.6824382], [-99.9199501, 34.6826057], [-99.9201646, 34.6826082], [-99.9201654, 34.6825597], [-99.9202673, 34.6825609], [-99.9202687, 34.6824837], [-99.9201641, 34.6824825]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000021df7f7e3fa58c0d1cb28965b5741408bbbe6fae3fa58c0373bad365a57414010d72082e0fa58c043458b225a574140ec5c6276e0fa58c017c8a29f5f574140f7fb0ffae3fa58c09f7d9bb45f5741404afa6afde3fa58c0a688c21d5e5741400245d1a8e5fa58c0a083d3275e5741401382b0aee5fa58c0cbc639a05b574140021df7f7e3fa58c0d1cb28965b574140",-99.92013724,34.68252244)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-2.5,17.2,-9.2,9.3,0,EAVE); s.walls(-12,-2.5,-4.3,4.2,0,4.6)
    s.box(-2.7,17.4,-9.4,9.5,EAVE,TOTAL,mat='roof'); s.box(-12.2,-2.3,-4.5,4.4,4.6,5.0,mat='roof')
#STAGE2
    Ef=((17.2,-9.2),(17.2,9.3)); Nf=((-2.5,9.3),(17.2,9.3)); Sf=((17.2,-9.2),(-2.5,-9.2)); Wf=((-12,4.2),(-12,-4.3))
    s.win(Ef,0.5,2.0,0.9,3.6,'door')
    for t in (0.06,0.13,0.20,0.27,0.34,0.66,0.73,0.80,0.87,0.94): s.win(Ef,t,0.8,1.0,4.2)  # five tall window spaces each side of centre
    for t in (0.12,0.3,0.5,0.7,0.88): s.win(Nf,t,1.1,1.2,4.2); s.win(Sf,t,1.1,1.2,4.2)  # five spaces N/S
    for t in (0.3,0.7): s.win(Wf,t,1.0,1.2,3.6)
#STAGE3
    s.box(17.2,17.45,-3.2,3.2,3.3,4.7,mat='trim')  # concrete centre panel, lowered per judge
    for v in (-1.2,0,1.2): s.box(17.45,17.58,v-0.14,v+0.14,3.55,4.55,mat='accent')  # wheat shafts
    for v in (-8.1,-6.8,-5.5,-4.2,-2.9,2.9,4.2,5.5,6.8,8.1): s.box(17.2,17.38,v-0.45,v+0.45,0.55,1.0,mat='trim')  # concrete panels below tall windows
    s.band(-2.5,17.2,-9.2,9.3,4.95,5.2,mat='trim',off=0.07)
    s.chimney(-10,0,4.6,6.4,0.9)
    s.steps(Ef,0.5,w=3.0,top=0.9,n=7)  # documented seven steps

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 5.7m from stories in nomination + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
