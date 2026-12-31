#!/usr/bin/env python3
"""Homestead Hall (362 Grears Corner Rd., Townsend).
Evidence: NPS Text Sec.7 + photo log viewed. c.1773 'two-and-a-half-
story, hall-parlor, Georgian-influenced, single-pile brick building';
four-bay SE facade, Flemish bond, 'two identical doors in the two middle
bays', raised four-row belt course, side-gable standing-seam metal roof,
exterior SW chimney + interior NE chimney; c.1846 two-story brick
kitchen addition on NE gable (three-bay, corbelled cornice, exterior
chimney), one-story frame rear shed behind it, 2002 one-story frame
sunroom on SW gable. Six modern ag outbuildings not modelled.
MATCH: top candidate, exact name, point-in-footprint, score 115,
dist 0 m, area 146.3 m2. Frame ANG=45: u NE along facade, v NW inward.
Main u-8..1.9, sunroom u-12.45..-8, kitchen u1.9..7.38, rear shed
v2.2..5.66 (splits inferred from text proportions).
Anchor = footprint ring vertex-mean, unverified."""
import math, sys
from pathlib import Path
REF="100002770"; NAME="Homestead Hall"; GERS="a97eb303-37d0-4e48-ab19-5f3229d166e1"
ANG=45; EAVE=5.6; TOTAL=8.8
WALL=[0.57, 0.33, 0.25, 1]; ROOF=[0.35, 0.48, 0.45, 1]; ACCENT=[0.16, 0.2, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-75.73533294444445, 39.395427177777776)
FOOTPRINTS=[
 {'gersId': 'a97eb303-37d0-4e48-ab19-5f3229d166e1', 'version': 1, 'outline': [[-75.7353264, 39.395457], [-75.7354565, 39.3953544], [-75.7353934, 39.395315], [-75.7352727, 39.3954083], [-75.7352902, 39.3954176], [-75.7352459, 39.3954539], [-75.7353264, 39.3955047], [-75.7353586, 39.3954767], [-75.7353264, 39.395457]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000abf875960fef52c0b5fcc0559eb243405cc823b811ef52c0342a15f99ab243406fac7aaf10ef52c0224f92ae99b2434010093ab50eef52c092883abd9cb243406f84a0fe0eef52c0a4213e0b9db2434028c1d1440eef52c0afc9bf3b9eb24340abf875960fef52c007f5e3e59fb243404575841d10ef52c03e6a02fb9eb24340abf875960fef52c0b5fcc0559eb24340",-75.73533294444445,39.395427177777776)
T,_th=uv_transform(ANG)
def W(s,p,q,ts,w,h0,h1,k="rect"):
    for t in ts: s.win((p,q),t,w,h0,h1,k)

def massing(s):
    s.walls(-12.45,-8.0,-5.09,1.83,0,3.0,mat='trim')         # 2002 frame sunroom (pale cladding)
    s.roof_shed_v(-12.45,-8.0,-5.09,1.83,3.45,2.95,over=0.28)
    s.walls(-8.0,1.9,-5.14,1.9,0,5.6)                        # c.1773 main block, single pile
    s.roof_gable(-8.0,1.9,-5.14,1.9,5.6,7.9,axis="u",over=0.35)
    s.walls(1.9,7.38,-3.35,2.2,0,5.0)                        # c.1846 brick kitchen addition
    s.roof_gable(1.9,7.38,-3.35,2.2,5.0,7.0,axis="u",over=0.32)
    s.walls(2.31,6.46,2.2,5.66,0,3.0,mat='trim')             # frame rear shed addition
    s.roof_shed_v(2.31,6.46,2.2,5.66,3.45,2.9,over=0.26)
def openings(s):
    F=((-8.0,-5.14),(1.9,-5.14))
    W(s,*F,[0.13,0.87],1.05,0.95,3.0); W(s,*F,[0.38,0.62],1.05,0.2,2.75,"door")  # paired identical middle doors
    W(s,*F,[0.13,0.87],1.05,3.65,5.25)                                       # 2F over outer windows only
    W(s,(1.9,1.9),(-8.0,1.9),[0.2,0.5,0.8],1.05,0.95,3.0)                   # rear main, 3 windows
    W(s,(1.9,1.9),(-8.0,1.9),[0.2,0.8],1.05,3.65,5.25)
    K=((1.9,-3.35),(7.38,-3.35))
    W(s,*K,[0.5],1.1,0.15,2.7,"door"); W(s,*K,[0.18,0.82],1.05,1.0,3.0); W(s,*K,[0.18,0.82],1.05,3.5,4.85)
    W(s,(-12.45,-5.09),(-8.0,-5.09),[0.2,0.5,0.8],1.35,0.45,2.75)           # sunroom full-length windows/door
    W(s,(-12.45,1.83),(-12.45,-5.09),[0.22,0.5,0.78],1.3,0.45,2.75)
    W(s,(6.46,5.66),(2.31,5.66),[0.3,0.72],1.1,0.8,2.7); W(s,(6.46,2.2),(6.46,5.66),[0.5],1.05,0.15,2.6,"door")
    W(s,(7.38,-3.35),(7.38,2.2),[0.3],1.0,1.0,2.9)                          # kitchen gable-end window
def refine(s):
    s.band(-8.0,1.9,-5.14,1.9,3.25,3.52,mat='wall',off=0.09)    # raised four-row belt course
    s.band(-8.0,1.9,-5.14,1.9,5.35,5.62,mat='trim',off=0.15)    # wood box cornice
    s.band(1.9,7.38,-3.35,2.2,4.72,5.02,mat='wall',off=0.13)    # corbelled brick cornice, kitchen
    s.chimney(-8.25,-1.62,3.0,8.8,w=1.05)                       # exterior SW chimney
    s.chimney(1.65,-1.62,6.8,8.6,w=0.95)                        # interior NE chimney
    s.chimney(7.55,-0.55,3.0,8.0,w=1.0)                         # kitchen exterior chimney
    s.box(-5.6,-0.5,-6.15,-5.14,0.12,0.34,mat='trim')           # board deck spanning paired doors
    s.steps(((-8.0,-5.14),(1.9,-5.14)),0.5,w=3.4,top=0.34,n=2)
    for u in (-6.71,0.71):                                      # operable shutters, facade windows
        for du in (-0.82,0.82): s.box(u+du-0.23,u+du+0.23,-5.32,-5.16,0.95,3.0,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 5.6 m, ridge 7.9 m, SW chimney 8.8 m from 2.5-story proportions (7 ft 10 in ceilings); no Overture height. Kitchen eave 5.0/ridge 7.0 m; sunroom/shed eaves about 3.1 m.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
