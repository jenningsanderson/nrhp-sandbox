#!/usr/bin/env python3
"""Groom Creek School (92001568), Senator Hwy. SE of Prescott, Prescott NF, Prescott.
Evidence: 1936/37 Groom Creek School: 1-classroom uncoursed native granite fieldstone, NPS Rustic, end-gable rectangular 26x54 ft, cross-gable entry 7x10 ft on tapered granite pillars offset on south front, corrugated steel roof over wood shingles, exposed rafter tails, paired 4/4 windows 3x6 ft on south classroom and west auditorium walls, single stone chimney at rear. Photo p.1 viewed.
MATCH: score 55.1, 6.8m, name 'Groom Creek Schoolhouse', 214m2; footprint larger than 26x54ft plan (porch/overhang), main block inset inside outline. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -14deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="92001568"; NAME='Groom Creek School'; GERS="92e05214-14bb-4360-a06e-2bf9e407ad4f"
ANG=-14; EAVE=3.8; TOTAL=6.0
WALL=[0.48, 0.42, 0.38, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE="ashlar"
ANCHOR=(-112.4347032,34.47073875)
FOOTPRINTS=[{'gersId': '92e05214-14bb-4360-a06e-2bf9e407ad4f', 'version': 2, 'outline': [[-112.4347928, 34.4708083], [-112.4348223, 34.4707132], [-112.4346136, 34.4706692], [-112.4345841, 34.4707643], [-112.4347928, 34.4708083]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000052222ea5d31b5cc0ba974572433c41409384e920d41b5cc0d3e58354403c414066998fb5d01b5cc0049e6ae33e3c41402437d439d01b5cc0ea4f2c01423c414052222ea5d31b5cc0ba974572433c4140",-112.4347032,34.47073875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.0,9.0,-4.0,4.6,0,EAVE); s.roof_gable(-9.0,9.0,-4.0,4.6,EAVE,TOTAL,axis='u',over=0.35)
    F=((-9.0,-4.0),(9.0,-4.0)); Bk=((9.0,4.6),(-9.0,4.6)); W=((-9.0,4.6),(-9.0,-4.0)); E=((9.0,-4.0),(9.0,4.6))
    s.win(F,0.39,1.55,0.15,2.6,'door')
    for t in (0.58,0.64,0.76,0.82,0.93): s.win(F,t,0.95,0.9,2.85)
    s.win(F,0.16,0.95,0.9,2.85)
    for t in (0.35,0.5,0.65): s.win(W,t,0.95,0.9,2.85)
    for t in (0.25,0.5,0.75): s.win(Bk,t,0.85,1.1,2.7)
    s.win(E,0.35,0.9,0.15,2.5,'door'); s.win(E,0.7,0.85,1.1,2.7)
    # cross-gable entry porch attached to south wall, tapered stone pillars (stepped boxes)
    s.box(-3.9,-0.1,-5.6,-4.0,0,0.3,mat='trim')
    for u in (-3.7,-0.3):
        s.box(u-0.45,u+0.45,-5.55,-4.75,0.3,1.5,mat='wall'); s.box(u-0.32,u+0.32,-5.45,-4.85,1.5,2.9,mat='wall')
    s.roof_gable(-4.1,0.1,-5.8,-3.8,2.9,4.35,axis='v',over=0.25)
    s.chimney(5.5,3.4,4.6,6.7,0.9)
    s.band(-9.0,9.0,-4.0,4.6,3.55,3.8,mat='trim',off=0.22)
    s.steps(((-3.9,-5.6),(-0.1,-5.6)),0.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.0m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
