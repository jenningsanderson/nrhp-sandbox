#!/usr/bin/env python3
"""Chicago and Northwestern Railroad Depot, 35231 W. Dakota Ave., Powder
River (87002296). Evidence read/seen: NPS nomination Section 7 + Photos
(1986 Collier: front/south facade, west gable end with POWDER RIVER sign,
rear north + east side, garage/shed), shared Wyoming NPS cache 2026-12-30.
1910 one-story frame depot, documented 22x80 ft, eight bays, south front
projection wing 4x15 ft, intersecting gable roof wood shingles, open eaves
tongue-and-groove soffits + bracketed cornices, novelty siding boxed
corners, wood-pole foundation siding to grade, red-brick platform at facade.
Facade: 5'11 sliding freight door west end + 7-light transom, two 2/2 DH
+ a pair of 2/2 DH, 4-panel passenger door + transom, quarters door;
wing DH windows west/east; east elevation three 2/2 DH, southernmost
converted to entrance of early-1970s bathroom addition; rear north four DH
+ 4-panel door; two ridge chimneys, one corbelled cap retained.
FOOTPRINT too-small: Overture ML rectangle 8.8x6.7 m (width = documented
22 ft, length only ~29 of 80 ft) inside NRHP polygon, 1.8 m from point.
Modelled at documented 80x22 ft centred on the fragment anchor along its
axis (u = -17.7 deg, ESE); longitudinal position provisional. Anchor =
footprint ring vertex-mean, never NRHP point. Stage 3 HELD (judge mean
3.30, footprint 2.5): stage 5 fix = solid (not glazed) sliding freight
door with frame/rails/diagonal brace + 7-light transom above, red-brick
platform and chimneys (accent bucket recoloured brick; glazing moved to
the dark roof bucket), west sign raised/centred in the gable. Placement
unchanged and still provisional (too-small); contributing privy still
explicitly excluded (complex member, no dimensions in evidence).
No arguments; writes candidate.gltf (= rounds/stage-5.gltf).
No generator, no textures. PENDING-REJUDGE."""
FOOTPRINTS=[
 {'gersId': '3fd83e7a-dae9-4c37-b6a1-d87ba548e315', 'version': 4, 'outline': [[-106.986777, 43.034346], [-106.986879, 43.03437], [-106.986905, 43.034312], [-106.986803, 43.034287], [-106.986777, 43.034346]]},
]
REF="87002296"; NAME="Chicago and Northwestern Railroad Depot"
GERS="3fd83e7a-dae9-4c37-b6a1-d87ba548e315"
ANG=-17.7; EAVE=3.3; TOTAL=5.7
WALL=[0.9,0.88,0.82,1]; ROOF=[0.3,0.27,0.24,1]
ACCENT=[0.48,0.23,0.16,1]  # stage 5: red brick (platform/chimneys/sign/doors)
TEXTURE="clapboard"
ANCHOR=(-106.986841,43.03432875)
WKB="010300000001000000050000007bdcb75a27bf5ac0cc5f217365844540fd86890629bf5ac055fb743c6684454091d0967329bf5ac020eeea55648445400f26c5c727bf5ac0c7d63384638445407bdcb75a27bf5ac0cc5f217365844540"
HELD="stage 3 HELD mean 3.30 footprint 2.5; stage 5 solid freight door + brick platform/chimneys + raised gable sign; too-small ML fragment, longitudinal placement still provisional; pending-rejudge"
NOTE="Heights photo-estimated: eave 3.3 m, ridge 5.7 m; plan documented 80x22 ft, wing 15x4 ft."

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

