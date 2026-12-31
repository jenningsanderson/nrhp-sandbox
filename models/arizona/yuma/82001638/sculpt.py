#!/usr/bin/env python3
"""Hodges, Peter B., House (82001638), 209 Orange Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front from northwest). 1905 one-story adobe Georgian Revival-influenced house, symmetrical, core 40 ft square, rectangular bay windows front and frame porch rear, main roof truncated hip, centre gables extend to front/side facades, circular ventilators floral cut-outs in gables, hipped roof band below eave covering window bays terminating at pedimented entry, stucco finished to resemble coursed masonry with quoins.
MATCH: Nearest candidate 12.0 m, score 28.0, area 169.5 m2 but outline bent/merged spanning 23.2 m north-south; documented core 12.2 m square modelled on northern portion nearest NRHP point, southern tail not modelled. Same GERS is secondary candidate for neighbouring refs; assigned here as nearest. Identity held, merged.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -5.0..6.5, v 0.0..11.0 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001638"; NAME="Hodges, Peter B., House"; GERS="f9d3aedb-75b6-4eab-82f0-f69975a381a4"
ANG=0; EAVE=3.6; TOTAL=6.0
U0=-5.0; U1=6.5; V0=0.0; V1=11.0; CU=0.75; CV=5.5
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.43, 0.39, 0.35, 1]; ACCENT=[0.27, 0.29, 0.31, 1]; TEXTURE="ashlar"
ANCHOR=(-114.62227671,32.71900281)
FOOTPRINTS=[
 {'gersId': 'f9d3aedb-75b6-4eab-82f0-f69975a381a4', 'version': 1, 'outline': [[-114.6222245, 32.7191033], [-114.6222386, 32.7191094], [-114.6223654, 32.7190331], [-114.6223216, 32.7189804], [-114.6223171, 32.7189832], [-114.6222444, 32.7188996], [-114.6222254, 32.7189107], [-114.6222245, 32.7191033]]},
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
PTS=footprint_from_wkb("010300000001000000080000004791b586d2a75cc00cf9b1930b5c4040c453d9c1d2a75cc0839fddc60b5c40405ecaafd5d4a75cc0e99ed046095c40400be6f91dd4a75cc0853bbc8c075c4040760f1a0bd4a75cc0cc2f39a4075c4040a0072ddad2a75cc0c28defe6045c404065ef7b8ad2a75cc04b9f0c44055c40404791b586d2a75cc00cf9b1930b5c4040",-114.62227671,32.71900281)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=E
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-5.0,6.5,0.0,11.0,0,3.6)
    FR.hip(s.B,-5.0,6.5,0.0,11.0,3.6,6.0,inset=3.6,over=0.45)
    FR.slab(s.B,-5.55,7.05,-0.55,11.55,3.25,3.48,mat='roof')  # hipped band below eave approx
    # Stage 2: openings/features
    s.win(F,0.5,1.1,0.15,2.7,'door')
    s.win(F,0.18,1.5,0.85,2.7); s.win(F,0.82,1.5,0.85,2.7)
    for t in (0.25,0.75):
        s.win(N,t,1.2,0.85,2.7); s.win(S,t,1.2,0.85,2.7)
    s.win(W,0.5,1.0,0.15,2.65,'door')
    # Stage 3: materials/refinement
    # Stage 5: centre gables in facade planes (not dormers), each with
    # circular floral ventilator
    FR.gable(s.B,3.6,6.65,3.7,7.3,3.6,6.05,axis='u',over=0.15)
    s.win(((6.65,3.7),(6.65,7.3)),0.5,0.85,4.55,5.4,'disc')
    FR.gable(s.B,-1.05,2.55,8.1,11.15,3.6,6.05,axis='v',over=0.15)
    s.win(((-1.05,11.15),(2.55,11.15)),0.5,0.85,4.55,5.4,'disc')
    FR.gable(s.B,-1.05,2.55,-0.15,2.9,3.6,6.05,axis='v',over=0.15)
    s.win(((2.55,-0.15),(-1.05,-0.15)),0.5,0.85,4.55,5.4,'disc')
    s.walls(6.5,7.35,1.2,3.6,0,2.9); s.walls(6.5,7.35,7.4,9.8,0,2.9)  # front bay windows
    FR.slab(s.B,6.4,7.5,1.05,3.75,2.9,3.08,mat='roof'); FR.slab(s.B,6.4,7.5,7.25,9.95,2.9,3.08,mat='roof')
    s.win(((7.35,1.2),(7.35,3.6)),0.5,1.5,0.85,2.6); s.win(((7.35,7.4),(7.35,9.8)),0.5,1.5,0.85,2.6)
    s.box(6.5,7.6,4.3,6.7,2.95,3.18,mat='trim')  # pedimented entry cap
    s.B.poly(s.T(7.6,4.3),s.T(7.6,6.7),0.5,2.2,[(-.5,3.18),(.5,3.18),(0,3.75)],'trim',0.08)  # entry pediment triangle
    for u,v in ((-5.0,0.0),(-5.0,11.0),(6.5,0.0),(6.5,11.0)):  # alternating quoins
        for i in range(6):
            wdt=0.34 if i%2==0 else 0.24
            s.box(u-wdt,u+wdt,v-wdt,v+wdt,i*0.6,i*0.6+0.52,mat='trim')
    s.steps(F,0.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story + truncated hip/centre gables from sheet/photo; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
