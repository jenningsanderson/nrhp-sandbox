#!/usr/bin/env python3
"""Wort Hotel, 50 N. Glenwood St., Jackson (99001507) -- stage-5 fix.
Evidence: NPS nomination Architectural Description + Photos (cache
2026-12-31; Broadway/Glenwood corner, Glenwood stone bays, Deloney
rear/porte-cochere), re-viewed for stage 5. Two stories + basement,
Tudor/Swiss-Alpine: orange-red brick first floor with brick pilasters
and cast-stone capitals, CREAM STUCCO second story with dark decorative
half-timbers and brackets at the break, very steep slate roof, tall
gabled wall dormers breaking the eave in regular rhythm, tall half-
timbered sign gable, two Glenwood stone gabled bays, three glazed
wood-frame entry vestibules (two Broadway, one Glenwood triple
sandstone arch), diamond-paned leaded window on Broadway, large
multi-light windows. Standing-seam metal on Deloney/lower slopes.
Stage-4 judge (mean 2.40, footprint 2.0): too-big merged 41.4x56.6 m
outline read as disjoint wings with notched infill, roof/dormers
undersized, stucco not dominant, entries/stone bays illegible, windows
small/irregular. Stage-5 fixes, FOOTPRINTS/anchor preserved exactly
and too-big flag/anchor-unverified standing: continuous street walls
on all four sides (east wing added, central infill suppressed to a
low flat roof invisible from the street), one continuous steep
perimeter roof ring at a raised ridge, upper story built as actual
cream-stucco volume (not an overlay) with applied half-timber pattern,
tall regular wall dormers, enlarged glazed vestibules and stone
gabled bays, larger regular multi-light windows.
No arguments; writes candidate.gltf and rounds/stage-5.gltf
(byte-identical); rounds/stage-1..3 preserved. Stage 5 pending
re-judge, publishable false. No generator/photo textures/Mapillary.
"""
FOOTPRINTS=[{'gersId': '9fa3689b-8fdd-48d0-a0fb-f04185ba46b5', 'version': 2, 'outline': [[-110.7631027, 43.479705], [-110.7631004, 43.4802157], [-110.7636108, 43.4802169], [-110.763613, 43.4797062], [-110.7631027, 43.479705]]}]
import sys
from pathlib import Path
REF="99001507"; NAME="Wort Hotel"
GERS="9fa3689b-8fdd-48d0-a0fb-f04185ba46b5"
ANG=0; EAVE=7.2; TOTAL=14.4
WALL=[0.62, 0.34, 0.24, 1]; ROOF=[0.27, 0.29, 0.32, 1]; ACCENT=[0.15, 0.12, 0.1, 1]
TEXTURE="brick"
ANCHOR=(-110.7633567, 43.479961)
WKB="0103000000010000000500000051ffb4acd6b05bc0255d33f966bd454021640fa3d6b05bc04c4343b577bd4540d537d5ffdeb05bc0463e54bf77bd45403b730f09dfb05bc01f58440367bd454051ffb4acd6b05bc0255d33f966bd4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

