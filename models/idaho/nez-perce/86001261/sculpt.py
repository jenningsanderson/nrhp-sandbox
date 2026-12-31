#!/usr/bin/env python3
"""Breier Building (86001261), 631--633 Main St., Lewiston, Idaho.
Evidence read/viewed: 1923 five-story (plus mezzanine) red brick-veneered commercial block, steel/concrete/brick, flat roof low parapet with concrete cap, nine-bay Main St facade, four rows of nine 1/1 sash, concrete belt course each floor, entablature with concrete cornice, frieze of three dropped band courses forming shallow arches with brackets and small vent window centered below each arch. Photo: corner view, storefront ground floor, belt courses, parapet.
MATCH: Chosen 58bcf038 v2 score37.0 dist3.0m area855m2, margin over next (13.3, named Lewiston State Office Building 96m away, rejected as different building). Footprint rect 33.0x26.5m nearly fills outline; Overture height 4.6m contradicts documented five stories, ignored for height.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 159.6deg, W=33.0m D=26.5m center offset CU=4.4 CV=2.8. Full footprint block (not overscaled: outline is the building). Front = -v long face (Main St).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86001261"; NAME='Breier Building'; GERS="58bcf038-b035-43a6-8be1-1b8892e6a169"
ANG=159.6; EAVE=17.2; TOTAL=18.4; W=33.0; D=26.5; CU=4.4; CV=2.8
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-117.018380333,46.416878533)
FOOTPRINTS=[
 {'gersId': '58bcf038-b035-43a6-8be1-1b8892e6a169', 'version': 2, 'outline': [[-117.0182482, 46.4168989], [-117.0182262, 46.4169395], [-117.0185861, 46.4170324], [-117.018708, 46.4168079], [-117.0183067, 46.4167043], [-117.0182068, 46.4168882], [-117.0182482, 46.4168989]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000007f8d7ffa2a415dc0839e72f15c3547408b3b399e2a415dc08e7406465e35474040eac08330415dc0aaaf5351613547401c0b0a8332415dc0739b15f6593547400d73ddef2b415dc0214d06915635474026a4da4c2a415dc04e8bb0975c3547407f8d7ffa2a415dc0839e72f15c354740",-117.018380333,46.416878533)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.box(u0-0.25,u1+0.25,v0-0.25,v1+0.25,EAVE,TOTAL,mat='wall')
    s.box(u0+0.6,u1-0.6,v0+0.6,v1-0.6,TOTAL-0.25,TOTAL,mat='roof')
    for fl in range(4):
     h0=4.6+fl*3.1
     for i in range(9): s.win(FS,(i+0.5)/9,1.15,h0,h0+1.9)
     for i in range(7): s.win(FE,(i+0.5)/7,1.15,h0,h0+1.9)
    for i in range(5): s.win(FS,(i+0.5)/5,3.4,0.25,3.7,'door')
    s.win(FE,0.5,2.2,0.25,3.7,'door')
    for fl in range(5): s.band(u0,u1,v0,v1,4.35+fl*3.1,4.62+fl*3.1,mat='trim',off=0.09)
    s.band(u0,u1,v0,v1,EAVE-1.15,EAVE-0.55,mat='trim',off=0.14)
    for i in range(9): s.win(FS,(i+0.5)/9,0.55,EAVE-1.0,EAVE-0.62)
    s.brackets(FS,EAVE-0.55,n=18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 17.2m/total 18.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