# u ESE along documented 80 ft length, v NNE; south facade v=Y0.
X0,X1,Y0,Y1=-12.19,12.19,-3.35,3.35
WING=( -0.5,4.1,-4.57)  # u0,u1,front v (15 ft wide, 4 ft projection)
SOUTH=((X0,Y0),(X1,Y0)); NORTH=((X1,Y1),(X0,Y1))
EAST=((X1,Y0),(X1,Y1)); WEST=((X0,Y1),(X0,Y0))
def t(u,a,b): return (u-a)/(b-a)
def build(stage=5):  # stage 4 was the judge gate (no geometry)
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing: documented rectangle + south wing, intersecting gables,
    # wide open eaves (over=0.9), bathroom addition lean-to at east end.
    s.walls(X0,X1,Y0,Y1,0,EAVE)
    s.walls(WING[0],WING[1],WING[2],Y0,0,EAVE,sides="SEW")
    s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis="u",over=0.9)
    s.roof_gable(WING[0],WING[1],WING[2],0.4,EAVE,4.95,axis="v",over=0.7)
    s.walls(10.6,X1+1.6,-3.2,-0.6,0,2.5)          # bathroom addition (1970s)
    s.roof_shed_u(10.6,X1+1.6,-3.2,-0.6,2.5,2.9,over=0.15)
    if stage<2: return s
    # Stage 2 openings. South facade west->east. Stage 5: glazing uses the
    # dark roof bucket so the accent bucket can be red brick.
    GL="roof" if stage>=5 else "accent"
    if stage<5:
        s.win(SOUTH,t(-9.6,X0,X1),1.8,0.15,2.55,"rect",mat=GL)   # stage-3 glazed freight door (judge fault)
    s.win(SOUTH,t(-9.6,X0,X1),1.8,2.6,3.0,"rect",mat=GL)  # 7-light transom
    s.win(SOUTH,t(-6.2,X0,X1),0.95,1.05,2.65,"rect",mat=GL)  # DH window
    s.win(SOUTH,t(-3.4,X0,X1),0.95,1.05,2.65,"rect",mat=GL)  # DH window
    s.win(SOUTH,t(6.4,X0,X1),1.0,0.15,2.6,"door")     # passenger door+transom
    s.win(SOUTH,t(8.6,X0,X1),0.95,1.05,2.65,"rect",mat=GL)
    s.win(SOUTH,t(10.6,X0,X1),1.0,0.15,2.6,"door")    # quarters door
    WF=((WING[0],WING[2]),(WING[1],WING[2]))
    s.win(WF,0.38,0.9,1.05,2.65,"rect",mat=GL); s.win(WF,0.62,0.9,1.05,2.65,"rect",mat=GL)  # paired DH
    s.win(((WING[0],WING[2]),(WING[0],Y0)),0.5,0.85,1.05,2.65,"rect",mat=GL)  # wing west DH
    s.win(((WING[1],Y0),(WING[1],WING[2])),0.5,0.85,1.05,2.65,"rect",mat=GL)  # wing east DH
    for u in (-8.5,-3.5,2.5,7.5):                     # rear north 4 DH
        s.win(NORTH,t(u,X1,X0),0.95,1.05,2.65,"rect",mat=GL)
    s.win(NORTH,t(10.3,X1,X0),1.0,0.15,2.6,"door")    # rear door
    s.win(EAST,0.72,0.95,1.05,2.65,"rect",mat=GL); s.win(EAST,0.45,0.95,1.05,2.65,"rect",mat=GL)
    s.win(((X1+1.6,-3.2),(X1+1.6,-0.6)),0.5,0.8,0.9,2.1,"door")  # addition entry
    if stage>=5:  # door-helper transoms are accent=brick; reglaze them dark
        for seg,tt,w,h1 in ((SOUTH,t(6.4,X0,X1),1.0,2.6),(SOUTH,t(10.6,X0,X1),1.0,2.6),
                            (NORTH,t(10.3,X1,X0),1.0,2.6),
                            (((X1+1.6,-3.2),(X1+1.6,-0.6)),0.5,0.8,2.1)):
            s.win(seg,tt,w,h1+0.06,h1+0.55,"rect",mat="roof")
    if stage<3: return s
    # Stage 3 materials/refinement: eave brackets, brick platform, chimneys,
    # west station sign, boxed-corner trim, freight-door diagonal brace panel.
    s.brackets(SOUTH,EAVE-0.05,n=16); s.brackets(NORTH,EAVE-0.05,n=16)
    s.brackets(WF,EAVE-0.05,n=4)
    s.box(X0-0.4,X1+0.4,Y0-1.7,Y0-0.02,0,0.22,"accent")   # red-brick platform (accent=brick, stage 5)
    s.box(WING[0]-0.3,WING[1]+0.3,WING[2]-1.5,WING[2],0,0.22,"accent")
    s.chimney(-4.5,0,4.9,6.35,w=0.62,mat="accent")        # corbelled cap (trim cap)
    s.chimney(5.5,0,4.9,6.2,w=0.62,mat="accent")          # cap lost
    if stage>=5:  # sign raised/centred in west gable (eave 3.3, ridge 5.7)
        s.box(X0-0.16,X0-0.02,-1.45,1.45,3.62,4.14,"accent")  # POWDER RIVER, unlettered
        s.box(X0-0.18,X0-0.14,-1.45,1.45,4.14,4.2,"trim")
        s.box(X0-0.18,X0-0.14,-1.45,1.45,3.56,3.62,"trim")
    else:
        s.box(X0-0.16,X0-0.02,-1.7,1.7,2.15,2.65,"accent")    # POWDER RIVER sign, unlettered
    for u in (X0,X1):
        for v in (Y0,Y1): s.box(u-0.09,u+0.09,v-0.09,v+0.09,0,EAVE,"trim")
    if stage>=5:
        # Solid sliding freight door (5'11" wide): brick-red painted panel
        # proud of the facade, trim stiles/rails + diagonal brace, no glazing.
        s.box(-10.5,-8.7,Y0-0.14,Y0-0.04,0.12,2.55,"accent")
        for u in (-10.5,-9.6,-8.7):
            s.box(u-0.07,u+0.07,Y0-0.18,Y0-0.12,0.12,2.55,"trim")
        for h in (0.2,1.28,2.42):
            s.box(-10.5,-8.7,Y0-0.18,Y0-0.12,h,h+0.13,"trim")
        s.B.poly(s.T(*SOUTH[0]),s.T(*SOUTH[1]),t(-9.6,X0,X1),1.8,
                 [(-0.5,0.3),(-0.4,0.3),(0.5,2.38),(0.4,2.38)],"trim",0.17)
        # Corbelled cap course on the west chimney (retained per nomination).
        s.box(-4.5-0.42,-4.5+0.42,-0.42,0.42,6.02,6.2,"accent")
    else:
        s.box(-10.35,-8.85,Y0-0.1,Y0-0.03,0.3,2.4,"trim")     # freight door frame
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"stage":5,"status":"pending-rejudge","held":True,"heldReason":HELD}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
