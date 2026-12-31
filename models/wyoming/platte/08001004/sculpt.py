#!/usr/bin/env python3
"""Platte County Courthouse, 800 9th St, Wheatland (08001004). Evidence: nomination Section 7 + photos in Text PDF viewed. 1917 Neo-Classical Revival, two-story tan brick/stone, cross plan 96'4"x75', central 44x75 ft + N/S wings 26'2"x53', west monumental portico 4 Ionic terra-cotta columns + pediment + dentil cornice + frieze 'PLATTE COUNTY COURT HOUSE', A.D.1917 panel, triple west bays, paired N/S bays with pedimented entries, east pavilion semicircular window, central tin gable, flat tar/gravel wing roofs, brick parapet, SE chimney. Match: top candidate point-in-footprint, name exact, outline = cross plan; 1977 east Law Enforcement addition not in footprint/not modelled. u east, v north, front west.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '7cf8d1d1-4dae-4bdc-983f-18c65377f0e8', 'version': 1, 'outline': [[-104.9527583, 42.0558461], [-104.9527587, 42.0559208], [-104.9529584, 42.0559202], [-104.952958, 42.0558461], [-104.9530073, 42.0558459], [-104.9530066, 42.0557175], [-104.9529574, 42.0557176], [-104.952957, 42.0556533], [-104.9527574, 42.0556539], [-104.9527577, 42.0557206], [-104.952714, 42.0557207], [-104.9527147, 42.0558462], [-104.9527583, 42.0558461]]},
]
import math, sys
from pathlib import Path
REF="08001004"; NAME="Platte County Courthouse"
GERS="7cf8d1d1-4dae-4bdc-983f-18c65377f0e8"
ANG=0; EAVE=9.5; TOTAL=13.2
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.56, 0.56, 0.57, 1]; ACCENT=[0.25, 0.28, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-104.95285879166666,42.055784075)
WKB="0103000000010000000d00000086dff2fdf93c5ac0f88d0af725074540b05ea0fff93c5ac04595ab6928074540b49c3a45fd3c5ac0c817a364280745408a1d8d43fd3c5ac0f88d0af7250745405a965412fe3c5ac0cf0e5df525074540d1f7640ffe3c5ac04e2844c021074540ccde0841fd3c5ac0e3e71ac121074540a25f5b3ffd3c5ac00eb5b7a51f07454068812cfaf93c5ac08b32c0aa1f074540c8a06efbf93c5ac0545b45da210745403f1c2444f93c5ac0e91a1cdb21074540c8ba1347f93c5ac08d4de1f72507454086dff2fdf93c5ac0f88d0af725074540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories + basement; eave/parapet 9.5-10.1 m, portico pediment 10.9 m, central gable ridge 10.7 m (stage-5 lowered, gently sloping), SE chimney 13.2 m (photo proportion; no documented heights).')

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    def win0(seg,w,h0,h1):  # narrow sash, no added mullion (stage-5 regression guard)
        s.B.rect(s.T(*seg[0]),s.T(*seg[1]),0.5,w,h0,h1,"accent",mullions=0)
    # STAGE1 massing: cross plan from outline - central block u-12.3..12 v-7..6.9,
    # N/S wings u-8.2..8.3; two stories + basement, flat wing roofs, central
    # gently sloping tin gable, monumental west portico, SE chimney.
    s.walls(-10.8,12,-7,6.9,0,9.5)                      # central (facade behind portico)
    s.walls(-8.2,8.3,6.9,15.1,0,9.5); s.walls(-8.2,8.3,-14.5,-7,0,9.5)
    # flat tar/gravel wing roofs, panelised tiles behind the parapet
    for (v0,v1) in ((6.9,15.1),(-14.5,-7)):
        for i in range(5):
            for j in range(3):
                s.box(-8.2+i*3.3,-4.9+i*3.3,v0+j*(v1-v0)/3,v0+(j+1)*(v1-v0)/3,9.5,9.64,"roof")
    s.box(-10.8,12,-7,6.9,9.5,9.64,"roof")              # flat roof around gable
    # Stage 5: central tin gable gently sloping, inset from parapet,
    # ridge 10.7 (was 11.1 full-width) - only slightly above portico.
    s.roof_gable(-10.4,11.4,-5.6,5.5,9.85,10.7,axis="u",over=0.15)
    s.roof_gable(-12.7,-10.4,-5.2,5.2,9.5,10.9,axis="u",over=0.15,gable="trim")  # portico pediment
    for v in (-4.6,-1.55,1.55,4.6):
        s.column(-12.15,v,0.9,9.3,r=0.5,mat="trim")     # 4 Ionic columns (capitals below)
    for v in (-5.35,5.35):                              # halved end columns + brick pilasters
        s.column(-12.15,v,0.9,9.3,r=0.28,mat="trim")
        s.box(-11.35,-10.75,v-0.42,v+0.42,0.9,9.3,"wall")
    s.box(-12.9,-10.4,-5.4,5.4,0,0.9,"trim")            # portico podium/steps base
    s.chimney(6.5,-10.5,9.4,13.2,w=1.15,mat="wall")     # tall SE brick chimney (stage-5 raised)
    # STAGE2 openings/features
    # portico facade: twin-leaf door+transom, paired tall windows, 3 upper windows
    s.win(((-10.8,1.2),(-10.8,-1.2)),0.5,1.9,0.9,4.3,"door")
    for v in (-3.4,3.4): s.win(((-10.8,v+0.9),(-10.8,v-0.9)),0.5,1.5,1.6,4.4)
    for v in (-3.4,0,3.4): s.win(((-10.8,v+0.9),(-10.8,v-0.9)),0.5,1.5,5.6,8.6)
    s.steps(((-12.9,1.6),(-12.9,-1.6)),0.5,w=3.0,top=0.9,n=4)
    # west wing fronts: triple-window bays, two floors + basement windows
    for vc in (9.6,12.8,-9.7,-12.9):
        for h0,h1 in ((1.7,4.4),(5.6,8.4)):
            for dv in (-0.68,0,0.68):                    # triple west bays (stage 5)
                win0(((-8.2,vc+dv+0.32),(-8.2,vc+dv-0.32)),0.58,h0,h1)
        s.win(((-8.2,vc+0.55),(-8.2,vc-0.55)),0.5,1.0,0.3,1.1)  # basement window
    # north/south sides identical: 4 paired bays, centered pedimented entry
    for vv,sgn in ((15.1,1),(-14.5,-1)):
        for u in (-5.2,-1.8,1.8,5.2):
            for du in (-0.48,0.48):                      # paired side bays (stage 5)
                seg=((u+du-0.36,vv),(u+du+0.36,vv)) if sgn>0 else ((u+du+0.36,vv),(u+du-0.36,vv))
                win0(seg,0.66,1.7,4.4); win0(seg,0.66,5.6,8.4)
            seg=((u-0.55,vv),(u+0.55,vv)) if sgn>0 else ((u+0.55,vv),(u-0.55,vv))
            s.win(seg,0.5,1.0,0.3,1.1)                  # basement window
        seg=((1.1,vv),(-1.1,vv)) if sgn>0 else ((-1.1,vv),(1.1,vv))
        s.win(seg,0.5,1.7,0.9,4.0,"door")
        for du in (-0.48,0.48):                          # joined pair over side entry
            seg2=((du-0.36,vv),(du+0.36,vv)) if sgn>0 else ((du+0.36,vv),(du-0.36,vv))
            win0(seg2,0.66,5.6,8.4)
        s.box(-1.5,1.5,vv-0.15*sgn,vv+0.75*sgn,4.15,4.5,"trim")  # entry pediment slab
        s.steps(seg,0.5,w=2.6,top=0.9,n=4)
    # east rear: paired bays on wings, central pavilion semicircular window
    for vc in (9.6,12.8,-9.7,-12.9):
        for h0,h1 in ((1.7,4.4),(5.6,8.4)):
            for dv in (-0.48,0.48):                      # paired east bays (stage 5)
                win0(((8.3,vc+dv-0.36),(8.3,vc+dv+0.36)),0.66,h0,h1)
    # east pavilion semicircular-arched window set in the wall (was a
    # protruding full disc), terra-cotta arch trim + keystone + sill
    s.win(((12,-1.15),(12,1.15)),0.5,2.1,6.2,8.9,"arch")
    s.box(11.95,12.3,-1.35,1.35,5.95,6.2,"trim")
    s.win(((12,-1.0),(12,1.0)),0.5,1.5,1.7,4.4)
    for v in (-4.5,4.5): s.win(((12,v-0.9),(12,v+0.9)),0.5,1.5,5.6,8.4)
    # STAGE3 materials/refinement: dentil cornice + brick parapet all sides,
    # terra-cotta frieze sign panel + letter ticks, pilasters, stone plinth,
    # column capitals/bases, date panel.
    for (u0,u1,v0,v1) in ((-10.8,12,-7,6.9),(-8.2,8.3,6.9,15.1),(-8.2,8.3,-14.5,-7)):
        s.band(u0,u1,v0,v1,8.95,9.35,mat="trim",off=0.30)   # galvanized cornice (stage-5 pronounced)
        s.band(u0,u1,v0,v1,9.35,10.0,mat="wall",off=0.20)   # brick parapet
        s.band(u0,u1,v0,v1,9.95,10.12,mat="trim",off=0.26)  # parapet cap
        s.band(u0,u1,v0,v1,0,1.25,mat="trim",off=0.14)      # stone foundation/plinth
        s.band(u0,u1,v0,v1,4.85,5.15,mat="trim",off=0.06)   # belt course
    s.box(-12.75,-12.45,-5.2,5.2,8.55,9.35,"trim")          # frieze sign panel
    for i in range(21):
        v=-4.7+i*0.47; s.box(-12.82,-12.72,v-0.13,v+0.13,8.78,9.12,"accent")
    s.box(-10.95,-10.75,-0.8,0.8,4.55,5.15,"trim")          # A.D. 1917 panel
    for v in (-4.6,-1.55,1.55,4.6):
        s.box(-12.65,-11.65,v-0.55,v+0.55,8.85,9.35,"trim") # Ionic capital block
        s.box(-12.6,-11.7,v-0.5,v+0.5,0.9,1.35,"wall")      # brick plinth (substituted)
    for i in range(24):                                      # dentil row under frieze
        v=-5.05+i*0.44; s.box(-12.85,-12.55,v-0.11,v+0.11,8.28,8.55,"trim")
    for v in (-2.05,2.05):                                   # steps lamppost walls + lamps
        s.box(-14.3,-12.85,v-0.28,v+0.28,0,1.05,"trim")
        s.cyl(-14.05,v,0.09,1.05,2.5,mat="accent",seg=8)
        s.box(-14.28,-13.82,v-0.23,v+0.23,2.5,2.95,"accent")
    for vc in (7.2,11.2,14.6,-7.3,-11.3,-14.2):            # facade pilasters
        s.box(-8.45,-8.15,vc-0.32,vc+0.32,1.25,8.95,"wall")
        s.box(-8.5,-8.1,vc-0.4,vc+0.4,8.55,8.95,"trim")
    return s

if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge","heldReason":'stage-5 judge fixes applied, pending independent re-judge; anchor unverified; 1977 east addition excluded/unmodelled'}))
