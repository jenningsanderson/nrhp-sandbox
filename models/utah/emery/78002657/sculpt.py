#!/usr/bin/env python3
"""Castle Dale School (100 North and 100 East, Castle Dale).
Evidence: Castle Dale School (1907, later City Hall): native stone and locally manufactured beige/tan brick, original two-story portion with four classrooms per floor, truncated hip roof gentle pitch, main entrance east with later porch, arched ground-floor openings and rectangular upper windows, 1920s auditorium/gymnasium west in same brick with flat roof and front entrance (only partly in footprint, flagged).
MATCH: Nearest footprint 14.2 m, 186 m2, 13.5x18.5 m; named Castle Dale Public Library 338 m2 south rejected as separate building. Score 25.8, identity held; gym addition may be outside trace.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="78002657"; NAME='Castle Dale School'; GERS="bb6f040f-e0f7-480e-ad6d-29eb1656f6c9"
ANG=0; EAVE=7.0; TOTAL=9.4
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.32, 0.28, 0.26, 1]; ACCENT=[0.6, 0.5, 0.4, 1]; TEXTURE="brick"
ANCHOR=(-111.0181902125, 39.2139696625)
FOOTPRINTS=[
 {'gersId': 'bb6f040f-e0f7-480e-ad6d-29eb1656f6c9', 'version': 1, 'outline': [[-111.0182273, 39.214055], [-111.0182273, 39.2139749], [-111.0182664, 39.2139749], [-111.0182663, 39.2138879], [-111.0181564, 39.2138879], [-111.0181563, 39.2139609], [-111.0181103, 39.2139609], [-111.0181114, 39.2140549], [-111.0182273, 39.214055]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003e59d6a22ac15bc0cc457c27669b43403e59d6a22ac15bc01ad58e87639b434067a7d5462bc15bc01ad58e87639b43409c476a462bc15bc04cc1bfad609b4340a30d767929c15bc04cc1bfad609b4340d9ad0a7929c15bc0b50f1e12639b4340218e1ab828c15bc0b50f1e12639b4340d3abb7bc28c15bc03786a526669b43403e59d6a22ac15bc0cc457c27669b4340",-111.0181902125,39.2139696625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-6.5711,6.8924,-9.038,9.4332,0,0.7,mat='trim')  # stone base
    s.walls(-2.0,6.5924,-8.638,9.0332,0.7,7.0)  # original two-story block
    s.roof_hip(-2.0,6.5924,-8.638,9.0332,7.0,9.4,3.6,over=0.55)  # truncated hip approx
    s.walls(-6.2711,-2.0,-7.538,7.9332,0.7,5.6); s.box(-6.2711,-2.0,-7.538,7.9332,5.6,5.9,mat='roof')  # west gym/auditorium flat roof
    for t in (0.15,0.38,0.62,0.85): W((6.5924,-8.638),(6.5924,9.0332),[t],1.15,1.2,3.4,'arch')  # east arched ground openings
    for t in (0.15,0.38,0.62,0.85): W((6.5924,-8.638),(6.5924,9.0332),[t],1.15,4.3,6.5)  # east upper windows
    for t in (0.25,0.5,0.75): W((-2.0,9.0332),(6.5924,9.0332),[t],1.1,1.2,3.4,'arch'); W((-2.0,9.0332),(6.5924,9.0332),[t],1.1,4.3,6.5)
    for t in (0.25,0.5,0.75): W((-2.0,-8.638),(6.5924,-8.638),[t],1.1,1.2,3.4,'arch'); W((-2.0,-8.638),(6.5924,-8.638),[t],1.1,4.3,6.5)
    W((7.55,-2.3),(7.55,2.3),[0.5],1.7,0.7,3.45,'door'); W((7.55,-2.3),(7.55,2.3),[0.28,0.5,0.72],0.85,4.35,6.55,'arch')  # bay door + arched upper triple
    s.walls(6.5924,7.55,-2.3,2.3,0.7,7.0); s.roof_gable(6.5924,7.55,-2.3,2.3,7.0,8.35,axis='u',over=0.3)  # pedimented central east entrance bay
    s.box(7.55,8.75,-2.5,2.5,3.55,3.8,mat='roof')  # flat entrance canopy (later porch, reduced)
    for v in (-2.25,2.25): s.column(8.55,v,0.7,3.55,0.15)
    s.band(-2.0,6.5924,-8.638,9.0332,6.65,7.02,mat='trim',off=0.12)  # cornice
    s.band(-2.0,6.5924,-8.638,9.0332,3.75,4.05,mat='trim',off=0.08)  # belt course
    s.chimney(1.5,5.0,8.4,10.0,0.9,mat='wall'); s.chimney(1.5,-5.0,8.4,10.0,0.9,mat='wall')
    for v in (-8.638,9.0332):
        for h in (1.2,2.2,3.2,4.4,5.4,6.4): s.box(6.45,6.85,v-0.35,v+0.35,h,h+0.55,mat='trim')  # rusticated corner quoins (photo)
    W((-6.2711,-7.538),(-6.2711,7.9332),[0.3,0.5,0.7],1.15,1.2,3.5,'arch'); W((-6.2711,-7.538),(-6.2711,7.9332),[0.5],1.5,0.7,3.2,'door')  # gym/auditorium west openings, extent still held
    s.band(-6.2711,-2.0,-7.538,7.9332,5.35,5.62,mat='trim',off=0.07)  # gym parapet band, distinct from main cornice
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0/ridge 9.4 m two-story school photo proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
