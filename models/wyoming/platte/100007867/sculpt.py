#!/usr/bin/env python3
"""Chugwater Soda Fountain, 314 1st St, Chugwater (100007867). NPS Text/Photos PDFs not digitized (placeholder files). Evidence: substitute sources - Wyoming SHPO summary via Wikipedia (1914 commercial building, soda fountain 1927, oldest operating soda shop), Real Food Traveler 2024 (mint-green brick exterior, tin roof), Overture floors=1. One-story mint-green brick block 29.6x7.5 m, chamfered SE corner, flat roof/parapet. Openings/storefront/awning/sign are INFERRED estimates, not nomination evidence. Match: top candidate point-in-footprint, name exact. u NW along block, SW side faces 1st St.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '6715292a-6b07-43bd-bc40-31965edb33f6', 'version': 1, 'outline': [[-104.8214865, 41.7567562], [-104.8214525, 41.756778], [-104.8216845, 41.7569811], [-104.8217533, 41.7569374], [-104.8215213, 41.7567343], [-104.8214865, 41.7567562]]},
]
import math, sys
from pathlib import Path
REF="100007867"; NAME="Chugwater Soda Fountain"
GERS="6715292a-6b07-43bd-bc40-31965edb33f6"
ANG=130.6; EAVE=4.6; TOTAL=5.32
WALL=[0.63, 0.86, 0.73, 1]; ROOF=[0.35, 0.36, 0.36, 1]; ACCENT=[0.08, 0.1, 0.1, 1]; TEXTURE="brick"
ANCHOR=(-104.82157962000001,41.756837399999995)
WKB="01030000000100000006000000c1e61c3c93345ac0ca051d63dde04440ebad81ad92345ac0882afc19dee0444054c8957a96345ac05518b6c1e4e044405338279b97345ac0440f2153e3e04440ea1d13ce93345ac0772167abdce04440c1e61c3c93345ac0ca051d63dde04440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story, parapet 5.32 m estimated (no documented heights; nomination not digitized).')

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # STAGE1 massing: one-story 29.6x7.5 m mint-green brick commercial block,
    # flat roof behind parapet. u NW along block; v+ side is SW street
    # facade (stage-3 storefront was on the NE rear side - corrected).
    poly=[(-11.8,0),(-11.9,-3.7),(17.7,-3.7),(17.8,3.8),(-11.8,3.7)]
    s.prism(poly,0,4.6,mat="wall",cap="roof")
    # STAGE2/5 openings from substitute exterior photo evidence (Ron Stern,
    # Real Food Traveler 2024; Travel Wyoming 2023 - see README/cache note;
    # NPS nomination not digitized, Mapillary: no coverage). Street facade
    # SE portion: two large display windows flanking recessed central entry.
    for u in (-7.6,1.6):
        s.win(((u-1.7,3.72),(u+1.7,3.72)),0.5,3.2,0.55,3.35)
    # recessed entry: projecting piers + header, dark door, sidelight
    s.box(-4.85,-4.35,3.7,4.2,0,3.6,"wall"); s.box(-1.65,-1.15,3.7,4.2,0,3.6,"wall")
    s.box(-4.85,-1.15,3.7,4.2,3.35,3.65,"wall")
    s.win(((-3.75,3.72),(-2.25,3.72)),0.5,1.35,0,2.95,"door")
    s.win(((-4.3,3.72),(-3.85,3.72)),0.5,0.42,1.5,2.9)      # sidelight
    # NW portion of street facade + rear/end openings: ESTIMATED (beyond photo)
    for u in (8.5,13.0):
        s.win(((u-1.0,3.72),(u+1.0,3.72)),0.5,1.5,1.0,3.2)
    s.win(((15.9,3.72),(17.3,3.72)),0.5,1.25,0,3.0,"door")
    for u in (-6,0,6,12,16):
        s.win(((u+0.9,-3.72),(u-0.9,-3.72)),0.5,1.3,1.2,3.1)
    s.win(((17.8,1.2),(17.8,-1.2)),0.5,1.4,0.9,3.1)
    # STAGE3/5 materials: black cornice cap + string course (photo), sign
    # panel with letter ticks, black-outlined frieze panels, gooseneck
    # lamps, white sign panel on blank SE end wall, brick shadow courses.
    # Invented awning on posts REMOVED (none in photo evidence).
    for i in range(len(poly)):
        s.seg(poly[i],poly[(i+1)%len(poly)],4.6,5.15,"wall",0.06)
        s.seg(poly[i],poly[(i+1)%len(poly)],5.15,5.32,"accent",0.16)  # black cornice cap
        s.seg(poly[i],poly[(i+1)%len(poly)],0,0.3,"accent",0.05)      # black base trim
    s.box(-11.9,17.8,3.72,3.86,3.62,3.78,"accent")           # black string course, street side
    s.box(-9.6,3.6,3.74,3.9,3.95,4.95,"trim")                # SODA FOUNTAIN sign panel
    for i in range(12):
        u=-8.9+i*1.02; s.box(u-0.3,u+0.3,3.9,3.97,4.22,4.68,"accent")  # letter ticks
    for uc in (-10.9,5.2):                                   # black-outlined frieze panels
        s.box(uc-0.75,uc+0.75,3.74,3.84,4.85,4.97,"accent")
        s.box(uc-0.75,uc+0.75,3.74,3.84,3.95,4.07,"accent")
        s.box(uc-0.75,uc-0.63,3.74,3.84,3.95,4.97,"accent")
        s.box(uc+0.63,uc+0.75,3.74,3.84,3.95,4.97,"accent")
    for u in (-10,-6,-2,2,6,10,14):                          # gooseneck lamps
        s.box(u-0.07,u+0.07,3.8,4.25,5.05,5.18,"accent")
        s.cyl(u,4.28,0.17,4.82,5.05,mat="accent",seg=8)
    # blank SE end wall: large white sign panel + letter ticks (photo)
    s.box(-12.02,-11.86,-2.6,2.4,2.2,4.7,"trim")
    for i in range(6):
        v=-2.0+i*0.78; s.box(-12.1,-12.02,v-0.22,v+0.22,3.6,3.95,"accent")
        s.box(-12.1,-12.02,v-0.22,v+0.22,2.65,2.9,"accent")
    for h in (0.85,1.6,2.35,3.1):                            # painted-brick shadow courses
        s.seg((-11.9,3.72),(17.8,3.72),h,h+0.06,"wall",0.03)
        s.seg((17.7,-3.72),(-11.9,-3.72),h,h+0.06,"wall",0.03)
    return s

if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge","heldReason":'stage-5 judge fixes applied, pending independent re-judge; nomination not digitized - street facade from substitute photo evidence, NW/rear openings estimated; anchor unverified'}))
