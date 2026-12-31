#!/usr/bin/env python3
"""Carminatti--Perham House (86002624), Sixth and Florence Sts., Florence.
Evidence: Florence form in Photos PDF (Text not digitized), photo looking north viewed: one-story Late Transitional adobe house 1910-1912, dimensions 40x20ft, rough textured stucco, earth foundation, hip sheet-metal roof exposed rafters, 1/1 wood double-hung windows, central wood entry glazing panels + transom, no porches, utilitarian outbuilding noncontributing.
MATCH: Score 34.8 dist 5.2m area 79.5m2 L-shaped 11.6x7.9m close to documented 74m2, margin only 1.7 over 149.3m2 rectangle south-west rejected on area/dimensions; identity_held small margin. Modelled walls are footprint extents (front width narrower than 40ft dimension).
Frame: u at 88.4deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="86002624"; NAME="Carminatti--Perham House"; GERS="a1d3c910-3c4a-4c1b-a640-67d0eeffdd3f"
ANG=88.4; EAVE=3.5; TOTAL=5.2
WALL=[0.84, 0.72, 0.56, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.22, 0.18, 0.13, 1]; TEXTURE="stucco"
ANCHOR=(-111.38360727,33.03577113); CENTER=(0, 0)
FOOTPRINTS=[
 {'gersId': 'a1d3c910-3c4a-4c1b-a640-67d0eeffdd3f', 'version': 4, 'outline': [[-111.3836463, 33.0357166], [-111.3835615, 33.0357147], [-111.3835581, 33.0358191], [-111.3836161, 33.0358204], [-111.3836174, 33.0357777], [-111.3836442, 33.0357783], [-111.3836463, 33.0357166]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000cfee35a98dd85bc050768e5c928440404da088458cd85bc0443e9e4c928440406be745378cd85bc03c8963b89584404005ee8a2a8dd85bc0cb434bc3958440404dcbfe2f8dd85bc08ab6195d94844040351367a08dd85bc00734226294844040cfee35a98dd85bc050768e5c92844040",-111.38360727,33.03577113)
T,_th=uv_transform(ANG)
F=((-6.1,-4.4),(-6.1,3.5)); Bk=((5.4,3.5),(5.4,-4.4)); Lf=((-6.1,-4.4),(5.4,-4.4)); Rt=((5.4,3.5),(-6.1,3.5))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=T(*CENTER)
    # Stage 1: massing (u=north depth, v=west width; front south at u-)
    s.walls(-6.1,5.4,-4.4,3.5,0,3.5)
    s.roof_hip(-6.1,5.4,-4.4,3.5,3.5,5.2,inset=3.6,over=0.45)  # sheet-metal hip
    # Stage 2: central entry + 1/1 windows on modelled walls
    s.win(F,0.5,1.15,0.15,2.55,'door')
    s.win(F,0.5,1.15,2.65,3.05)  # transom
    for t in (0.18,0.82):
        s.win(F,t,1.05,1.05,2.65)
    for t in (0.25,0.55,0.85):
        s.win(Lf,t,1.05,1.05,2.65); s.win(Rt,t,1.05,1.05,2.65)
    for t in (0.3,0.7):
        s.win(Bk,t,1.05,1.05,2.65)
    # Stage 3: exposed rafter tails / rough stucco band
    s.brackets(F,3.5,n=7)
    s.brackets(Lf,3.5,n=9); s.brackets(Rt,3.5,n=9)
    s.band(-6.1,5.4,-4.4,3.5,0,0.5,mat='accent',off=0.04)
    s.steps(F,0.5,w=1.7,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 5.2m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
