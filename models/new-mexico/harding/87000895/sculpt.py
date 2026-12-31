#!/usr/bin/env python3
"""Harding County Courthouse (87000895), Pine St., Mosquero.
Evidence read/viewed: 1922 Classical Revival, two-story square white flat-roofed former school/courthouse; projecting dentil/bracket cornice, one exterior brick chimney east, 1/1 windows, metal fire escape north, off-center west portico with pilasters, pediment, French doors + sidelights. Photos 1-2 viewed.
MATCH: Score 115 point-in-footprint, exact name; L footprint 20.6x19.6m, main square block west + small east projection. Anchor vertex-mean.
Frame: u axis 0.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='87000895'; NAME='Harding County Courthouse'; GERS='a2adf8f4-4857-4b04-81d5-a7f3f59f3565'
ANG=0; EAVE=7.6; TOTAL=8.1
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='stucco'
ANCHOR=(-103.95720539999999,35.7752006)
FOOTPRINTS=[{"gersId": 'a2adf8f4-4857-4b04-81d5-a7f3f59f3565', "version": 2, "outline": [[-103.9573581, 35.7752902], [-103.9573581, 35.7751133], [-103.9571495, 35.7751133], [-103.9571495, 35.7751533], [-103.9571295, 35.7751533], [-103.9571295, 35.7752456], [-103.9571845, 35.7752456], [-103.9571845, 35.7752902], [-103.9573581, 35.7752902]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000e283e85a45fd59c064f492b53ce34140e283e85a45fd59c0ea18a1e936e341407ff8f9ef41fd59c0ea18a1e936e341407ff8f9ef41fd59c078712c3938e341405b22179c41fd59c078712c3938e341405b22179c41fd59c0172f713f3be341403defc68242fd59c0172f713f3be341403defc68242fd59c064f492b53ce34140e283e85a45fd59c064f492b53ce34140',-103.95720539999999,35.7752006)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-13.8,5.0,-9.7,9.9,0,7.6)
    flat(s,-13.8,5.0,-9.7,9.9,7.6)
    s.walls(5.0,6.9,-5.2,5.0,0,5.2)
    flat(s,5.0,6.9,-5.2,5.0,5.2)
    # Stage 2: openings/features
    for t in (.18,.38,.58,.78): s.win(S(-13.8,-9.7,-13.8,9.9),t,1.35,1.2,3.4); s.win(S(-13.8,-9.7,-13.8,9.9),t,1.35,4.6,6.8)
    for t in (.15,.35,.55,.75,.9): s.win(S(-13.8,9.9,5.0,9.9),t,1.35,1.2,3.4); s.win(S(-13.8,9.9,5.0,9.9),t,1.35,4.6,6.8); s.win(S(5.0,-9.7,-13.8,-9.7),t,1.35,1.2,3.4); s.win(S(5.0,-9.7,-13.8,-9.7),t,1.35,4.6,6.8)
    s.win(S(-13.8,-9.7,-13.8,9.9),.62,1.8,0.2,3.2,'door')
    # Stage 3: materials/refinement
    s.band(-13.8,5.0,-9.7,9.9,7.15,7.65,mat='trim',off=.12)
    s.band(-13.8,5.0,-9.7,9.9,3.85,4.05,mat='trim',off=.06)
    s.box(-15.0,-13.8,1.2,4.6,3.3,3.55,mat='trim'); s.pyramid(-14.4,2.9,1.5,2.0,3.55,4.6,mat='trim')
    s.column(-14.8,1.5,0,3.3,.14); s.column(-14.8,4.3,0,3.3,.14)
    s.chimney(6.2,0,4.5,8.1,.8,mat='wall')
    s.box(-8,-3,9.9,10.5,3.6,3.75,mat='accent'); s.rail(((-8,10.5),(-3,10.5)),3.75,4.6,n=8)
    s.steps(S(-13.8,-9.7,-13.8,9.9),.62,w=2.6,top=.35,n=2)
    # Stage 5 fix: broad pedimented west portico at full scale (was tiny pyramid canopy)
    s.box(-16.2,-13.8,0.2,5.4,0,0.35,mat='trim')
    s.column(-15.9,0.6,0.35,4.4,.22); s.column(-15.9,5.0,0.35,4.4,.22)
    s.box(-13.95,-13.65,0.15,0.75,0,4.4,mat='trim'); s.box(-13.95,-13.65,4.85,5.45,0,4.4,mat='trim')
    s.box(-16.3,-13.7,0.0,5.6,4.4,4.85,mat='trim')
    s.roof_gable(-16.3,-13.7,0.0,5.6,4.85,6.0,axis='u',over=.15,mat='trim',gable='trim')
    s.brackets(S(-16.3,0.0,-16.3,5.6),4.4,n=10)
    s.band(-13.8,5.0,-9.7,9.9,7.5,7.95,mat='trim',off=.22)
    s.brackets(S(-13.8,-9.7,-13.8,9.9),7.5,n=12); s.brackets(S(-13.8,9.9,5.0,9.9),7.5,n=12)
    for t in (.3,.7): s.win(S(6.9,-5.2,6.9,5.0),t,1.2,1.2,3.2); s.win(S(6.9,-5.2,6.9,5.0),t,1.2,3.6,4.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/total 8.1m from nomination form, photo proportion and Overture height 7.52266263961792; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
