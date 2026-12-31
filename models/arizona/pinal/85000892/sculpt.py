#!/usr/bin/env python3
"""Saint Anthony's Church and Rectory (85000892), 215 N. Picacho, Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo viewed: small Spanish Colonial Revival stucco-over-adobe church, gabled roof, bell tower with small cross at north corner of front facade rising slightly above roof, rear gabled addition + smaller addition, central arched wood door in tiled recess, small circular stained-glass window in gable above, tower four arched openings in diamond pattern with curvilinear termination, ground niche statue, north facade five arched openings, stuccoed adobe rectory south conforming in detail.
MATCH: Point-in-footprint score 90.0, area 385.6m2 L-shaped 30.4x17.3m, margin 66.3; footprint contains church+rectory+rear additions, modelled as distinct masses inside outline.
Frame: u at -35.9deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000892"; NAME="Saint Anthony's Church and Rectory"; GERS="269bae84-e4c0-4313-80b6-49b477b81993"
ANG=-35.9; EAVE=4.6; TOTAL=7.4
WALL=[0.95, 0.9, 0.8, 1]; ROOF=[0.55, 0.3, 0.2, 1]; ACCENT=[0.22, 0.18, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-111.75260433,32.87571407); CENTER=(6, -4)
FOOTPRINTS=[
 {'gersId': '269bae84-e4c0-4313-80b6-49b477b81993', 'version': 2, 'outline': [[-111.7525973, 32.8757969], [-111.752665, 32.8758384], [-111.7527744, 32.8757125], [-111.7525119, 32.8755516], [-111.7524413, 32.8756328], [-111.7526361, 32.8757522], [-111.7525973, 32.8757969]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("01030000000100000007000000b5a3dd8d2af05bc016b8e11c1a70404001f6d1a92bf05bc05d4a02791b7040400751ad742df05bc06519e258177040407416ac2729f05bc0f1fa27131270404039ea8dff27f05bc007a74fbc147040407fd29a302bf05bc03533e9a518704040b5a3dd8d2af05bc016b8e11c1a704040",-111.75260433,32.87571407)
T,_th=uv_transform(ANG)
F=((17.6,-9.5),(17.6,1.7)); Bk=((-12.8,1.7),(-12.8,-9.5)); Lf=((-12.8,-9.5),(17.6,-9.5)); Rt=((17.6,1.7),(-12.8,1.7))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: massing (u=SE depth, v=NE; front SE at u+, tower north/v+ corner)
    s.walls(0.0,17.6,-9.5,1.7,0,4.6)  # church nave
    s.roof_gable(0.0,17.6,-9.5,1.7,4.6,7.0,axis='u',over=0.35)
    s.walls(14.1,17.8,-1.3,2.0,0,8.1)  # bell tower enlarged, north front corner, rising above nave ridge
    for i in range(7):  # curvilinear tower termination: curved cap segments front+north
        a=14.1+3.7*i/7; b=14.1+3.7*(i+1)/7; h=8.1+0.45*math.cos(((a+b)/2-15.95)/1.85*math.pi/2)**2
        s.box(a,b,1.82,2.08,8.1,h,mat='wall'); s.box(17.62,17.88,-1.3+3.3*i/7,-1.3+3.3*(i+1)/7,8.1,h,mat='wall')
    s.pyramid(15.95,0.35,1.95,1.75,8.35,9.15)
    s.walls(-12.8,-4.0,-9.5,1.7,0,3.6)  # rectory / rear mass south-west in footprint
    s.roof_gable(-12.8,-4.0,-9.5,1.7,3.6,4.9,axis='u',over=0.18)  # rectory gable clipped clear of nave
    s.walls(-12.8,-4.8,1.7,7.8,0,3.2)  # rear gabled addition
    s.roof_gable(-12.8,-4.8,1.7,7.8,3.2,4.6,axis='u',over=0.25)
    s.walls(-4.8,0.0,-6.0,1.7,0,3.0)  # smaller linking addition
    s.roof_gable(-4.8,0.0,-6.0,1.7,3.0,4.0,axis='u',over=0.2)
    # Stage 2: openings
    s.win(F,0.42,1.7,0.15,3.3,'arch')  # central arched door
    s.win(F,0.42,0.95,4.95,5.9,'disc')  # circular stained-glass gable window
    for t in (0.12,0.31,0.50,0.69,0.88):
        s.win(((17.6,1.7),(0.0,1.7)),t,1.05,1.5,3.7,'arch')  # five north arches on NAVE wall only
    for t in (0.25,0.5,0.75):
        s.win(Lf,t,1.0,1.4,3.4,'arch')
    for seg in (((14.1,2.0),(17.8,2.0)),((17.8,-1.3),(17.8,2.0)),((14.1,-1.3),(14.1,2.0)),((17.8,-1.3),(14.1,-1.3))):
        s.win(seg,0.5,1.0,5.6,7.7,'arch'); s.win(seg,0.5,0.42,4.75,5.2,'disc')  # four tower arches, diamond-pattern read
    s.win(((14.1,2.0),(17.8,2.0)),0.5,0.75,0.7,2.3,'arch')  # ground niche statue recess
    for t in (0.3,0.65):
        s.win(Bk,t,1.0,1.1,2.6)
    s.win(Bk,0.5,1.05,0.15,2.5,'door')
    # Stage 3: cross, tiled recess, bands
    for v0,v1 in ((-6.15,-5.55),(-2.85,-2.25)): s.box(17.55,17.82,v0,v1,0,3.65,mat='roof')  # tiled recess jambs, door clear
    s.box(17.55,17.82,-6.15,-2.25,3.45,3.7,mat='roof')  # tiled recess head
    s.column(15.95,0.35,9.1,10.25,0.06,mat='trim')
    s.box(15.58,16.32,0.28,0.42,9.72,9.86,mat='trim')  # cross arm, legible
    s.band(0.0,17.6,-9.5,1.7,4.35,4.6,mat='trim',off=0.05)
    s.steps(F,0.42,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
