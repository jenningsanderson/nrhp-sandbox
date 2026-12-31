#!/usr/bin/env python3
"""Price, W. Y., House (86002632), 1612 Willow St., Florence.
Evidence read/viewed: c.1910-1912 Queen Anne/Neo-Colonial house, inventory form in Photos PDF (Text not digitized): 1 story, 30x30 ft, brick, hip roof metal sheathing, box cornice, fixed wood sash, central entry, veranda with four turned wood columns, stone foundation, rear addition 1960s. Photo: white-painted brick, broad hip roof, full veranda, two small chimneys.
MATCH: chosen GERS score 38.7 dist 1.3m area 226m2 margin 18.1 over next candidate; awaiting judge; footprint 226m2 vs 30x30ft (84m2) - veranda/rear addition/ML merged, footprintProblem likely merged/too-big.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 1.1deg, modelled extent 17.0x13.2m, front +v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): shrank merged 226 m2 outline to documented 30x30 ft house, white-painted brick, four-column veranda, dense fixed sash, two chimneys. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002632"; NAME="Price, W. Y., House"; GERS="cf728434-3f34-4372-954b-2385d689b7e5"
ANG=1.08; EAVE=3.8; TOTAL=6.0; W=9.1; D=11.3
WALL=[0.93, 0.90, 0.84, 1]; ROOF=[0.6, 0.62, 0.6, 1]; ACCENT=[0.20, 0.26, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-111.3897033,33.0300065)
FOOTPRINTS=[
 {'gersId': 'cf728434-3f34-4372-954b-2385d689b7e5', 'version': 4, 'outline': [[-111.3897958, 33.030065], [-111.3897931, 33.0299451], [-111.3896108, 33.0299479], [-111.3896135, 33.0300679], [-111.3897958, 33.030065]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009047156af2d85bc08be07f2bd9834040372dc25ef2d85bc07596b43dd5834040c70a2362efd85bc0bd8a3155d58340402025766defd85bc06794d343d98340409047156af2d85bc08be07f2bd9834040",-111.3897033,33.0300065)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: documented 30x30 ft (9.1x9.1 m) house centred on anchor,
    # not the 226 m2 veranda/addition outline. Front +v.
    s.box(-4.75,4.75,-4.75,4.75,0,0.4,mat='trim')  # stone foundation
    s.walls(-4.55,4.55,-4.55,4.55,0.3,EAVE)
    s.roof_hip(-4.55,4.55,-4.55,4.55,EAVE,TOTAL,inset=3.1,over=0.5)  # broad hip, metal
    s.band(-4.55,4.55,-4.55,4.55,3.5,3.8,mat='trim',off=0.09)  # box cornice
    for t in (0.16,0.36,0.64,0.84): s.win(((-4.55,4.55),(4.55,4.55)),t,1.1,1.05,3.0)
    s.win(((-4.55,4.55),(4.55,4.55)),0.5,1.25,0.4,2.95,'door')  # central entry
    for t in (0.18,0.42,0.66,0.86): s.win(((-4.55,-4.55),(4.55,-4.55)),t,1.1,1.05,3.0)
    for t in (0.2,0.5,0.8):
        s.win(((-4.55,-4.55),(-4.55,4.55)),t,1.1,1.05,3.0)
        s.win(((4.55,-4.55),(4.55,4.55)),t,1.1,1.05,3.0)
    # full veranda, four turned columns
    s.box(-4.55,4.55,4.55,6.75,0,0.4,mat='trim')
    for u in (-4.2,-1.45,1.45,4.2): s.column(u,6.45,0.4,3.05,0.11)
    s.roof_hip(-4.7,4.7,4.45,6.9,3.05,3.65,inset=1.6,over=0.12)
    s.rail(((-4.4,6.6),(4.4,6.6)),0.4,1.3,n=11)
    s.chimney(-2.4,-1.2,5.0,6.7,0.6); s.chimney(2.4,-1.2,5.0,6.7,0.6)  # two small chimneys
    s.steps(((-4.55,6.75),(4.55,6.75)),0.5,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.4m from nomination form, photo proportion and Overture height 5.1447367668151855.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
