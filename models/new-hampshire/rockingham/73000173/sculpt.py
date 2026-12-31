#!/usr/bin/env python3
"""Shapley Town House (73000173), 454-456 Court St., Portsmouth.
Evidence: NPS Text Section 7 + Photos viewed. c.1815 3-story hip-roofed brick double house, symmetrical 6-bay north front, entrances two center bays semi-elliptical fanlights, 6/6 sash lower two floors 3/3 third, marble sills/lintels east half wood west, hewn granite foundation, elaborate brick cornice/corbelling, brick firewall invisible, minor south rear appendages. Photo: chimneys near both ends of ridge, rear ell lower.
MATCH confident: top score35.9 dist4.1m area215m2 south side of Court St 15.1m 6-bay front; REJECTED 03f7557f Oracle House (named other, east) despite score35.2, and caac13ba/a0b58a15 north-side small houses.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 31.7deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="73000173"; NAME="Shapley Town House"; GERS="51afea7c-491f-4d6f-800e-6a676381a8ce"
ANG=31.7; EAVE=9.8; TOTAL=11.4
WALL=[0.57, 0.33, 0.27, 1]; ROOF=[0.29, 0.28, 0.29, 1]; ACCENT=[0.66, 0.62, 0.56, 1]; TEXTURE="brick"
ANCHOR=(-70.75331548181818,43.07683234545454)
FOOTPRINTS=[
 {'gersId': '51afea7c-491f-4d6f-800e-6a676381a8ce', 'version': 2, 'outline': [[-70.7534331, 43.0768704], [-70.7533758, 43.0768028], [-70.7533374, 43.0767576], [-70.7533309, 43.0767605], [-70.7533072, 43.0767712], [-70.7533177, 43.0767837], [-70.7532002, 43.0768368], [-70.7532268, 43.0768681], [-70.7532165, 43.0768728], [-70.7532833, 43.0769517], [-70.7534414, 43.0768802], [-70.7534331, 43.0768704]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000540e773f38b051c0e503a7e3d689454043a6214f37b051c0e11e95acd4894540a3f611ae36b051c017dc6a31d38945403da4ce9236b051c0f38fbe49d3894540d8f5662f36b051c029a380a3d3894540de3f715b36b051c0d52e5c0cd4894540cd959c6e34b051c08d90cbc9d5894540201e2ede34b051c086cd5bd0d6894540af93fab234b051c0d9f9c8f7d6894540df8728cb35b051c0916fa58dd9894540f51c476238b051c0df5adc35d7894540540e773f38b051c0e503a7e3d6894540",-70.75331548181818,43.07683234545454)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.9,9.2,-0.45,9.85,0,EAVE)
    s.roof_hip(-5.9,9.2,-0.45,9.85,EAVE,TOTAL,3.2,over=0.35)
    s.walls(-5.9,8.2,-6.1,-0.45,0,5.6)
    s.roof_shed_v(-5.9,8.2,-6.1,-0.45,4.9,5.9,over=0.25)
    F=((-5.9,9.85),(9.2,9.85)); Bk=((8.2,-6.1),(-5.9,-6.1)); Lf=((-5.9,9.85),(-5.9,-0.45)); Rt=((9.2,-0.45),(9.2,9.85))
    for t in (0.10,0.27,0.73,0.90):
        s.win(F,t,0.95,1.1,3.5); s.win(F,t,0.95,4.5,6.9); s.win(F,t,0.9,7.7,9.35)
    for t in (0.43,0.57):
        s.win(F,t,1.15,0.35,3.7,'arch'); s.win(F,t,0.95,4.5,6.9); s.win(F,t,0.9,7.7,9.35)
    for t in (0.25,0.55,0.85):
        s.win(Bk,t,0.9,1.1,3.3); s.win(Bk,t,0.9,4.3,5.3)
    for t in (0.3,0.7):
        s.win(Lf,t,0.9,1.1,3.5); s.win(Lf,t,0.9,7.7,9.35)
        s.win(Rt,t,0.9,1.1,3.5); s.win(Rt,t,0.9,7.7,9.35)
    s.band(-5.9,9.2,-0.45,9.85,0,0.65,mat='accent',off=0.06)
    s.band(-5.9,9.2,-0.45,9.85,9.35,9.8,mat='accent',off=0.1)
    s.chimney(-3.6,4.7,10.2,12.6,w=1.05,mat='accent'); s.chimney(6.9,4.7,10.2,12.6,w=1.05,mat='accent')
    s.steps(F,0.43,w=1.6,top=0.35,n=2); s.steps(F,0.57,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.8/total 11.4m from 3-story form + photo proportion; Overture ML height 4.49m rejected as inconsistent with 3 stories/photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
