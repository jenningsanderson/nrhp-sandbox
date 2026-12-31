#!/usr/bin/env python3
"""Masonic Temple, 105 N. Center St., Casper (05000926). Evidence read/seen:
NPS nomination Section 7 + Photos (SW corner, west facade, east rear with
fire escape, historic post-1914 view), fetched to shared Wyoming NPS cache
2026-12-30. 1914 brick masonry temple, raised basement, documented
rectangular 63 ft N-S x 103 ft E-W, reads three-and-one-half/four stories
(two main floors + mezzanine/balcony), NE corner of N. Center / E. First,
north side a party wall against the Townsend Hotel (1923). West facade:
three vertical bays of lighter tan brick inset in darker brick piers/frame,
arched center entrance with segmented rusticated stone arch, fanlight,
paired two-panel door, engraved keystone; paired narrow 1/1 double-hung
basement windows; north/south bays paired 1/1 double-hung windows in first
three rows, paired single-pane fixed in fourth; center bay single window
rows 2-3 and single pane at top; stone lintels/sills; elongated suspended
sign of seven white panels with Masonic symbols above entrance (symbols
not modelled); light-brick cornice with centered sandstone 'MASONIC
TEMPLE' tablet (lettering not modelled), crenelated brick parapet with
stone caps, roof sloping gently east, rectangular brick chimney at SE
corner. South side repeats facade pattern with seven bays of single 1/1
windows basement through top story. East rear plain red brick: one-story
flat-roofed cement-block basement entrance addition (two 12-light windows,
metal fire door at north end), steel fire escape to first/second-floor fire
doors, sparse double-hung windows. Tan/charcoal-mottled foundation brick
below rough ashlar water table. Named footprint matches documented main
rectangle; east addition/fire escape sit outside it (see README). Local
frame u east / v north; origin = footprint ring vertex-mean, never the
NRHP point. No arguments; writes candidate.gltf + rounds/stage-N beside
itself. No generic generator, no photo textures, no Mapillary.
Pending-judge."""
FOOTPRINTS=[
 {'gersId': 'dba893fe-de3a-42bc-b94e-9622b4968af8', 'version': 1, 'outline': [[-106.3246309, 42.8503481], [-106.3250315, 42.8503484], [-106.3250317, 42.8501807], [-106.3246311, 42.8501804], [-106.3246309, 42.8503481]]},
]
import math, sys
from pathlib import Path
REF="05000926"; NAME="Masonic Temple"
GERS="dba893fe-de3a-42bc-b94e-9622b4968af8"
ANG=0; EAVE=15.2; TOTAL=16.2
WALL=[0.62,0.47,0.33,1]; ROOF=[0.40,0.30,0.22,1]  # darker pier/foundation brick; roof slab brown-grey
ACCENT=[0.12,0.13,0.15,1]; TEXTURE="brick"
ANCHOR=(-106.3248313,42.8502644)
WKB="0103000000010000000500000059b1aec0c6945ac09ddbdf34d86c4540deaaeb50cd945ac05c1a6437d86c4540736ac251cd945ac05f189fb8d26c4540ee7085c1c6945ac0a0d91ab6d26c454059b1aec0c6945ac09ddbdf34d86c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Footprint local metres: rectangle x -16.49..16.49 (E-W), y -9.35..9.35 (N-S).
X0,X1,Y0,Y1=-16.49,16.49,-9.35,9.35
WEST=((X0,Y0),(X0,Y1)); SOUTH=((X0,Y0),(X1,Y0)); EAST=((X1,Y1),(X1,Y0)); NORTH=((X1,Y1),(X0,Y1))
ROWS=[(3.1,5.7),(6.9,9.5),(10.7,13.0),(13.8,15.0)]   # four window rows above basement

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: main rectangle, gently east-sloping roof, east addition.
    s.prism([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)],0,EAVE,mat="wall")
    s.roof_shed_u(X0+0.3,X1-0.3,Y0+0.3,Y1-0.3,15.55,15.15,over=0.05)
    s.box(X1,X1+2.3,-3.4,3.4,0,3.1,"wall")                # cement-block basement entry
    s.box(X1-0.05,X1+2.45,-3.6,3.6,3.1,3.35,"roof")
    if stage<2: return s
    # Stage 2 openings. West facade: three bays (t south->north).
    for vc in (-6.2,6.2):                                 # paired windows, side bays
        for dv in (-0.62,0.62):
            t=(vc+dv-Y0)/(Y1-Y0)
            s.win(WEST,t,0.85,0.75,2.15,"rect")            # basement pair
            for z0,z1 in ROWS: s.win(WEST,t,0.95,z0,z1,"rect")
    s.win(WEST,0.5,2.0,0.35,3.55,"arch")                   # arched center entrance
    for z0,z1 in ROWS[1:]:                                 # center bay single windows
        s.win(WEST,0.5,1.15,z0,z1,"rect")
    for dv in (-0.62,0.62):                                # center basement pair
        s.win(WEST,(dv-Y0)/(Y1-Y0),0.85,0.75,2.15,"rect")
    # South side: seven bays of single windows, basement through top.
    for k in range(7):
        t=(k+0.5)/7
        s.win(SOUTH,t,1.05,0.75,2.15,"rect")
        for z0,z1 in ROWS: s.win(SOUTH,t,1.1,z0,z1,"rect")
    # East rear: sparse windows, fire doors, addition windows/door.
    s.win(EAST,0.62,1.05,6.9,9.5,"rect")                   # 2nd-story window by fire escape
    s.win(EAST,0.45,0.95,11.6,13.0,"rect")                 # short upper windows
    s.win(EAST,0.68,0.95,11.6,13.0,"rect")
    s.win(EAST,0.45,1.05,3.1,5.6,"door")                   # fire doors
    s.win(EAST,0.45,1.05,6.9,9.4,"door")
    add_e=((X1+2.3,3.4),(X1+2.3,-3.4))
    s.win(add_e,0.32,1.5,1.0,2.6,"rect")                   # 12-light windows
    s.win(add_e,0.68,1.5,1.0,2.6,"rect")
    s.win(((X1,3.4),(X1+2.3,3.4)),0.5,1.0,0.15,2.5,"door") # metal fire door, north end
    # Steel fire escape: two landings + diagonal stair runs on east face.
    for z in (3.05,6.85):
        s.box(X1,X1+1.15,-2.2,2.6,z,z+0.14,"accent")
        s.rail(((X1+1.1,-2.2),(X1+1.1,2.6)),z+0.14,z+1.1,n=10)
    s.steps(((X1+0.85,2.6),(X1+0.85,-2.2)),0.5,w=0.85,top=3.05,n=9)
    s.steps(((X1+0.85,-2.2),(X1+0.85,2.6)),0.5,w=0.85,top=6.85,n=9)
    # SE corner chimney.
    s.chimney(X1-1.0,Y0+1.0,14.6,18.0,w=1.15,mat="wall")
    # Suspended sign: seven white panels above west entrance.
    for k in range(7):
        s.box(X0-0.62,X0-0.42,-0.34,0.34,4.35+k*0.72,4.95+k*0.72,"trim")
    if stage<3: return s
    # Stage 3 materials/refinement: piers, water table, cornice, crenellation.
    for v in (Y0+0.45,-3.1,3.1,Y1-0.45):                   # west darker piers (roof tone)
        s.box(X0-0.3,X0+0.02,v-0.55,v+0.55,2.45,EAVE,"roof")
    for k in range(8):                                     # south piers between 7 bays
        u=X0+(X1-X0)*k/7
        s.box(u-0.5,u+0.5,Y0-0.3,Y0+0.02,2.45,EAVE,"roof")
    s.band(X0,X1,Y0,Y1,0,2.45,mat="roof",off=0.06)         # mottled foundation brick
    s.band(X0,X1,Y0,Y1,2.45,2.75,mat="trim",off=0.16)      # ashlar water table
    s.band(X0,X1,Y0,Y1,14.95,EAVE+0.35,mat="trim",off=0.14)  # light-brick cornice
    s.box(X0-0.3,X0+0.02,-2.3,2.3,15.05,15.5,"trim")       # MASONIC TEMPLE tablet, unlettered
    # Crenelated parapet with stone caps (west, south, east; north party wall plain).
    def merlons(seg,n):
        (au,av),(bu,bv)=seg
        for k in range(n):
            t=(k+0.5)/n; u=au+(bu-au)*t; v=av+(bv-av)*t
            s.box(u-0.55,u+0.55,v-0.28,v+0.28,EAVE+0.35,TOTAL,"wall")
            s.box(u-0.62,u+0.62,v-0.34,v+0.34,TOTAL,TOTAL+0.14,"trim")
    merlons(((X0,Y0),(X0,Y1)),7); merlons(((X0,Y0),(X1,Y0)),13); merlons(((X1,Y0),(X1,Y1)),7)
    s.band(X0,X1,Y0,Y1,EAVE+0.35,EAVE+0.62,mat="wall",off=0.05)  # parapet base
    # Stone lintel/sill ticks on west + south rows.
    for vc in (-6.82,-5.58,-0.62,0.62,5.58,6.82):
        for z0,z1 in ROWS:
            s.box(X0-0.16,X0+0.02,vc-0.62,vc+0.62,z1,z1+0.16,"trim")
            s.box(X0-0.16,X0+0.02,vc-0.62,vc+0.62,z0-0.16,z0,"trim")
    for k in range(7):
        u=X0+(X1-X0)*(k+0.5)/7
        for z0,z1 in ROWS:
            s.box(u-0.7,u+0.7,Y0-0.16,Y0+0.02,z1,z1+0.16,"trim")
            s.box(u-0.7,u+0.7,Y0-0.16,Y0+0.02,z0-0.16,z0,"trim")
    # Cornerstone block, SE corner above water table.
    s.box(X1-0.85,X1+0.04,Y0-0.04,Y0+0.85,2.75,3.6,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: cornice 15.2 m, crenelated parapet 16.2 m, SE chimney 18.0 m; documented plan 63x103 ft, raised basement + four window rows.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            texture_from_stage=3,wall_color_from_stage=3,
            extras={"held":True,"heldReason":"named footprint matches documented 63x103ft; east addition outside footprint; pending-judge"}))
    import shutil
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"named footprint matches documented 63x103ft; east addition outside footprint; pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
