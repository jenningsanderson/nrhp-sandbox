#!/usr/bin/env python3
"""Squirrel Meadows Guard Station, Forest Rd 20031 (90000149).
Evidence read/seen: NPS nomination Section 7 + continuation sheets +
Photos fetched 2026-12-31 (cabin NW/SW/SE/NE corners, station grounds,
outhouse east end). Two contributing buildings: log cabin + frame
outhouse; cabin modelled (matched building), outhouse unmodelled.
Cabin 32x18 ft two-room log, kitchen west 11x17, living/bedroom east
13x17, 6 ft screened porch east end; front-gabled roof axis east-west,
overhanging eaves, ridgepole/purlin lodgepole, light-green galvanized
metal over wood shingles; lodgepole log walls brown-stained, split-pole
chinking, saddle notches, crown ends; concrete foundation; entries
east (panel, 4 lights, offset south, screen door on porch) and west
(centered panel, 1 light, now principal); five sliding sash windows
6 lights/sash, two north, two south, one east; brick/concrete chimney.
Outhouse 4.5x3.5 ft false-log, green shingle gable -- no footprint.
Third cabin 180 ft south is Wyoming Fish & Game, excluded.
Match scrutinized: named candidate 61c5f44b v1 'Squirrel Meadows Guard
Station' (OSM, 82.0 m2, 55.2 m from NRHP point, name-sim 1.00). The
55.2 m is NRHP point offset: the only other candidate (108.8 m south)
matches the excluded Fish & Game cabin position, and the named outline
10.6x8.1 m long axis vs documented 9.75 m length (porch incl.) fits;
width is oversize vs documented 5.49 m, walls modelled to documented
width centred in outline. footprintProblem: one-of-several (outhouse
unmodelled) + too-big width. Frame u along cabin axis east-northeast
(ANG 26.7, porch +u/east), v north-west side; origin ring vertex-mean.
Stages 1 massing/porch/gable, 2 openings/chimney, 3 log coursing/
screening/materials. Stage 5 fix (judge mean 3.30, held
one-of-several): porch rebuilt open/screened (posts + mesh panels +
offset-south screen door + steps, not a solid block), taller brick
chimney with thin pipe, legible east 4-light/west 1-light doors with
transoms. Outhouse still unmodelled -- no footprint, none invented;
resource remains partial/held. candidate == stage-5, pending re-judge."""
FOOTPRINTS=[{'gersId': '61c5f44b-6747-4893-a583-9a5f999c724f', 'version': 1, 'outline': [[-111.0219822, 44.0631024], [-111.0220962, 44.0630614], [-111.0220454, 44.0629983], [-111.0219329, 44.0630404], [-111.0219822, 44.0631024]]}]
REF="90000149"; NAME='Squirrel Meadows Guard Station'
GERS="61c5f44b-6747-4893-a583-9a5f999c724f"
ANCHOR=(-111.0220142, 44.0630506)
WKB="010300000001000000050000000686072868c15bc049264cbd130846406a172e066ac15bc0eb515d6512084640be011c3169c15bc00f1a0b5410084640360d405967c15bc0d32934b5110846400686072868c15bc049264cbd13084640"
ANG=26.7; EAVE=2.75; TOTAL=4.65
WALL=[0.36,0.26,0.17,1]; ROOF=[0.47,0.57,0.47,1]; ACCENT=[0.27,0.33,0.35,1]; TEXTURE="clapboard"  # horizontal log coursing
NOTE="Documented cabin 32x18 ft incl 6 ft screened east porch; outline 10.6x8.1 m oversize in width, walls to documented 5.49 m; light-green metal roof (see README)."

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1: log cabin block west, screened porch east, front gable
    # over both with overhanging eaves, concrete foundation.
    s.box(-4.95,4.95,-2.82,2.82,0,0.32,"trim")
    s.prism([(-4.88,-2.74),(3.05,-2.74),(3.05,2.74),(-4.88,2.74)],0.3,EAVE,mat="wall")
    s.box(3.05,4.88,-2.74,2.74,0.3,0.45,"wall")  # porch floor
    s.box(3.05,4.88,-2.74,2.74,2.45,2.62,"wall")  # porch header under gable
    for v in (-2.62,-0.55,0.55,2.62): s.column(4.8,v,0.45,2.5,r=0.11,mat="wall")
    for u in (3.95,): 
        for v in (-2.62,2.62): s.column(u,v,0.45,2.5,r=0.11,mat="wall")
    s.roof_gable(-4.88,4.88,-2.74,2.74,EAVE,TOTAL,axis="u",over=0.55)
    # Stage 2: west principal door, east/porch doors offset south,
    # 2+2 sliding sash windows, east window, brick chimney, porch posts.
    winW(s,-4.88,0,1.0,0.32,2.35,"door")
    winE(s,4.88,-1.35,0.95,0.32,2.3,"door")
    winE(s,3.05,-1.35,0.95,0.32,2.3,"door")
    for u in (-2.9,0.6):
        winN(s,u,2.74,1.25,1.25,2.25); winS(s,u,-2.74,1.25,1.25,2.25)
    winE(s,4.88,1.15,1.1,1.25,2.25)
    s.box(-0.95,-0.45,-0.25,0.25,3.4,5.55,"wall")  # tall brick stack
    for hh in (4.3,4.75,5.2): s.box(-0.97,-0.43,-0.27,0.27,hh,hh+0.06,"roof")
    s.cyl(-0.7,0,0.08,5.5,6.35,mat="accent")  # thin stovepipe above stack
    s.steps(((-4.88,0.9),(-4.88,-0.9)),0.5,w=1.5,top=0.32,n=2)
    s.steps(((4.88,-0.45),(4.88,-2.25)),0.5,w=1.4,top=0.45,n=2)  # east porch steps
    # Door frames + transom lights (west 1-light, east 4-light panel doors)
    s.box(-4.97,-4.86,-0.62,0.62,2.38,2.62,"accent")
    s.box(2.96,3.07,-1.97,-0.73,2.33,2.57,"accent")
    # Stage 3: log coursing, saddle-notch corners, crown-end taper hint,
    # porch screening panels, exposed rafter/purlin ends at gables.
    log_courses(s,-4.88,3.05,-2.74,2.74,2.7)
    corner_logs(s,-4.88,3.05,-2.74,2.74,2.7)
    # Screen mesh: pale panels with dark grid, east face either side of
    # the offset-south screen door (v=-1.35), plus north/south sides.
    for v0,v1 in ((-2.62,-1.9),(-0.8,0.5),(0.62,2.62)):
        s.box(4.82,4.88,v0,v1,0.55,2.42,"trim")
        for vv in [v0+(v1-v0)*k/4 for k in range(1,4)]:
            s.box(4.88,4.93,vv-0.025,vv+0.025,0.55,2.42,"wall")
        for hh in (1.15,1.75):
            s.box(4.88,4.93,v0,v1,hh,hh+0.05,"wall")
        s.box(4.8,4.94,v0,v1,0.45,0.58,"wall")  # screen sill
    for v in (-2.7,2.7):
        s.box(3.1,4.8,v-0.03,v+0.03,0.55,2.42,"trim")
        for u in (3.55,4.0,4.45):
            s.box(u-0.025,u+0.025,v-0.05,v+0.05,0.55,2.42,"wall")
        for hh in (1.15,1.75):
            s.box(3.1,4.8,v-0.05,v+0.05,hh,hh+0.05,"wall")
        s.box(3.05,4.85,v-0.07,v+0.07,0.45,0.58,"wall")
    for u in (-5.25,5.25):
        for v in (-1.8,0,1.8):
            s.box(u-0.28,u+0.28,v-0.09,v+0.09,3.15-abs(v)*0.34,3.33-abs(v)*0.34,"wall")
    return s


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
def winN(s,u,v,w,h0,h1,kind="rect"): s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind)
def winS(s,u,v,w,h0,h1,kind="rect"): s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind)
def winE(s,u,v,w,h0,h1,kind="rect"): s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind)
def winW(s,u,v,w,h0,h1,kind="rect"): s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind)
def log_courses(s,u0,u1,v0,v1,h1,step=0.34):
    h=step
    while h<h1-0.1:
        s.band(u0,u1,v0,v1,h,h+0.045,mat="trim",off=0.035); h+=step
def corner_logs(s,u0,u1,v0,v1,h1):
    for u in (u0,u1):
        for v in (v0,v1):
            for k in range(int(h1/0.34)):
                hh=0.08+k*0.34; ext=0.22 if k%2 else 0.1
                s.box(u-ext,u+ext,v-0.13,v+0.13,hh,hh+0.2,"trim")
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix; footprintProblem one-of-several partial (outhouse unmodelled, no footprint) + too-big width"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
