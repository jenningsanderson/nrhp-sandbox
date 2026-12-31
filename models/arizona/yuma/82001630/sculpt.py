#!/usr/bin/env python3
"""Dressing Apartments (82001630), 146 1st Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, east facades). 1915-17 Dressing Apartments: six separate one-story frame/stucco buildings, rectangular plan average 40x15 ft, symmetrical massing, gabled roofs wood/asphalt shingles, triangular ventilators at gable heads, exposed rafters at overhangs, entry offset in recessed front wall plane flanked by window, recessed porch defined by three columns under gable end, flat trim.
MATCH: Score 38.5, dist 1.5 m, area 86.8 m2, footprint 15.2x5.8 m vs documented unit 12.2x4.6 m; complex of six identical units, nearest unit modelled only, other five not modelled. Identity probable for modelled unit, complex flagged.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -7.6..7.6, v -2.9..2.9 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001630"; NAME="Dressing Apartments"; GERS="6cc87c6f-bee3-402b-866b-eeef0152c7a8"
ANG=0; EAVE=2.9; TOTAL=4.6
U0=-7.6; U1=7.6; V0=-2.9; V1=2.9; CU=0.0; CV=0.0
WALL=[0.87, 0.82, 0.73, 1]; ROOF=[0.43, 0.38, 0.34, 1]; ACCENT=[0.27, 0.29, 0.31, 1]; TEXTURE="stucco"
ANCHOR=(-114.62109763,32.72441570)
FOOTPRINTS=[
 {'gersId': '6cc87c6f-bee3-402b-866b-eeef0152c7a8', 'version': 2, 'outline': [[-114.6210166, 32.7244419], [-114.621179, 32.7244411], [-114.6211787, 32.7243895], [-114.6210162, 32.7243903], [-114.6210166, 32.7244419]]},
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
PTS=footprint_from_wkb("010300000001000000050000007bd168bcbea75cc0122d1e83ba5c4040917d9065c1a75cc06b30687cba5c4040325e4e64c1a75cc06c088ecbb85c40405152bbbabea75cc0130544d2b85c40407bd168bcbea75cc0122d1e83ba5c4040",-114.62109763,32.72441570)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=((5.9,-2.9),(5.9,2.9))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-7.6,5.9,-2.9,2.9,0,2.9)
    FR.gable(s.B,-7.6,7.6,-2.9,2.9,2.9,4.6,axis='u',over=0.4)
    # Stage 2: openings/features
    s.win(F,0.62,1.0,0.15,2.5,'door')  # offset recessed entry
    s.win(F,0.25,1.05,0.9,2.45)
    s.B.poly(s.T(7.6,-1.0),s.T(7.6,1.0),0.5,1.15,[(-.5,3.3),(.5,3.3),(0,4.15)],'trim',0.1)  # triangular gable ventilator
    s.B.poly(s.T(7.6,-1.0),s.T(7.6,1.0),0.5,0.9,[(-.5,3.38),(.5,3.38),(0,4.02)],'accent',0.13)
    for t in (0.25,0.55,0.85):
        s.win(N,t,0.95,0.9,2.45); s.win(S,t,0.95,0.9,2.45)
    s.win(W,0.5,0.95,0.15,2.5,'door')
    # Stage 3: materials/refinement
    s.box(5.9,7.6,-3.0,3.0,0,0.22,mat='trim')  # recessed porch deck
    for v in (-2.45,0.0,2.45):
        s.column(7.35,v,0.22,2.9,0.1)  # three porch columns under gable
    FR.slab(s.B,5.9,7.6,-2.9,2.9,2.7,2.9,mat='trim')  # recessed porch ceiling under gable
    s.win(F,0.82,0.55,0.9,2.45)  # entry sidelight in recessed plane
    s.brackets(((-7.6,2.9),(5.9,2.9)),2.72,n=10); s.brackets(((5.9,-2.9),(-7.6,-2.9)),2.72,n=10)  # exposed rafters
    s.band(-7.6,5.9,-2.9,2.9,2.68,2.9,mat='trim',off=0.05)
    s.steps(((7.6,-2.9),(7.6,2.9)),0.62,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story + gable from sheet/photo; Overture height 3.4 m below ridge, not used for total.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
