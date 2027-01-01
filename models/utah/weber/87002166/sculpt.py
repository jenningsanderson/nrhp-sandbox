#!/usr/bin/env python3
"""Flowers Apartments (2681 Madison Ave., Ogden).
Evidence: 1923 Flowers: 2.5-story brick, ten units, wood cornice, concrete sills, flat-arched 1/1 double-hung single/in threes, rectangular broadside to Madison, central corridor, corner lot. Photo p.1: east broad facade, raised basement, deep cornice, entrance right.
MATCH: Nearest trace rejected by address latitude: 2681 interpolation matches southern 268 m2/18x19 m trace (h5.65) centroid, broadside to Madison; score 28.7 assumptive, identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002166"; NAME='Flowers Apartments'; GERS="d7d8f8b9-7f93-4421-b865-e65da7847323"
ANG=0; EAVE=9.4; TOTAL=10.9
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.96261213,41.21666128)
FOOTPRINTS=[
 {'gersId': 'd7d8f8b9-7f93-4421-b865-e65da7847323', 'version': 2, 'outline': [[-111.9624723, 41.2165587], [-111.9624671, 41.2167193], [-111.9626478, 41.2167226], [-111.9626487, 41.2166946], [-111.9626625, 41.2166949], [-111.9626628, 41.2166845], [-111.9626476, 41.2166843], [-111.9626488, 41.2166306], [-111.9626516, 41.216562], [-111.9624723, 41.2165587]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a00000094f36a2599fd5bc007150b32b89b4440767e9b0f99fd5bc0bdf44075bd9b44403fa484059cfd5bc0eca6ef90bd9b44405d024b099cfd5bc0221c0ea6bc9b44407aa52c439cfd5bc0e15a92a8bc9b4440dac46e449cfd5bc06a865451bc9b4440aae4ad049cfd5bc04007a74fbc9b44402762b6099cfd5bc00c282f8dba9b44404bdc74159cfd5bc037c7b94db89b444094f36a2599fd5bc007150b32b89b4440",-111.96261213,41.21666128)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def rows(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def block(s,u0,u1,v0,v1,h,mat="wall"):
    s.walls(u0,u1,v0,v1,0,h,mat=mat)
    s.box(u0,u1,v0,v1,h-0.28,h,mat="roof")  # flat roof, flat
def massing(s):
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,9.4)
def openings(s):
     rows(s,((U1-0.7,V0+1.6),(U1-0.7,V1-1.6)),5,1.5,1.6,3.5)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,1.6,3.4000000000000004)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),4,1.15,1.6,3.4000000000000004)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),3,1.15,1.6,3.4000000000000004)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),3,1.15,1.6,3.4000000000000004)
     rows(s,((U1-0.7,V0+1.6),(U1-0.7,V1-1.6)),5,1.5,4.9,6.800000000000001)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,4.9,6.7)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),4,1.15,4.9,6.7)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),3,1.15,4.9,6.7)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),3,1.15,4.9,6.7)
     s.win(((U1-0.7,V0+1.6),(U1-0.7,V1-1.6)),0.16,1.7,0.25,3.1,'door')  # entrance right/south (stage 5)
     s.box(min(U1-0.7,U1-0.7+1*1.7),max(U1-0.7,U1-0.7+1*1.7),CV-1.8,CV+1.8,3.25,3.5,mat='roof')
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,9.4,9.950000000000001,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,8.85,9.4,mat='trim',off=0.13)
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,9.0,10.9,w=0.75)  # seated on flat roof
def stage5(s):
    # Flowers: two main floors over raised basement (third row removed above)
    rows(s,((U1-0.7,V0+2.0),(U1-0.7,V1-2.0)),6,0.95,0.45,1.35)  # raised-basement windows, east
    rows(s,((U0+2.0,V1-0.7),(U1-2.0,V1-0.7)),4,0.95,0.45,1.35)
    rows(s,((U1-2.0,V0+0.7),(U0+2.0,V0+0.7)),4,0.95,0.45,1.35)
    s.band(U0+0.55,U1-0.55,V0+0.55,V1-0.55,1.42,1.72,mat='trim',off=0.10)  # basement cap / water table
    for b in (1.6,4.9):  # concrete sills, east main floors
        s.seg((U1-0.62,V0+1.3),(U1-0.62,V1-1.3),b-0.24,b,mat='trim',off=0.09)
        s.seg((U1-0.62,V0+1.3),(U1-0.62,V1-1.3),b+1.9,b+2.12,mat='trim',off=0.09)
    s.box(U0-0.25,U1+0.45,V0-0.25,V1+0.25,9.4,10.05,mat='roof')  # deep wood cornice
    for i in range(9):
        v=V0+1.6+i*(Dp-3.2)/8; s.box(U1-0.35,U1+0.35,v-0.16,v+0.16,8.75,9.45,mat='trim')
    s.box(U1-0.7,U1+1.15,V0+2.2,V0+6.0,3.45,3.72,mat='roof')  # entrance canopy, right/south
    for v in (V0+2.55,V0+5.65): s.column(U1+0.9,v,0,3.45,r=0.12)
    s.steps(((U1-0.35,V0+2.9),(U1-0.35,V0+5.3)),0.5,w=2.2,top=0.5,n=3)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 9.4, cornice 9.950000000000001, chimney 10.9; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
