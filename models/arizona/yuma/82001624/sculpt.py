#!/usr/bin/env python3
"""Balsz House (82001624), 475 2nd Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front elevation from northwest). 1899 one-story adobe/frame cottage, irregular plan, asymmetrical massing, intersecting gabled roofs (shingled), plastered walls, gable wall facing street with rectangular ventilator and casement door, second door in recessed facade adjoining, tall narrow discrete doors/windows, flat-roofed 1920s rear addition.
MATCH: Score 38.8, dist 1.2 m, area 225.9 m2, irregular 14-vertex outline fitting the irregular plan; footprint has a merged south-east tail, so the main intersecting-gable block is modelled on its north-west portion and the tail is not modelled. Identity probable, footprint merged.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -7.0..3.0, v -5.0..5.0 m about anchor, front west. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001624"; NAME="Balsz House"; GERS="cc74f29c-fd43-42ec-95df-ceff5bfb2c00"
ANG=0; EAVE=3.4; TOTAL=5.6
U0=-7.0; U1=3.0; V0=-5.0; V1=5.0; CU=-2.0; CV=0.0
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.42, 0.36, 0.32, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-114.62234926,32.71894130)
FOOTPRINTS=[
 {'gersId': 'cc74f29c-fd43-42ec-95df-ceff5bfb2c00', 'version': 1, 'outline': [[-114.6223277, 32.7189766], [-114.6223354, 32.7189854], [-114.6223534, 32.7189743], [-114.6223665, 32.7189894], [-114.6224091, 32.7189631], [-114.6224014, 32.7189544], [-114.6224241, 32.7189404], [-114.6224214, 32.7189373], [-114.6224335, 32.7189299], [-114.62232, 32.7187995], [-114.6222141, 32.7188647], [-114.6222444, 32.7188996], [-114.6223171, 32.7189832], [-114.6223216, 32.7189804], [-114.6223277, 32.7189766]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame, install_panelization
from manual_lib import Builder
# Stage-5 fix: panelize large wall/roof planes (<=2.4 m) so openings/features
# are not hidden/twisted by single-quad painter sorting in renders/viewers.
PANEL=[True,2.4]
if not getattr(Builder,'_nrhp_panelized',False):
    install_panelization(Builder,PANEL); Builder._nrhp_panelized=True
FR=Frame(0,0,ANG,panel=PANEL)
PTS=footprint_from_wkb("0103000000010000000f00000046b98f37d4a75cc06dcbdb6c075c40402889db57d4a75cc097a6adb6075c40407be35aa3d4a75cc00e959059075c404010e84cdad4a75cc0d8953bd8075c4040e64efa8cd5a75cc0f1c39cfb065c4040047fae6cd5a75cc05ca8a1b2065c4040816fe4cbd5a75cc0f7e2303d065c4040275591c0d5a75cc0f1af2f23065c4040d49b51f3d5a75cc0eb4e1ce5055c404064e94317d4a75cc0ca703c9f015c40400ba7165bd2a75cc0da5f2cc2035c4040a0072ddad2a75cc0c28defe6045c4040760f1a0bd4a75cc0cc2f39a4075c40400be6f91dd4a75cc0853bbc8c075c404046b98f37d4a75cc06dcbdb6c075c4040",-114.62234926,32.71894130)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=((-7.0,5.0),(-7.0,-1.0))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-7.0,3.0,-1.0,5.0,0,3.4)
    FR.gable(s.B,-7.0,3.0,-1.0,5.0,3.4,5.6,axis='u',over=0.35)
    s.walls(-5.0,3.0,-5.0,-1.0,0,3.2)
    FR.gable(s.B,-5.0,3.0,-5.0,-1.0,3.2,4.9,axis='v',over=0.3)
    # Stage 2: openings/features
    s.win(F,0.5,0.7,4.05,4.95)  # rectangular gable ventilator, street gable
    s.win(F,0.5,0.95,0.15,2.6,'door')  # casement door in gable wall
    s.win(((-5.0,-1.0),(-5.0,-5.0)),0.5,0.95,0.15,2.6,'door')  # recessed facade door
    for t in (0.25,0.55,0.85):
        s.win(N,t,0.75,0.9,2.7); s.win(((3.0,-5.0),(-5.0,-5.0)),t,0.75,0.9,2.7)
    s.win(E,0.3,0.75,0.9,2.7); s.win(E,0.7,0.75,0.9,2.7)
    # Stage 3: materials/refinement
    s.walls(3.0,6.5,-3.0,2.0,0,2.8)  # 1920s flat-roofed rear addition
    s.box(2.85,6.65,-3.15,2.15,2.8,2.98,mat='roof')
    s.win(((6.5,-3.0),(6.5,2.0)),0.5,0.9,0.9,2.4)
    s.band(-7.0,3.0,-1.0,5.0,3.18,3.4,mat='trim',off=0.06)
    # Stage 5: model the merged footprint's south-east tail as a low
    # flat-roofed wing (same language as the documented rear addition)
    s.walls(3.0,6.5,-5.0,-3.0,0,2.6)
    FR.slab(s.B,2.85,6.65,-5.15,-2.85,2.6,2.78,mat='roof')
    s.win(((6.5,-5.0),(6.5,-3.0)),0.5,0.85,0.9,2.35)
    s.win(((6.5,-5.0),(3.0,-5.0)),0.5,0.85,0.9,2.35)
    s.win(((-7.0,-1.0),(-7.0,-5.0)),0.5,0.75,0.9,2.7)  # tall narrow west window
    s.steps(F,0.5,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story + steep intersecting gables from sheet/photo proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