U=20.6; V=28.2; RIDGE=14.4; BREAK=3.6
# Perimeter wings tight to the street walls of the merged outline;
# central infill suppressed low and flat between them.
WEST=(-U,-5.0,-V,V); EAST=(12.0,U,-V,V)
SOUTH=(-5.0,12.0,-V,-12.5); NORTH=(-5.0,12.0,12.5,V)
INFILL=(-5.0,12.0,-12.5,12.5)
WINGS=(WEST,SOUTH,NORTH,EAST)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6)
    s.B.c=s.T(0,0)
    # Continuous perimeter massing: brick ground floor, cream stucco
    # upper story as real volume slightly proud of the brick, one
    # continuous steep roof ring (ridge 14.4 m) around all four wings.
    for (u0,u1,v0,v1) in WINGS:
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,BREAK,mat="wall")
        s.prism([(u0-0.14,v0-0.14),(u1+0.14,v0-0.14),(u1+0.14,v1+0.14),
                 (u0-0.14,v1+0.14)],BREAK,EAVE,mat="trim")
    s.roof_gable(*WEST,EAVE,RIDGE,axis="v",over=0.4,gable="trim")
    s.roof_gable(*EAST,EAVE,RIDGE,axis="v",over=0.4,gable="trim")
    s.roof_gable(*SOUTH,EAVE,RIDGE,axis="u",over=0.4,gable="trim")
    s.roof_gable(*NORTH,EAVE,RIDGE,axis="u",over=0.4,gable="trim")
    # Suppressed central infill: low flat roof, no street presence.
    s.prism([(INFILL[0],INFILL[2]),(INFILL[1],INFILL[2]),
             (INFILL[1],INFILL[3]),(INFILL[0],INFILL[3])],0,5.9,mat="wall")
    s.box(INFILL[0],INFILL[1],INFILL[2],INFILL[3],5.9,6.15,"roof")
    # Tall half-timbered sign gable bay on Broadway (south).
    s.prism([(-15.4,-V-0.7),(-8.6,-V-0.7),(-8.6,-24.6),(-15.4,-24.6)],
            0,BREAK,mat="wall")
    s.prism([(-15.54,-V-0.84),(-8.46,-V-0.84),(-8.46,-24.6),(-15.54,-24.6)],
            BREAK,10.6,mat="trim")
    s.roof_gable(-15.4,-8.6,-V-0.7,-24.6,10.6,13.4,axis="v",over=0.35,gable="trim")
    # Two Glenwood stone gabled bays: full-height stone volume
    # projecting west, gable front to near the ridge.
    for cv in (-13.0,13.0):
        s.prism([(-U-1.7,cv-3.8),(-U+0.6,cv-3.8),(-U+0.6,cv+3.8),
                 (-U-1.7,cv+3.8)],0,EAVE,mat="trim")
        s.roof_gable(-U-1.7,-U+0.6,cv-3.8,cv+3.8,EAVE,11.6,axis="u",
                     over=0.32,gable="trim")
    # Enlarged glazed entry vestibules: Glenwood triple-arch main entry
    # and two Broadway vestibules, steep gabled roofs, glazed fronts.
    s.prism([(-U-2.3,-3.9),(-U+0.3,-3.9),(-U+0.3,3.9),(-U-2.3,3.9)],
            0,4.1,mat="trim")
    s.roof_gable(-U-2.3,-U+0.3,-3.9,3.9,4.1,6.3,axis="u",over=0.3,gable="trim")
    for cv in (-2.5,0,2.5):
        s.win(((-U-2.3,cv-0.85),(-U-2.3,cv+0.85)),0.5,1.65,0.05,3.55,"arch")
    for cu in (1.5,13.5):
        s.prism([(cu-2.9,-V-2.1),(cu+2.9,-V-2.1),(cu+2.9,-V+0.3),
                 (cu-2.9,-V+0.3)],0,4.0,mat="trim")
        s.roof_gable(cu-2.9,cu+2.9,-V-2.1,-V+0.3,4.0,6.1,axis="v",
                     over=0.3,gable="trim")
        for du in (-1.45,1.45):
            s.win(((cu+du+0.8,-V-2.1),(cu+du-0.8,-V-2.1)),0.5,1.55,
                  0.05,3.45,"arch")
        s.box(cu-2.5,cu+2.5,-V-2.28,-V-2.08,3.55,3.85,"accent")
    # Large regular multi-light windows: ground 2.2 m, upper 1.8 m,
    # even bay rhythm on every street facade.
    def win2(seg,w,h0,h1):
        s.win(seg,0.5,w,h0,h1,"rect")
    for u in range(-17,19,6):
        if abs(u+12)>4.2:
            win2(((u+1.1,-V),(u-1.1,-V)),2.2,0.8,3.3)
            s.box(u-1.3,u+1.3,-V-0.34,-V-0.12,3.3,3.5,"trim")
            s.box(u-1.3,u+1.3,-V-0.34,-V-0.12,0.58,0.8,"trim")
        win2(((u+0.9,-V-0.14),(u-0.9,-V-0.14)),1.8,4.25,6.45)
    for v in range(-23,25,6):
        if abs(abs(v)-13)>5.0 and abs(v)>5.2:
            win2(((-U,v-1.1),(-U,v+1.1)),2.2,0.8,3.3)
            s.box(-U-0.34,-U-0.12,v-1.3,v+1.3,3.3,3.5,"trim")
            s.box(-U-0.34,-U-0.12,v-1.3,v+1.3,0.58,0.8,"trim")
        if abs(abs(v)-13)>5.0:
            win2(((-U-0.14,v-0.9),(-U-0.14,v+0.9)),1.8,4.25,6.45)
    for u in range(-17,19,6):
        win2(((u-0.9,V+0.14),(u+0.9,V+0.14)),1.8,4.25,6.45)
        win2(((u-0.8,V),(u+0.8,V)),1.6,1.05,2.95)
    for v in range(-23,25,6):
        win2(((U+0.14,v+0.9),(U+0.14,v-0.9)),1.8,4.25,6.45)
        win2(((U,v+0.8),(U,v-0.8)),1.6,1.05,2.95)
    # Sign-bay and stone-bay windows; diamond-paned window on Broadway.
    win2(((-11.0,-V-0.84),(-13.0,-V-0.84)),1.9,4.2,7.8)
    s.win(((-11.3,-V-0.84),(-12.7,-V-0.84)),0.5,1.35,8.9,10.25,"disc",mat="accent")
    for i,du in enumerate((-1.8,-0.6,0.6,1.8)):
        s.box(-12+du-0.22,-12+du+0.22,-V-1.0,-V-0.82,7.95,8.65,"accent")
    for cv in (-13.0,13.0):
        win2(((-U-1.7,cv-0.9),(-U-1.7,cv+0.9)),1.8,4.2,7.6)
        win2(((-U-1.7,cv-1.1),(-U-1.7,cv+1.1)),2.2,0.95,3.15)
        s.win(((-U-1.7,cv-0.45),(-U-1.7,cv+0.45)),0.5,0.85,8.6,9.7,"rect")
        for hh in (1.2,2.4,3.6,4.8,6.0):
            s.box(-U-1.86,-U-1.68,cv-3.8,cv+3.8,hh,hh+0.14,"accent")
    s.win(((-5.4,-V),(-6.6,-V)),0.5,1.1,1.65,2.85,"disc",mat="accent")
    # Tall gabled wall dormers breaking the eave in regular rhythm:
    # cream gablet front with dark timber edges, steep roof cheeks,
    # window in the stucco wall below (photo form).
    def dormer(u,v,face):
        w=2.5; base=EAVE-0.35; top=base+2.75; depth=3.1
        if face=="S":
            s.B.g.triangle("trim",P(s.T(u-w/2,v-0.18),base),
                           P(s.T(u+w/2,v-0.18),base),P(s.T(u,v-0.18),top))
            for sx in (-1,1):
                s.B.roof_quad("roof",(s.T(u+sx*w/2,v-0.25),base),
                              (s.T(u+sx*w/2,v+depth),base+0.9),
                              (s.T(u,v+depth),top+0.55),(s.T(u,v-0.25),top))
                s.box(u+sx*w/2-0.09,u+sx*w/2+0.09,v-0.3,v-0.1,base,base+1.15,"accent")
            s.box(u-0.09,u+0.09,v-0.3,v-0.1,base,top-0.35,"accent")
        elif face=="N":
            s.B.g.triangle("trim",P(s.T(u+w/2,v+0.18),base),
                           P(s.T(u-w/2,v+0.18),base),P(s.T(u,v+0.18),top))
            for sx in (-1,1):
                s.B.roof_quad("roof",(s.T(u+sx*w/2,v+0.25),base),
                              (s.T(u+sx*w/2,v-depth),base+0.9),
                              (s.T(u,v-depth),top+0.55),(s.T(u,v+0.25),top))
                s.box(u+sx*w/2-0.09,u+sx*w/2+0.09,v+0.1,v+0.3,base,base+1.15,"accent")
            s.box(u-0.09,u+0.09,v+0.1,v+0.3,base,top-0.35,"accent")
        else:  # W
            s.B.g.triangle("trim",P(s.T(u-0.18,v+w/2),base),
                           P(s.T(u-0.18,v-w/2),base),P(s.T(u-0.18,v),top))
            for sy in (-1,1):
                s.B.roof_quad("roof",(s.T(u-0.25,v+sy*w/2),base),
                              (s.T(u+depth,v+sy*w/2),base+0.9),
                              (s.T(u+depth,v),top+0.55),(s.T(u-0.25,v),top))
                s.box(u-0.3,u-0.1,v+sy*w/2-0.09,v+sy*w/2+0.09,base,base+1.15,"accent")
            s.box(u-0.3,u-0.1,v-0.09,v+0.09,base,top-0.35,"accent")
    for u in (-17,-5,1,7,13,18):
        if abs(u+12)>4.5: dormer(u,-V-0.14,"S")
    for u in (-17,-11,-5,1,7,13,18):
        dormer(u,V+0.14,"N")
    for v in (-23,-18,-7,-1,6,19,24):
        if abs(abs(v)-13)>5.5: dormer(-U-0.14,v,"W")
    # Half-timber pattern applied on the cream stucco: verticals at a
    # regular 2.4 m rhythm, horizontal bands at break and eave,
    # brackets at the stucco/brick break.
    for v in [x*2.4 for x in range(-11,12)]:
        s.box(-U-0.34,-U-0.14,v-0.1,v+0.1,BREAK,EAVE,"accent")
        s.box(U+0.14,U+0.34,v-0.1,v+0.1,BREAK,EAVE,"accent")
    for u in [x*2.4 for x in range(-8,9)]:
        s.box(u-0.1,u+0.1,-V-0.34,-V-0.14,BREAK,EAVE,"accent")
        s.box(u-0.1,u+0.1,V+0.14,V+0.34,BREAK,EAVE,"accent")
    s.band(-U-0.14,U+0.14,-V-0.14,V+0.14,BREAK-0.18,BREAK+0.08,mat="accent",off=0.22)
    s.band(-U-0.14,U+0.14,-V-0.14,V+0.14,EAVE-0.3,EAVE,mat="accent",off=0.22)
    s.brackets(((-U-0.3,V),(-U-0.3,-V)),BREAK,n=24)
    s.brackets(((U,-V-0.3),(-U,-V-0.3)),BREAK,n=18)
    s.brackets(((-U,V+0.3),(U,V+0.3)),BREAK,n=18)
    # Brick pilasters with cast-stone capitals, Broadway + Glenwood.
    for u in range(-15,20,6):
        s.box(u-0.45,u+0.45,-V-0.32,-V+0.05,0,BREAK-0.25,"wall")
        s.box(u-0.58,u+0.58,-V-0.38,-V+0.05,BREAK-0.45,BREAK-0.18,"trim")
    for v in range(-21,26,6):
        s.box(-U-0.32,-U+0.05,v-0.45,v+0.45,0,BREAK-0.25,"wall")
        s.box(-U-0.38,-U+0.05,v-0.58,v+0.58,BREAK-0.45,BREAK-0.18,"trim")
    # Sign-bay half-timbers.
    for u in (-14.4,-12.0,-9.6):
        s.box(u-0.1,u+0.1,-V-1.02,-V-0.82,BREAK,10.6,"accent")
    s.box(-15.54,-8.46,-V-1.02,-V-0.82,10.35,10.6,"accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Two stories + basement; ML height 6.26 m, eave 7.2 m ridge 14.4 m estimated from photos; merged 41.4x56.6 m outline modelled as continuous perimeter wings + suppressed infill; stage 5 pending re-judge (see README).")

if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 pending re-judge; too-big footprint"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
