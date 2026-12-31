#!/usr/bin/env python3
"""House at 310 South Beaver (86000913), 310 S. Beaver, Flagstaff.
Evidence (photos-only (inventory form), text not digitized): Text not digitized; Photos PDF inventory form+photo viewed: 1910-16 1-story Craftsman bungalow, uncoursed malpais rubble stone, 30x30 ft nominal, gable roof wood shingles, exposed rafters, sweeping roof form, offset/recessed porch with truncated massive stone piers, 1/1 double-hung + wood casement, wood-shingle ornament, stone chimney, contributing garage similar design.
MATCH: Point 0.3 m from footprint, score 39.7, but area 237.5 m2 vs nominal 30x30 ft (84 m2): footprint likely merges house+garage/additions. Margin only 3.2 over 48.8 m2 neighbour (possible garage). Sculpted footprint-rooted L mass, flagged too-big/merged. GERS 1824c693-0cf2-404a-9ab3-871f2db9d1fe v2 score 39.7 dist 0.3m area 237.5m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 160.16deg (footprint longest edge),
u -9.3..13.2m, v -6.1..6.0m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86000913"; NAME="House at 310 South Beaver"; GERS="1824c693-0cf2-404a-9ab3-871f2db9d1fe"
ANG=160.16; EAVE=3.2; TOTAL=6.0
WALL=[0.23, 0.2, 0.19, 1]; ROOF=[0.32, 0.26, 0.2, 1]; ACCENT=[0.45, 0.3, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.65173070,35.19374177)
FOOTPRINTS=[
 {'gersId': '1824c693-0cf2-404a-9ab3-871f2db9d1fe', 'version': 2, 'outline': [[-111.6516114, 35.1937647], [-111.6518434, 35.1938336], [-111.6518889, 35.1937316], [-111.6517139, 35.1936795], [-111.6516918, 35.1937291], [-111.6516348, 35.1937121], [-111.6516114, 35.1937647]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d92c4d00b4e95bc044cf1c48cd984140434761cdb7e95bc0d76e168acf9841400788388cb8e95bc0d3197332cc98414050b637aeb5e95bc0ec33677dca98414091048651b5e95bc04a647a1dcc984140dfbb7262b4e95bc0742bdf8ecb984140d92c4d00b4e95bc044cf1c48cd984140",-111.65173070,35.19374177)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: documented 30x30 ft (9.1x9.1 m) bungalow centred in the
    # merged footprint; remainder is a low, separated contributing garage.
    s.walls(-2.6,6.5,-4.6,4.5,0,3.2)            # 30x30 ft stone bungalow
    s.roof_gable(-2.6,6.5,-4.6,4.5,3.2,5.9,axis='u',over=0.85)  # sweeping roof
    s.walls(-8.6,-4.8,-5.2,-1.2,0,2.35)         # low contributing garage, subordinate
    s.roof_gable(-8.6,-4.8,-5.2,-1.2,2.35,3.7,axis='u',over=0.5)
    return s
def stage2(s):
    F=((-2.6,4.5),(6.5,4.5)); Bk=((6.5,-4.6),(-2.6,-4.6))
    s.win(F,0.24,1.05,0.2,2.4,'door')           # offset porch entry
    for t in (0.55,0.82): s.win(F,t,1.1,1.0,2.6)
    for t in (0.25,0.55,0.85): s.win(Bk,t,1.0,1.0,2.6)
    E=((6.5,-4.6),(6.5,4.5)); s.win(E,0.5,1.0,1.0,2.6); s.win(E,0.5,0.65,3.8,4.8)
    W=((-8.6,-1.2),(-8.6,-5.2)); s.win(W,0.5,1.6,0.15,2.1,'door')  # garage doors
def stage3(s):
    # recessed porch attached to modelled front wall: deck, massive truncated stone piers, shed roof
    s.box(-2.4,2.6,4.5,6.0,0,0.35,mat='wall')   # porch deck inside footprint edge
    for u in (-2.0,0.1,2.2):
        s.box(u-0.42,u+0.42,5.45,6.0,0.35,2.55,mat='wall')  # truncated massive stone piers
    s.roof_shed_v(-2.7,2.9,4.5,6.1,3.25,2.62,over=0.2)
    s.steps(((-2.6,6.0),(6.5,6.0)),0.24,w=1.8,top=0.35,n=2)
    s.chimney(4.6,0,4.8,6.7,0.95,mat='wall')    # stone chimney
    s.brackets(((-2.6,4.5),(6.5,4.5)),3.15,n=9)  # exposed rafter ends

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2/total 6.0 m steep sweeping bungalow roof from photo; Overture 5.23 m plausible ridge check.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
