#!/usr/bin/env python3
"""Mayhew, Carmelita, House (82001644), 660 1st Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front facade from east). 1909 one-story adobe cottage, asymmetrical massing irregular plan about 35x40 ft, broad ridge roof main body, smaller gable roof over extension on front facade, small rectangular ventilators each gable, double-hung windows, main entry in recess beside central front room bay, front gable wall multi-paned diamond-shaped glass window, heavy vegetation obscures elevations in photo.
MATCH: Nearest candidate 15.9 m, score 24.1, area 110.5 m2, footprint 13.4x9.9 m vs documented 12.2x10.7 m: good dimension convergence, west side of 1st Ave front east. Assumptive nearest, identity held.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -6.7..6.7, v -4.0..5.9 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001644"; NAME="Mayhew, Carmelita, House"; GERS="117ea0c7-cace-4cc7-96c7-cbdf970287b2"
ANG=0; EAVE=3.3; TOTAL=5.4
U0=-6.7; U1=6.7; V0=-4.0; V1=5.9; CU=0.0; CV=0.95
WALL=[0.89, 0.85, 0.77, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.27, 0.29, 0.31, 1]; TEXTURE="stucco"
ANCHOR=(-114.62117141,32.71497373)
FOOTPRINTS=[
 {'gersId': '117ea0c7-cace-4cc7-96c7-cbdf970287b2', 'version': 2, 'outline': [[-114.6211422, 32.7150268], [-114.6212429, 32.7150256], [-114.6212416, 32.7149481], [-114.6212227, 32.7149483], [-114.6212225, 32.7149372], [-114.6211502, 32.7149381], [-114.6211505, 32.7149527], [-114.6210994, 32.7149534], [-114.6211002, 32.7150038], [-114.6211419, 32.7150033], [-114.6211422, 32.7150268]]},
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
PTS=footprint_from_wkb("0103000000010000000b00000097ca36cbc0a75cc0bbe188ff855b4040d2979471c2a75cc0c1e677f5855b40408bba206cc2a75cc02eeb596b835b40401a02db1cc2a75cc0586a076d835b40408542041cc2a75cc0cf58ea0f835b4040d9b9c4ecc0a75cc00a157717835b404038d906eec0a75cc0ec57f091835b40402da4b217c0a75cc0fe94cf97835b404080a20d1bc0a75cc003c2983e855b404038abf4c9c0a75cc01b04673a855b404097ca36cbc0a75cc0bbe188ff855b4040",-114.62117141,32.71497373)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=E
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    s.walls(-6.7,4.6,-4.0,5.9,0,3.3)
    FR.gable(s.B,-6.7,4.6,-4.0,5.9,3.3,5.4,axis='u',over=0.45)
    s.walls(4.6,6.7,-1.2,3.2,0,3.1)  # front room bay extension
    FR.gable(s.B,4.6,6.7,-1.2,3.2,3.1,4.7,axis='u',over=0.35)
    # Stage 2: openings/features
    s.B.poly(s.T(6.7,-1.2),s.T(6.7,3.2),0.5,1.6,[(-.5,1.78),(0,2.78),(.5,1.78),(0,0.78)],'trim',0.1)  # diamond-paned front gable window
    s.B.poly(s.T(6.7,-1.2),s.T(6.7,3.2),0.5,1.35,[(-.5,1.78),(0,2.62),(.5,1.78),(0,0.94)],'accent',0.14)
    s.B.poly(s.T(6.7,-1.2),s.T(6.7,3.2),0.5,0.07,[(-.5,0.94),(.5,0.94),(.5,2.62),(-.5,2.62)],'trim',0.17)
    s.win(F,0.5,0.55,3.65,4.25)  # gable ventilator
    s.win(((4.6,-4.0),(4.6,-1.2)),0.5,1.0,0.15,2.6,'door')  # entry in recess beside bay
    for t in (0.25,0.6,0.88):
        s.win(((-6.7,5.9),(4.6,5.9)),t,0.95,0.9,2.6); s.win(((4.6,-4.0),(-6.7,-4.0)),t,0.95,0.9,2.6)
    s.win(W,0.5,0.6,3.8,4.5)
    # Stage 3: materials/refinement
    s.band(-6.7,4.6,-4.0,5.9,3.08,3.3,mat='trim',off=0.05)
    # Stage 5: recessed entry kept open (invented porch columns/roof removed)
    FR.slab(s.B,4.6,6.7,-4.0,-1.2,0,0.24,mat='trim')
    s.win(((4.6,-4.0),(4.6,-1.2)),0.78,0.5,0.7,2.45)  # entry sidelight in recess
    s.steps(((4.6,-4.0),(4.6,-1.2)),0.5,w=1.6,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story + broad ridge/front gable from sheet/photo; Overture height 4.1 m below ridge.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
