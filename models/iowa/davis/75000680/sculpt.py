#!/usr/bin/env python3
"""Weaver, James B., House, Bloomfield (75000680). Bespoke sculpt from NPS nomination
Text/Photos (see README evidence); no generator, no photo textures.
REASSIGNED within candidates: index top 1a681f13 (ML, 2.3 m from NRHP point, 40 m south) rejected; chosen 9260f536 named 'James B. Weaver House' (OSM+ML, 264.3 m2, L-shaped outline matching inverted-L + ell) despite 31.4 m from NRHP point - name+plan converge. Coordinator must update index GERS/version. footprint_problem none for chosen outline; anchor its ring vertex-mean, unverified.
u east, v north (m from anchor). Anchor = primary footprint ring vertex-mean.
No arguments; writes candidate.gltf beside itself (stage-3 candidate)."""
FOOTPRINTS=[
 {'gersId': '9260f536-69ec-461f-906f-59674ce5ce03', 'version': 2, 'outline': [[-92.4126443, 40.7554017], [-92.4127794, 40.7554033], [-92.4127812, 40.755313], [-92.412614, 40.7553111], [-92.4126144, 40.7552936], [-92.4125169, 40.7552925], [-92.4125144, 40.7554204], [-92.4126439, 40.7554219], [-92.4126443, 40.7554017]]},
]
import sys
from pathlib import Path
REF="75000680"; NAME='Weaver, James B., House'; GERS="9260f536-69ec-461f-906f-59674ce5ce03"
ANG=0; EAVE=7.0; TOTAL=10.6
WALL=[0.58, 0.33, 0.25, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-92.41263856, 40.75535719)
WKB="010300000001000000090000005f58a3c3681a57c0e16bbe00b16044409add49fa6a1a57c02e652a0eb1604440d599d6016b1a57c0309fac18ae604440cbf78c44681a57c02467bc08ae604440f4763a46681a57c06670ef75ad60444007a348ad661a57c00135b56cad6044404348cca2661a57c0995d9c9db160444036d9f5c1681a57c0529731aab16044405f58a3c3681a57c0e16bbe00b1604440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T0,_th=uv_transform(ANG)
def T(u,v): return _T0(u,v)
def _sculptor():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0); return s
def massing(s):
    s.walls(-12.0,2.1,-5.0,5.1,0,EAVE)  # east-west main transverse (west block of outline)
    s.roof_gable(-12.0,2.1,-5.0,5.1,EAVE,TOTAL,axis="u",over=0.4)
    s.walls(2.1,10.45,-7.1,7.05,0,EAVE)  # north-south transverse (east block)
    s.roof_gable(2.1,10.45,-7.1,7.05,EAVE,TOTAL,axis="v",over=0.4)
    s.walls(-4.5,2.1,-7.6,-5.0,0,3.4)  # single-storey rear ell / sitting appendage, south
    s.roof_shed_v(-4.5,2.1,-7.6,-5.0,2.9,3.9,over=0.3)

def openings(s):
    S=((2.1,-5.0),(-12.0,-5.0)); SE=((10.45,-7.1),(2.1,-7.1)); E=((10.45,-7.1),(10.45,7.05)); N=((10.45,7.05),(-12.0,7.05)); W=((-12.0,5.1),(-12.0,-5.0))
    for u in (-9.5,-6.0,-2.5):  # pointed sash pairs, south main
        t=(2.1-u)/14.1; s.win(S,t,1.05,1.0,3.1,"gothic"); s.win(S,t,1.05,4.0,6.1,"gothic")
    s.win(S,(2.1-0.6)/14.1,1.15,0.55,3.15,"door"); s.steps(S,(2.1-0.6)/14.1,w=2.0,top=0.55,n=3)  # principal entrance
    for u in (4.2,7.6): t=(10.45-u)/8.35; s.win(SE,t,1.05,1.0,3.1,"gothic"); s.win(SE,t,1.05,4.0,6.1,"gothic")
    for v in (-3.6,0.2,3.9): t=(v+7.1)/14.15; s.win(E,t,1.05,1.0,3.1,"gothic"); s.win(E,t,1.05,4.0,6.1,"gothic")
    for u in (-8.5,-4.0,5.5,8.8): t=(10.45-u)/22.45; s.win(N,t,1.05,1.0,3.1,"gothic"); s.win(N,t,1.05,4.0,6.1,"gothic")
    for v in (-2.4,2.2): t=(5.1-v)/10.1; s.win(W,t,1.05,1.0,3.1,"gothic"); s.win(W,t,1.05,4.0,6.1,"gothic")
    s.win(W,0.5,0.85,7.6,9.3,"gothic")  # west gable light
    ES=((2.1,-7.6),(-4.5,-7.6))
    for u in (-3.0,-0.2): s.win(ES,(2.1-u)/6.6,1.0,0.9,2.7)  # ell rectangular sash
    s.win(ES,(2.1-1.5)/6.6,1.0,0.35,2.6,"door")

def refinement(s):
    s.band(-12.0,2.1,-5.0,5.1,0,0.65,mat="trim",off=0.09); s.band(2.1,10.45,-7.1,7.05,0,0.65,mat="trim",off=0.09)  # sandstone foundation
    s.band(-12.0,2.1,-5.0,5.1,EAVE-0.35,EAVE,off=0.12); s.band(2.1,10.45,-7.1,7.05,EAVE-0.35,EAVE,off=0.12)  # eaves cornice
    for u,v in ((-10.2,0.0),(-3.5,0.0),(1.2,0.0),(6.3,-5.2),(6.3,5.0)):
        s.chimney(u,v,8.6,11.4,w=0.85)  # five interior corbeled brick chimneys
    s.box(-0.5,1.7,-6.15,-5.0,3.25,3.45,"roof")  # canvas awning over principal entrance (porch removed)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Inverted-L 2-storey brick, cross gables, 1-storey south ell, pointed sash pairs, 5 chimneys.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":3,"status":"held-pending-independent-judge","footprintProblem":"none"}))
