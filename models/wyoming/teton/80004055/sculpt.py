#!/usr/bin/env python3
"""Chapel of the Transfiguration, Moose, Grand Teton National Park (80004055), 2 contributing buildings + 1 structure.
Evidence read/seen: NPS nomination Section 7 + Photos fetched cache-first paced to shared Wyoming NPS cache 2026-12-31 (looking west x3 incl. bell canopy/chapel/shed group, looking east rear). Chapel (1925): rectangular approx 22x50 ft, horizontally laid lodgepole pine logs saddlenotch-joined with sawn ends extending beyond walls, moderately pitched wood-shake gable roof, smaller gables over projections, spear-like tapered fascia ends, beveled vertical plank entry door with wrought-iron hardware, lattice casements shotgun-fashion along nave/sacristy side walls, large fixed-sash altar window framing the Tetons NW, cross on entry gable and chimney in photos. Second building modelled is the named Brides' Room footprint (nomination storage shed ancillary); Stage-5 fix (judge mean 3.10): bell canopy entrance structure (4 braced log poles, open gable, bell in log cage) added SE on the boardwalk axis (placement estimated from photo 1/nomination, no footprint for it; FOOTPRINTS/anchor unchanged), second footprint remodelled as the nomination's board-and-batten storage shed with NE drive-through shed roof (modern name Brides' Room), large dark ridge cross, corrected sacristy to the NW/NE footprint protrusion, enlarged altar window, chimney to SE/NE roof slope, lighter shake roofs.
Match: named candidate f60c916f v2 'Chapel of the Transfiguration' (7.6 m, 122.9 m2, polygon-overlap 1.00, name-sim 1.00) + named 88b5a807 v1 'Chapel of the Transfiguration Brides' Room' (18.3 m, 36.3 m2, overlap 1.00). footprintProblem one-of-several (single value; bell canopy unmodelled). Anchor = mean of all ring vertices of both footprints, never NRHP point. ANG=135, u NW to altar. No generator, no photo textures, no Mapillary, no Overpass. Stage 1-3, pending judge."""
FOOTPRINTS=[{'gersId': 'f60c916f-5ea9-46fc-8310-2fb8beb7b770', 'version': 2, 'outline': [[-110.7153502, 43.660082], [-110.715332, 43.6600666], [-110.7153117, 43.6600787], [-110.7152907, 43.6600912], [-110.7153031, 43.6601025], [-110.7152891, 43.6601111], [-110.7153577, 43.6601718], [-110.7153333, 43.660186], [-110.7153781, 43.6602252], [-110.7154635, 43.6601743], [-110.7154483, 43.660161], [-110.7154558, 43.6601568], [-110.7153633, 43.660074], [-110.7153502, 43.660082]]}, {'gersId': '88b5a807-8861-4451-84be-6b9cdfd9dfa0', 'version': 1, 'outline': [[-110.7152904, 43.6602343], [-110.7152422, 43.6602646], [-110.7152967, 43.6603103], [-110.7153449, 43.66028], [-110.7153305, 43.6602679], [-110.7153376, 43.6602633], [-110.715321, 43.6602494], [-110.7153138, 43.6602539], [-110.7152904, 43.6602343]]}]
REF="80004055"; NAME='Chapel of the Transfiguration'
GERS="f60c916f-5ea9-46fc-8310-2fb8beb7b770"
WALL=[0.4, 0.29, 0.19, 1]; ROOF=[0.47, 0.41, 0.33, 1]; ACCENT=[0.16, 0.22, 0.26, 1]
TEXTURE="clapboard"
ANCHOR=(-110.7153407, 43.6601812)
WKB="0103000000010000000e000000f98b344cc8ad5bc0d25625917dd445401172deffc7ad5bc04917f60f7dd445408e7cb9aac7ad5bc0a2a476757dd4454082e8a452c7ad5bc04e3052de7dd445408e4ea786c7ad5bc001c11c3d7ed44540dcebee4bc7ad5bc0011d41857ed44540469ca96bc8ad5bc0e85e718280d44540584f5205c8ad5bc077a38ff980d4454093f139c1c8ad5bc05eff644282d44540d47e6b27caad5bc071146a9780d44540a59eaae7c9ad5bc01e8cd82780d44540f2ae1f07caad5bc0b31d9d0480d445408e902683c8ad5bc04f78094e7dd44540f98b344cc8ad5bc0d25625917dd44540"
ANG=135; EAVE=3.3; TOTAL=7.35
NOTE="Stage 5: log chapel + board-and-batten shed (Brides Room footprint) + bell canopy on boardwalk axis (estimated placement, no canopy footprint); nave ridge 5.9 m, cross top 7.35 m, chimney 6.7 m estimated from photos; pending re-judge (see README)."

