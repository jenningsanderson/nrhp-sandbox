#!/usr/bin/env python3
"""Grier House (301 Lakeview Ave., Milford).
Evidence: NPS Text Section 7 + Photos viewed. 2-story 5-bay center-hall frame Queen Anne/free-classic weatherboard on raised brick foundation, hip roof dormers rounded cornice heads, larger massive center dormer over projecting center bay, Palladian center window + tripart entrance, right 1st-floor bays combined Palladian, center 2-story portico paired fluted Ionic columns, porch continuing left around side (single Ionic), opposite 1-story porch large Doric columns. Photos pp.1,3 viewed (duplicate front views, portico, left porch, right porte-cochere).
MATCH: top candidate chosen, point-in-footprint, but 625.6m2 outline merges funeral-home additions west/south/east; modelled main house + porches only in east/north part of outline, additions excluded and flagged. Frame u=-20deg along NW front. Anchor unverified.
Frame u at -20 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001410"; NAME="Grier House"; GERS="f7973ce0-f805-44e0-91f8-8fb168ed07d0"
ANG=-20; EAVE=7.5; TOTAL=11.8
WALL=[0.94, 0.92, 0.86, 1]; ROOF=[0.35, 0.34, 0.36, 1]; ACCENT=[0.16, 0.2, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-75.43482156666667, 38.90905205)
FOOTPRINTS=[
 {'gersId': 'f7973ce0-f805-44e0-91f8-8fb168ed07d0', 'version': 4, 'outline': [[-75.4351652, 38.9089679], [-75.4351223, 38.9088844], [-75.4348058, 38.9089846], [-75.4347736, 38.9089178], [-75.4346073, 38.9089679], [-75.4346502, 38.9090472], [-75.4346395, 38.9090513], [-75.4346663, 38.9091056], [-75.4347146, 38.9090889], [-75.4347467, 38.9091474], [-75.4347897, 38.9091348], [-75.4348058, 38.9091641], [-75.4348594, 38.9091515], [-75.4348379, 38.9091098], [-75.4348701, 38.9090973], [-75.4348487, 38.9090555], [-75.4349399, 38.9090263], [-75.4349452, 38.9090346], [-75.4351652, 38.9089679]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000013000000de9623bfd9db52c091ce650f59744340a910340bd9db52c01becf252567443401dc7b4dbd3db52c0a8c87c9b59744340824aa654d3db52c04ae0206b577443409506239bd0db52c091ce650f59744340ca8c124fd1db52c09c429da85b74434030833122d1db52c072f101cb5b74434018cb9992d1db52c0234e82925d74434000862f5dd2db52c00c546b065d744340d0a2d2e3d2db52c0291f27f15e744340cf882d98d3db52c0e7d374875e7443401dc7b4dbd3db52c040193e7d5f744340ec5685bcd4db52c0ffcd8b135f744340ede35762d4db52c08fbcbdb55d744340876066e9d4db52c0e230e24c5d744340524da48fd4db52c0dd5f3dee5b7443406f8e290ed6db52c019da4af95a74434057636424d6db52c05af7ea3e5b744340de9623bfd9db52c091ce650f59744340",-75.43482156666667,38.90905205)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.2,11.2,-2.2,10.2,0,0.95,mat='roof')  # raised brick foundation
    s.walls(-7.0,11.0,-2.0,10.0,0.95,7.5)  # 2-story 5-bay main, front v=10 (NW)
    s.roof_hip(-7.0,11.0,-2.0,10.0,7.5,11.2,inset=4.2,over=0.5)
    s.walls(0.0,4.0,10.0,11.3,0.95,7.5)  # projecting center/entrance block
def openings(s):
    s.win(((0.0,11.3),(4.0,11.3)),0.5,1.9,4.6,7.0,"arch")  # Palladian, center block
    s.win(((0.0,11.3),(4.0,11.3)),0.5,2.2,0.95,3.7,"door")  # tripart entrance
    s.win(((-7.0,10.0),(11.0,10.0)),(8.0+7)/18,2.4,1.6,3.9,"arch")  # right bays combined Palladian
    for u in (-5.2,-2.6,6.2,9.6):
        s.win(((-7.0,10.0),(11.0,10.0)),(u+7)/18,1.05,4.6,6.9)
    for u in (-5.2,-2.6):
        s.win(((-7.0,10.0),(11.0,10.0)),(u+7)/18,1.05,1.6,3.9)
    for v in (0.5,4.0,7.5):
        s.win(((11.0,-2.0),(11.0,10.0)),(v+2)/12,1.05,4.6,6.9)
        s.win(((-7.0,10.0),(-7.0,-2.0)),(10-v)/12,1.05,4.6,6.9)
    for u in (-4.0,2.0,8.0): s.win(((11.0,-2.0),(-7.0,-2.0)),(11-u)/18,1.05,4.6,6.9)
def refine(s):
    s.dormer(2.0,9.3,'N',7.3,w=3.3,h=2.7,depth=2.4)  # massive center dormer (photo: near full bay width)
    s.dormer(-4.2,9.3,'N',7.3,w=1.25,h=1.6,depth=1.7); s.dormer(8.2,9.3,'N',7.3,w=1.25,h=1.6,depth=1.7)
    s.dormer(10.3,4.0,'E',7.3,w=1.25,h=1.6,depth=1.7); s.dormer(-6.3,4.0,'W',7.3,w=1.25,h=1.6,depth=1.7)
    # 2-story center portico, paired fluted Ionic columns + balcony
    s.box(-0.6,4.6,11.3,13.8,0.55,0.95,mat='trim'); s.box(-0.6,4.6,11.3,13.8,4.15,4.45,mat='trim')
    s.box(-0.75,4.75,11.2,13.95,7.3,7.65,mat='roof')
    for u in (-0.35,-0.05,4.05,4.35):
        s.column(u,13.55,0.95,4.15,0.12); s.column(u,13.55,4.45,7.3,0.12)
    s.rail(((-0.35,13.55),(4.35,13.55)),4.45,5.35,n=14)
    s.steps(((0.6,13.8),(3.4,13.8)),0.5,w=2.4,top=0.95,n=4)
    # porch continuing left (west) around side, single Ionic columns (photo left)
    s.box(-9.7,-7.0,-1.0,10.0,0.55,0.95,mat='trim')  # 2.7 m-deep side porch, rooted at house west wall
    s.roof_hip(-9.7,-6.9,-1.0,10.1,3.95,4.65,inset=1.6,over=0.12)
    for v in (-0.6,2.2,5.0,7.8,9.7): s.column(-9.45,v,0.95,3.95,0.12)
    s.rail(((-9.45,-0.6),(-9.45,9.7)),0.95,1.85,n=18)
    s.rail(((-9.45,9.7),(-7.1,9.7)),0.95,1.85,n=5)
    # opposite (east) 1-story porch / porte-cochere, large Doric columns (photo right)
    s.box(11.0,15.4,1.5,9.5,0.4,0.8,mat='trim')
    s.roof_hip(10.9,15.6,1.3,9.7,4.3,4.95,inset=1.8,over=0.12)
    for v in (1.9,5.5,9.1): s.column(15.1,v,0.8,4.3,0.2)
    s.band(-7.0,11.0,-2.0,10.0,7.15,7.5,mat='trim',off=0.12)
    s.chimney(10.4,-1.0,7.0,11.8,w=0.9)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5/hip ridge 11.2, chimney 11.8 from photos; Overture height 5.09 below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
