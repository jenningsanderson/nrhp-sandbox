#!/usr/bin/env python3
"""Moreton Frewen House, 506 E. 23rd St, Cheyenne (75001904).
Evidence read/seen: NPS nomination Section 7 + continuation sheet and
Photos (single 1974 view from south on 23rd Street looking northwest,
sun porch on front replacing old open porch and west bay window, east
bay surviving under east gable) fetched to shared Wyoming NPS cache
2026-12-31. Small one-story early-1880s brick house, walls over a foot
thick, stuccoed about 1918-1920, original overall about 55 x 36 ft
including full front porch extending a short distance down each side;
two large bay windows on the front (south) and two on the west side,
12 ft ceilings, central hall to kitchen at rear; alterations: open
porch replaced by multi-windowed sun porch from the southwest corner
to beyond the front door enclosing the removed west front bay (French
doors), west rear L filled by added bedroom/bath, house set deep in
its lot with back against the alley. Lawn/tree are site, not modelled.
Match: candidate 925d9457 v2 named "Moreton Frewen House" (14.0 m from
NRHP point, name-sim 0.65, 266.1 m2, height 4.22 m), an L-plan whose
main block + rear wing fit the documented size and rear-kitchen/L
description. footprintProblem: point-in-footprint conflict -- the
NRHP point falls in unnamed rectangle c31ef381 (191.2 m2, about
10 x 19 m) east of the named house; that rectangle is rejected on
name + size/plan convergence (too narrow/long for 55 x 36 ft, no L),
the named footprint is used, and the anchor is its ring vertex-mean
(unverified), never the NRHP point. Local frame u NE along the front
(ANG 27.7), v NW; south front/sun porch at low v. Stages 1-3,
candidate == stage 3. No generic generator, no photo textures, no
Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': '925d9457-7e7a-44d9-abbb-b2b488ba8221', 'version': 2, 'outline': [[-104.8134339, 41.1416135], [-104.8134754, 41.1416725], [-104.8137149, 41.141577], [-104.8136328, 41.1414602], [-104.8134913, 41.1415166], [-104.8135319, 41.1415744], [-104.8134339, 41.1416135]]}]
import math, sys
from pathlib import Path
REF="75001904"
NAME='Frewen, Moreton, House'
GERS="925d9457-7e7a-44d9-abbb-b2b488ba8221"
ANG=27.7; EAVE=3.9; TOTAL=7.0
WALL=[0.97, 0.94, 0.86, 1]; ROOF=[0.35, 0.3, 0.27, 1]; ACCENT=[0.25, 0.3, 0.25, 1]; TEXTURE="stucco"
ANCHOR=(-104.8135467, 41.141569)
WKB="010300000001000000070000004c7d0f4d0f345ac007962364209244406fc61ffb0f345ac00c1f11532292444025f1a8e713345ac0d26ef4311f924440fcbc4e8f12345ac0c2572a5e1b9244402745d03d10345ac0aa6b48371d9244402d301ae810345ac0b5f9241c1f9244404c7d0f4d0f345ac00796236420924440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def winS(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind,mat)
def winN(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind,mat)
def winW(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind,mat)
def winE(s,u,v,w,h0,h1,kind="rect",mat="accent"): s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind,mat)
def block(s,u0,u1,v0,v1,h,mat="wall"): s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,h,mat=mat)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Documented original about 55 x 36 ft including front porch, one story, 12 ft ceilings; eave 3.9 m, gable ridge 7.0 m estimated from photo (see README).')

MAIN=(-12.2,1.6,-5.8,7.3); WING=(1.6,10.7,0.0,7.6); PORCH=(-11.6,0.6,-7.5,-5.8)
def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    s.B.c=s.T(-5.0,0.0)
    # Stage 1: main block with twin front gables (west/east, per photo),
    # rear NE wing (kitchen/addition L), low sun porch across front.
    block(s,*MAIN,EAVE)
    s.roof_gable(-12.2,-5.4,-5.8,7.3,EAVE,7.0,axis="v",over=0.35)
    s.roof_gable(-4.2,1.6,-5.8,7.3,EAVE,7.0,axis="v",over=0.35)
    s.roof_hip(-5.6,-4.0,-5.8,7.3,EAVE,5.6,2.0,over=0.3)
    # Stage 5: rear wing subordinated (lower eave/ridge, fenestrated
    # below) within the same named footprint; identity unverified.
    block(s,*WING,3.25 if stage>=5 else 3.6)
    s.roof_gable(*WING,3.25 if stage>=5 else 3.6,5.3 if stage>=5 else 6.1,axis="u",over=0.35)
    block(s,*PORCH,2.85)
    s.roof_shed_v(PORCH[0],PORCH[1],PORCH[2],PORCH[3],2.85,3.45,over=0.28)
    # Surviving east front bay under the east gable.
    if stage>=5:
        # Surviving east bay projecting clear of the sun porch,
        # under the east gable (1974 photo).
        s.box(-0.5,1.7,-8.0,-5.8,0,3.15,"wall")
        s.roof_hip(-0.5,1.7,-8.0,-5.8,3.15,4.0,0.8,over=0.2)
    else:
        s.box(-0.9,1.5,-7.5,-5.9,0,3.1,"wall")
        s.roof_hip(-0.9,1.5,-7.5,-5.9,3.1,3.9,0.8,over=0.2)
    s.chimney(-4.9,0.6,5.2,8.1,w=0.85,mat="wall")
    if stage<5: s.chimney(6.0,3.8,5.0,7.2,w=0.75,mat="wall")  # unevidenced
    if stage<2: return s
    # Stage 2: sun-porch glazing, door, bay and side windows.
    if stage>=5:
        # Sun-porch rhythm per photo: wide west window, smaller
        # opening, central door, east bay beyond -- not a uniform grid.
        winS(s,-9.7,-7.5,3.5,0.8,2.5,"rect")
        winS(s,-6.1,-7.5,1.25,0.85,2.5,"rect")
        winS(s,-3.7,-7.5,1.15,0.25,2.6,"door")
        winS(s,-2.2,-7.5,0.85,0.85,2.5,"rect")
        winS(s,0.6,-8.0,1.6,0.8,2.7,"rect")
        winE(s,1.7,-6.9,1.15,0.8,2.7,"rect"); winW(s,-0.5,-7.3,0.8,0.85,2.6,"rect")
    else:
        for u in (-10.4,-8.4,-6.4,-4.4): winS(s,u,-7.5,1.55,0.75,2.55,"rect")
        winS(s,-2.2,-7.5,1.15,0.25,2.6,"door")
        winS(s,0.3,-7.5,1.5,0.8,2.7,"rect")
        winE(s,1.5,-6.7,1.0,0.8,2.7,"rect"); winW(s,-0.9,-6.7,1.0,0.8,2.7,"rect")
    # West side bays (living/dining rooms) and plain side windows.
    for v in (-2.2,3.4):
        s.box(-12.75,-12.2,v-1.25,v+1.25,0,3.15,"wall")
        winW(s,-12.75,v,1.6,0.85,2.8,"rect")
    for v in (-4.4,0.6,5.6): winW(s,-12.2,v,1.05,0.95,2.95,"rect")
    for v in (1.6,3.9,6.2) if stage>=5 else (2.0,5.6):
        winE(s,10.7,v,1.05,0.9,2.6 if stage>=5 else 2.8,"rect")
    for u in (3.4,6.0,8.8) if stage>=5 else (4.2,7.6):
        winS(s,u,0.0,1.05,0.9,2.6 if stage>=5 else 2.8,"rect")
    for u in (-9.0,-5.0,-1.0,4.5,8.5): winN(s,u,7.45,1.05,0.95,2.9,"rect")
    # Gable lights: invented in stage 3 against blank photographed
    # gables -- removed at stage 5.
    if stage<5:
        winS(s,-8.8,-5.8,0.8,4.7,6.0,"rect"); winS(s,-1.3,-5.8,0.8,4.7,6.0,"rect")
    if stage<3: return s
    # Stage 3: stucco base/eave bands, porch piers, corner boards.
    for (u0,u1,v0,v1) in (MAIN,WING):
        s.band(u0,u1,v0,v1,0,0.55,mat="trim",off=0.12)
        s.band(u0,u1,v0,v1,EAVE-0.32,EAVE,mat="trim",off=0.2)
    s.band(*PORCH,2.55,2.85,mat="trim",off=0.16)
    for u in (-11.5,-7.9,-5.3,-4.45,-2.95,-1.35) if stage>=5 else (-11.5,-9.4,-7.4,-5.4,-3.4,-1.2,0.5):
        s.box(u-0.16,u+0.16,-7.68,-7.36,0,2.85,"trim")
    for (u,v) in ((-12.2,-5.8),(1.6,-5.8),(-12.2,7.3),(10.7,7.6)):
        s.box(u-0.2,u+0.2,v-0.2,v+0.2,0,EAVE,"trim")
    return s

if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    # Stage-5 fix candidate only; judged rounds/stage-1..3 not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
    print("candidate.gltf == rounds/stage-5.gltf")
