#!/usr/bin/env python3
"""Goldwater, Henry, House (82002091), 217 E. Union St., Prescott.
Evidence: 1894 Late Queen Anne 2.5-story wood frame facing north, irregular massing, steep roof ridge parallel front, offset front gable extension with conical roof over rounded NW corner, 2 rear gabled dormers, 1-story hipped enclosed rear porch, wood shingles, offset entry porch + balcony above, bay windows, hexagonal dormer over bay, multipane stair window east, shingled gable heads with paired windows. Oblique photo viewed (chimney visible).
MATCH: nearest 9.9m score30.1 margin14.8, 219m2; assumptive road match. identity_held: nearest 9.9m on Union St, score30.1 below 34; footprint long N-S includes rear porch. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 90deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="82002091"; NAME="Goldwater, Henry, House"; GERS="76e469df-6a20-4a04-8fa1-50cb5232b4a5"
ANG=90; EAVE=6.8; TOTAL=9.8
WALL=[0.45, 0.52, 0.46, 1]; ROOF=[0.38, 0.32, 0.27, 1]; ACCENT=[0.9, 0.86, 0.76, 1]; TEXTURE="clapboard"
ANCHOR=(-112.4662402,34.5405664)
FOOTPRINTS=[{'gersId': '76e469df-6a20-4a04-8fa1-50cb5232b4a5', 'version': 2, 'outline': [[-112.466191, 34.540496], [-112.466191, 34.540672], [-112.466314, 34.540672], [-112.466314, 34.540496], [-112.466191, 34.540496]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000021acc612d61d5cc035cf11f92e45414021acc612d61d5cc074ee76bd34454140afeaac16d81d5cc074ee76bd34454140afeaac16d81d5cc035cf11f92e45414021acc612d61d5cc035cf11f92e454140",-112.4662402,34.5405664)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 5 fix: rear enclosed porch shrunk to subordinate 1-storey hipped
    # addition; front door/window overlap removed; paired gable-head windows.
    s.walls(2.0,11.7,-4.5,6.8,0,EAVE); s.roof_gable(2.0,11.7,-4.5,6.8,EAVE,9.8,axis='v',over=0.35)
    s.walls(-2.5,2.0,-3.5,5.5,0,3.2); s.roof_hip(-2.5,2.0,-3.5,5.5,3.2,4.3,inset=1.6,over=0.3)
    s.walls(11.7,13.0,1.0,6.8,0,EAVE); s.roof_gable(11.7,13.0,1.0,6.8,EAVE,9.2,axis='u',over=0.3)
    s.cyl(12.2,6.2,1.6,0,7.4); s.cyl(12.2,6.2,1.72,6.7,6.95,mat='trim'); s.cone(12.2,6.2,1.9,7.4,10.0,seg=16)
    s.box(11.7,13.2,-4.5,-1.0,0,0.4,mat='trim'); s.box(11.7,13.3,-4.6,-0.9,3.3,3.55,mat='roof')
    for v in (-4.2,-2.7,-1.3): s.column(13.0,v,0.4,3.3,0.11)
    s.dormer(3.2,-2.0,'W',5.6,w=1.2,h=1.4,depth=1.5); s.dormer(3.2,3.5,'W',5.6,w=1.2,h=1.4,depth=1.5)
    # hexagonal dormer over bay/porch
    s.cyl(12.4,-2.7,1.0,5.7,7.0,seg=6); s.cone(12.4,-2.7,1.25,7.0,8.0,seg=6)
    W_(((13.42,-3.25),(13.42,-2.15)),0.5,0.7,5.95,6.85)
    F=((11.7,-4.5),(11.7,6.8)); G=((13.0,1.0),(13.0,6.8)); E=((11.7,-4.5),(2.0,-4.5)); Wd=((2.0,6.8),(11.7,6.8)); R=((-2.5,5.5),(-2.5,-3.5))
    RP1=((2.0,-3.5),(-2.5,-3.5)); RP2=((-2.5,5.5),(2.0,5.5))
    W_(F,0.18,1.2,0.4,2.8,'door'); W_(F,0.42,1.0,1.0,2.9); W_(F,0.42,1.0,4.0,5.9); W_(F,0.18,0.95,4.0,5.9)
    for t in (0.36,0.64): W_(G,t,0.95,1.0,3.0); W_(G,t,0.9,4.0,5.9); W_(G,t,0.8,7.2,8.3)
    s.box(12.98,13.16,1.2,6.6,6.85,7.1,mat='accent')
    for t in (0.25,0.85): W_(E,t,0.95,1.0,2.9); W_(E,t,0.95,4.0,5.9)
    for t in (0.25,0.55,0.85): W_(Wd,t,0.95,1.0,2.9); W_(Wd,t,0.95,4.0,5.9)
    W_(E,0.55,1.2,2.2,5.6,'arch')  # multipane stair window, east
    for t in (0.25,0.5,0.75): W_(R,t,1.0,1.0,2.6)
    for seg in (RP1,RP2):
        for t in (0.3,0.7): W_(seg,t,1.0,1.0,2.6)
    s.chimney(7.0,1.0,8.2,10.4,0.75,mat='accent')
    s.rail(((13.2,-4.5),(13.2,-1.0)),3.55,4.4,n=6); s.steps(F,0.18,w=1.8,top=0.4,n=2)
    s.band(2.0,11.7,-4.5,6.8,3.45,3.7,mat='trim',off=0.07); s.band(2.0,11.7,-4.5,6.8,6.5,6.8,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.8m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
