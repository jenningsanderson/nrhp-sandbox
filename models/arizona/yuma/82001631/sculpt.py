#!/usr/bin/env python3
"""Double Roof House (82001631), 553 4th Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front and side from northwest). c.1911 one-story symmetrical frame cottage, rectangular plan 25 ft wide x 50 ft deep, double roof gabled ridge perpendicular to street: vented air space between lower weather roof and upper board-and-batten roof, crossed lattice tying upper/lower roofs, shed-roof porch across front on four turned posts, central entry flanked by rectangular windows, shingled exterior walls.
MATCH: Score 39.7, dist 0.3 m, area 156.8 m2, footprint 17.4x9.9 m vs documented 15.2x7.6 m incl. porch; dimension/orientation convergence good, east side of 4th Ave front west. Identity probable.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -10.7..6.5, v -5.0..4.6 m about anchor, front west. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001631"; NAME="Double Roof House"; GERS="066ed1be-2a64-4b6b-b268-02aa6819f3b6"
ANG=0; EAVE=3.0; TOTAL=6.0
U0=-10.7; U1=6.5; V0=-5.0; V1=4.6; CU=-2.1; CV=-0.2
WALL=[0.54, 0.44, 0.35, 1]; ROOF=[0.48, 0.44, 0.4, 1]; ACCENT=[0.28, 0.29, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-114.62422817,32.71694773)
FOOTPRINTS=[
 {'gersId': '066ed1be-2a64-4b6b-b268-02aa6819f3b6', 'version': 4, 'outline': [[-114.6241834, 32.7169907], [-114.624344, 32.716988], [-114.6243419, 32.7169007], [-114.6241581, 32.7169038], [-114.6241592, 32.7169518], [-114.6241824, 32.7169514], [-114.6241834, 32.7169907]]},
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
PTS=footprint_from_wkb("01030000000100000007000000316dee9ef2a75cc0a004ec59c65b40400b5d8940f5a75cc0eecf4543c65b40407181ba37f5a75cc0607df266c35b404025c2d034f2a75cc066b0f380c35b4040d7df6d39f2a75cc077e79a13c55b404048afbc9af2a75cc024e93f10c55b4040316dee9ef2a75cc0a004ec59c65b4040",-114.62422817,32.71694773)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=((-8.7,4.2),(-8.7,-4.6))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-8.7,6.5,-4.6,4.2,0,3.0)
    FR.gable(s.B,-8.7,6.5,-4.6,4.2,3.0,4.25,axis='u',over=0.4)  # lower weather roof
    FR.gable(s.B,-8.2,6.0,-3.9,3.5,4.9,6.1,axis='u',over=0.35)  # upper board-and-batten double roof, clear air space below
    # Stage 2: openings/features
    s.win(F,0.5,1.05,0.15,2.6,'door')
    s.win(F,0.18,1.15,0.85,2.6); s.win(F,0.82,1.15,0.85,2.6)
    for t in (0.25,0.55,0.85):
        s.win(N,t,0.95,0.9,2.55); s.win(S,t,0.95,0.9,2.55)
    s.win(E,0.5,0.95,0.15,2.55,'door')
    # Stage 3: materials/refinement
    # Stage 5: crossed lattice ties filling the vented air space, both eaves
    for i in range(9):
        u=-7.8+i*1.55
        for vv in (-4.02,3.62):
            s.B.poly(s.T(u,vv),s.T(u+1.55,vv),0.5,1.55,[(-.5,4.18),(.5,4.88),(.42,4.88),(-.5,4.3)],'trim',0.06)
            s.B.poly(s.T(u,vv),s.T(u+1.55,vv),0.5,1.55,[(-.5,4.88),(.5,4.18),(.5,4.3),(-.42,4.88)],'trim',0.06)
    s.box(-10.7,-8.7,-4.8,4.4,0,0.25,mat='trim')  # front porch deck
    for v in (-4.1,-1.4,1.3,3.9):
        s.column(-10.45,v,0.25,2.75,0.1)  # four turned posts
    s.roof_shed_u(-10.85,-8.5,-4.85,4.45,2.75,3.25,over=0.1)
    s.band(-8.7,6.5,-4.6,4.2,2.8,3.0,mat='trim',off=0.05)
    s.steps(((-10.7,4.4),(-10.7,-4.8)),0.5,w=1.8,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story + double roof from sheet/photo; Overture height 4.7 m between lower/upper roofs, total estimated to upper ridge.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