import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def win(s,u,v,w,h0,h1,kind="rect",face="S",mat="accent"):
    if face=="S": seg=((u+w/2,v),(u-w/2,v))
    elif face=="N": seg=((u-w/2,v),(u+w/2,v))
    elif face=="E": seg=((u,v+w/2),(u,v-w/2))
    else: seg=((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
def cross(s,u,v,h0,h1,mat="accent"):
    s.box(u-0.09,u+0.09,v-0.09,v+0.09,h0,h1,mat)
    s.box(u-0.09,u+0.09,v-0.72,v+0.72,h1-0.62,h1-0.44,mat)

# ANG=135: u toward NW (altar), v toward SW. Nave u[-8.5,6] v[2.8,9.3];
# entry projection SE; sacristy is the NW/NE footprint protrusion
# u[1.2,5.7] v[-1.4,2.8] (14 ft square per nomination, footprint-mapped);
# shed/brides' room NE u[1.3,7.6] v[-12.1,-7.0]; bell canopy SE on the
# boardwalk axis u[-21.2,-17.6] v[3.7,8.5] (estimated, no footprint).
NAVE=(-8.5,6.0,2.8,9.3); ENTRY=(-9.8,-8.5,4.6,8.5); SAC=(1.2,5.7,-1.4,2.8)
SHED=(1.3,7.6,-12.1,-7.0); CANOPY=(-21.2,-17.6,3.7,8.5)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0); s.B.c=s.T(-1,4)
    # Massing: log chapel, entry + sacristy projections with smaller
    # gables; board-and-batten shed; open bell canopy + boardwalk.
    for r,eave in ((NAVE,3.3),(ENTRY,2.9),(SAC,2.9)):
        s.prism([(r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3])],0,eave,mat="wall")
    s.roof_gable(*NAVE,3.3,5.9,axis="u",over=0.55)
    s.roof_gable(*ENTRY,2.9,4.6,axis="u",over=0.4)
    s.roof_gable(*SAC,2.9,4.7,axis="v",over=0.35)
    s.prism([(SHED[0],SHED[2]),(SHED[1],SHED[2]),(SHED[1],SHED[3]),(SHED[0],SHED[3])],0,2.7,mat="wall")
    s.roof_gable(*SHED,2.7,4.4,axis="u",over=0.45)
    # Shed drive-through: shallow shed roof on NE side (low v), posts.
    s.roof_shed_v(1.5,7.4,-14.6,-12.1,2.35,2.85,over=0.15)
    for u in (1.8,4.45,7.1): s.column(u,-14.3,0,2.4,r=0.11,mat="wall")
    s.chimney(-5.6,4.7,4.6,6.7,w=0.65,mat="trim")
    # Bell canopy: 4 braced log poles, open shake gable (roof quads only,
    # no gable infill), tie beams, bell in rustic log cage, sign board.
    for u in (-20.9,-17.9):
        for v in (4.0,8.2): s.column(u,v,0,3.3,r=0.15,mat="wall")
        s.box(u-0.12,u+0.12,3.9,8.3,3.05,3.3,"wall")
    for v in (4.0,8.2): s.box(-21.0,-17.8,v-0.12,v+0.12,3.05,3.3,"wall")
    for u,sgn in ((-20.9,1),(-17.9,-1)):  # stepped diagonal braces
        for v in (4.0,8.2):
            for i in range(3):
                s.box(u+sgn*(0.25+i*0.32)-0.09,u+sgn*(0.25+i*0.32)+0.09,
                      v-0.09,v+0.09,2.15+i*0.32,2.4+i*0.32,"wall")
    cu,cv=-19.4,6.1
    s.B.roof_quad("roof",(s.T(-21.7,3.2),3.3),(s.T(-17.1,3.2),3.3),
                  (s.T(-17.1,cv),5.0),(s.T(-21.7,cv),5.0))
    s.B.roof_quad("roof",(s.T(-17.1,9.0),3.3),(s.T(-21.7,9.0),3.3),
                  (s.T(-21.7,cv),5.0),(s.T(-17.1,cv),5.0))
    for du in (-0.55,0.55):
        for dv in (-0.55,0.55): s.column(cu+du,cv+dv,0.9,2.75,r=0.08,mat="wall")
    s.box(cu-0.65,cu+0.65,cv-0.65,cv+0.65,0.85,1.0,"wall")
    s.box(cu-0.65,cu+0.65,cv-0.1,cv+0.1,2.65,2.85,"wall")
    s.cone(cu,cv,0.42,1.85,2.6,mat="accent")
    s.box(-21.25,-21.05,5.2,7.0,2.82,3.08,"trim")  # entrance sign board
    s.box(-17.6,-9.9,5.5,6.7,0,0.12,"trim")  # boardwalk canopy->entry
    # Openings/features: large dark ridge cross, plank entry door + steps,
    # large altar window NW with mullions, lattice casements shotgun along
    # nave/sacristy side walls, spear fascia ends, shed door/windows NE.
    cross(s,-7.6,6.05,5.55,7.35)
    win(s,-9.8,6.55,1.15,0.2,2.55,"door",face="W")
    s.steps(((-9.95,7.6),(-9.95,5.5)),0.5,w=1.9,top=0.3,n=3)
    win(s,6.0,6.05,2.2,0.9,4.1,"rect",face="E")  # altar picture window
    s.box(6.02,6.12,5.98,6.12,0.9,4.1,"trim")
    s.box(6.02,6.12,4.95,7.15,2.45,2.58,"trim")
    for u in (-6.5,-4.0,-1.5):
        win(s,u,2.8,0.95,1.25,2.75,"rect",face="S")
    for u in (-6.5,-4.0,-1.5,1.0,3.5):
        win(s,u,9.3,0.95,1.25,2.75,"rect",face="N")
    for u in (2.6,4.4):
        win(s,u,-1.4,0.9,1.2,2.55,"rect",face="S")
    win(s,5.7,0.7,0.9,1.2,2.55,"rect",face="E")
    win(s,1.2,0.7,0.9,1.2,2.55,"rect",face="W")
    for u,v in ((-9.8,4.6),(-9.8,8.5),(6.0,2.8),(6.0,9.3)):
        s.box(u-0.5,u+0.5,v-0.09,v+0.09,3.55,3.72,"trim")  # spear fascias
    win(s,3.1,-12.1,1.0,0.15,2.3,"door",face="S")
    for u in (5.4,6.8): win(s,u,-12.1,0.8,1.2,2.25,"rect",face="S")
    win(s,4.45,-7.0,0.85,1.2,2.25,"rect",face="N")
    win(s,7.6,-9.55,0.85,1.2,2.25,"rect",face="E")
    win(s,1.3,-9.55,0.85,1.2,2.25,"rect",face="W")
    # Materials: horizontal lodgepole log courses + protruding sawn log
    # ends on chapel only; vertical board-and-batten strips on shed.
    for r,eave in ((NAVE,3.3),(ENTRY,2.9),(SAC,2.9)):
        h=0.5
        while h<eave-0.15:
            s.band(r[0],r[1],r[2],r[3],h,h+0.06,mat="trim",off=0.04); h+=0.5
        s.band(r[0],r[1],r[2],r[3],0,0.35,mat="trim",off=0.08)
        for u in (r[0],r[1]):
            for v in (r[2],r[3]):
                for hh in (0.45,1.25,2.05):
                    if hh<eave: s.box(u-0.28,u+0.28,v-0.14,v+0.14,hh,hh+0.2,"trim")
    u=SHED[0]+0.3
    while u<SHED[1]-0.15:
        s.box(u-0.05,u+0.05,SHED[2]-0.07,SHED[2]+0.01,0,2.7,"accent")
        s.box(u-0.05,u+0.05,SHED[3]-0.01,SHED[3]+0.07,0,2.7,"accent"); u+=0.55
    v=SHED[2]+0.3
    while v<SHED[3]-0.15:
        s.box(SHED[0]-0.07,SHED[0]+0.01,v-0.05,v+0.05,0,2.7,"accent")
        s.box(SHED[1]-0.01,SHED[1]+0.07,v-0.05,v+0.05,0,2.7,"accent"); v+=0.55
    s.band(SHED[0],SHED[1],SHED[2],SHED[3],0,0.3,mat="trim",off=0.07)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"stage-5 pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
