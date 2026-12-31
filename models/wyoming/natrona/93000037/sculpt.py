#!/usr/bin/env python3
"""Rialto Theater, 102 E. Second St., Casper (93000037). Evidence read/seen:
NPS nomination Section 7 + Photos (1989 Collier: south front, SW corner
front+west side, west side+rear, Rialto Barber Shop north end of west side),
shared Wyoming NPS cache 2026-12-30. 1921 New Lyric, remodelled 1922
Dubois & Goodrich; rectangular 50x100 ft brick, two very tall stories,
substantial parapet above tar-and-gravel flat roof, storefronts south+west,
east abuts neighbour, north on alley. South facade upper three bays: two
large picture windows flanked by 1/1 DH topped with three stationary
panels, middle triple 1/1 DH; decorative brickwork above windows, metal
primary+secondary cornice egg-and-dart/dentil oversized brackets, brick
parapet. Metal marquee wraps south+west (west full length), triangular
neon blade sign SW corner marquee to above parapet. West eight bays,
ground 8 windows + 4 doors, barbershop original storefront at north end,
upper six contrasting inset brick panels emulating windows, cornice carried
round, parapet last 2/3 different-colour brick. Ground south altered:
two double doors, stone infill SW corner, cigar/jewelry stores.
MATCH REASSIGNED: weak candidate 103d4e8f near NRHP point (-106.3196) is
~440 m east of 102 E. Second (Second/Center corner per Section 7+photos);
chosen Overture-named 'Rialto Theater' e1f85e4e found under Townsend Hotel
candidates: 15.2x30.6 m = documented 50x100 ft, SW corner Second/Center.
Anchor = footprint ring vertex-mean. No arguments; candidate = stage 3.
No generator, no textures. PENDING-JUDGE."""
FOOTPRINTS=[
 {'gersId': 'e1f85e4e-694e-4b1a-9a5c-38ae2b52e084', 'version': 2, 'outline': [[-106.3248455, 42.8488304], [-106.3248469, 42.8491077], [-106.325032, 42.8491072], [-106.3250305, 42.8488299], [-106.3248455, 42.8488304]]},
]
REF="93000037"; NAME="Rialto Theater"
GERS="e1f85e4e-694e-4b1a-9a5c-38ae2b52e084"
ANG=0; EAVE=10.2; TOTAL=11.6
WALL=[0.4,0.25,0.19,1]; ROOF=[0.32,0.31,0.3,1]; ACCENT=[0.13,0.16,0.18,1]; TEXTURE="brick"
ANCHOR=(-106.324938725,42.8489688)
WKB="010300000001000000050000002db0c744ca945ac0e0ec7b79a66c45403feda64aca945ac01124a58faf6c4540d2890453cd945ac02966738baf6c4540f6ecb94ccd945ac0f82e4a75a66c45402db0c744ca945ac0e0ec7b79a66c4540"
HELD="named footprint reassigned from Townsend candidates, 50x100ft documented match at Second/Center; NRHP point ~440m east rejected; pending-judge"
NOTE="Heights photo-estimated: cornice 10.2 m, parapet 11.6 m, blade sign ~14.2 m; plan documented 50x100 ft."

import math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

X0,X1,Y0,Y1=-7.6,7.6,-15.3,15.3   # u east, v north; south front Y0, west side X0
SOUTH=((X0,Y0),(X1,Y0)); WEST=((X0,Y1),(X0,Y0)); NORTH=((X1,Y1),(X0,Y1)); EAST=((X1,Y0),(X1,Y1))
def t(u,a,b): return (u-a)/(b-a)
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing: 50x100 ft block, flat tar/gravel roof behind parapet.
    s.prism([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)],0,EAVE,mat="wall")
    s.box(X0+0.35,X1-0.35,Y0+0.35,Y1-0.35,EAVE-0.15,EAVE+0.45,"roof")
    s.band(X0,X1,Y0,Y1,EAVE,TOTAL,mat="wall",off=0.05)   # brick parapet
    if stage<2: return s
    # Stage 2 openings. South upper three bays.
    for cx in (-4.7,4.7):
        s.win(SOUTH,t(cx,X0,X1),1.7,5.9,8.6,"rect")                    # picture
        for dx in (-1.55,1.55): s.win(SOUTH,t(cx+dx,X0,X1),0.75,5.9,8.6,"rect")
        for dx in (-1.3,0,1.3): s.win(SOUTH,t(cx+dx,X0,X1),0.95,8.75,9.45,"rect")  # 3 panels
    for dx in (-1.25,0,1.25): s.win(SOUTH,t(dx,X0,X1),0.85,5.9,8.6,"rect")  # middle triple DH
    # South ground: theatre double doors, storefronts, stone infill SW.
    s.win(SOUTH,t(-2.6,X0,X1),2.2,0.1,3.1,"door"); s.win(SOUTH,t(-0.2,X0,X1),2.2,0.1,3.1,"door")
    s.win(SOUTH,t(3.4,X0,X1),3.4,0.5,3.2,"rect"); s.win(SOUTH,t(6.3,X0,X1),2.0,0.5,3.2,"rect")
    s.box(X0,X0+2.6,Y0-0.09,Y0-0.02,0,3.4,"trim")        # 1960s stone infill
    # West ground: 8 windows + 4 doors alternating; barbershop north end.
    for i,v in enumerate((-12.5,-9.5,-6.5,-3.5,-0.5,2.5,5.5,8.5)):
        s.win(WEST,t(v,Y1,Y0),1.7,0.55,3.15,"rect")
    for v in (-11.0,-5.0,1.0,7.0):
        s.win(WEST,t(v,Y1,Y0),1.05,0.1,3.0,"door")
    s.win(WEST,t(12.6,Y1,Y0),3.6,0.45,3.25,"rect")       # barber storefront
    s.win(WEST,t(14.4,Y1,Y0),1.0,0.1,3.0,"door")
    # West upper: six inset contrasting panels + two windows at south bays.
    for v in (-1.0,2.2,5.4,8.6,11.8,14.2):
        s.box(X0-0.1,X0-0.02,v-0.85,v+0.85,5.9,9.3,"trim")
    for v in (-12.8,-9.2): s.win(WEST,t(v,Y1,Y0),1.0,6.1,8.7,"rect")
    for u in (-4.5,0,4.5): s.win(NORTH,t(u,X1,X0),0.95,5.6,8.2,"rect")  # alley rear, sparse
    s.win(NORTH,0.5,1.1,0.1,2.9,"door")
    if stage<3: return s
    # Stage 3 materials: cornices+brackets S/W, marquee wrap, blade sign,
    # decorative brick bands, different-colour west parapet north 2/3.
    s.band(X0,X1,Y0,Y1,9.55,EAVE,mat="trim",off=0.18)    # primary cornice
    s.band(X0,X1,Y0,Y1,9.15,9.4,mat="trim",off=0.1)      # secondary cornice
    s.brackets(SOUTH,9.55,n=9); s.brackets(WEST,9.55,n=18)
    s.band(X0,X1,Y0,Y1,TOTAL-0.35,TOTAL,mat="trim",off=0.1)  # parapet coping/brick band
    s.box(X0-0.14,X0-0.05,-4.5,Y1,10.25,TOTAL-0.3,"trim")    # west parapet diff. brick
    for cx in (-4.7,0,4.7):                              # decorative brick above windows
        s.box(cx-1.9,cx+1.9,Y0-0.12,Y0-0.03,8.7,9.1,"trim")
    # Marquee: south front + west full length, fascia band.
    s.box(X0-1.9,X1-0.6,Y0-1.9,Y0,3.55,4.05,"accent")
    s.box(X0-1.9,X0,Y0-1.9,Y1-0.4,3.55,4.05,"accent")
    s.box(X0-1.95,X1-0.6,Y0-1.95,Y0-1.82,4.05,4.75,"trim")   # south fascia/sign board
    s.box(X0-1.95,X0-1.82,Y0-1.9,Y1-0.4,4.05,4.55,"trim")    # west fascia
    # Triangular blade sign SW corner, marquee to above parapet (box approx).
    s.box(X0-1.15,X0-0.25,Y0-1.15,Y0-0.25,4.0,14.2,"accent")
    s.box(X0-1.25,X0-0.15,Y0-1.25,Y0-0.15,13.7,14.35,"trim")
    s.box(1.2,6.8,Y0-0.16,Y0-0.05,4.85,5.55,"accent")    # RIALTO sign panel, unlettered
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            texture_from_stage=3,wall_color_from_stage=3,
            extras={"held":True,"heldReason":HELD}))
    import shutil
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":HELD}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
