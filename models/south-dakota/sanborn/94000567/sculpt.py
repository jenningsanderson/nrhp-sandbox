#!/usr/bin/env python3
"""St. Scholastica Catholic Church (94000567), sanborn County, South Dakota. Nomination Section 7 read + photos viewed 2026-12-31 (NPS cache). 1900 Late Gothic Revival cruciform white clapboard church facing east on Fourth St: central square entry tower rising above ridge, broached hexagonal spire with triangular dormers, gothic-arch stained-glass tower/transept windows, 3 nave windows per side, lower transept and apse gables, sacristy north rear, high concrete foundation, brick apse chimney. SHARED FOOTPRINT: top candidate b729ba79 is also rectory top candidate; outline is L-shaped (northern bar 25.5x10.7m + south-east block 13.8x8.9m) read as ML-merged church (north bar, E-W nave) + rectory (SE block). Church modelled only in northern bar; split inferred, not surveyed. No Mapillary used. Stage-5 fix round; candidate = stage 5, quality pending re-judge."""
FOOTPRINTS=[
 {'gersId': 'b729ba79-f12c-4278-b777-ce11d01c6230', 'version': 4, 'outline': [[-98.1359608, 43.8960291], [-98.1358145, 43.8960316], [-98.1358119, 43.8959514], [-98.1356404, 43.8959543], [-98.135646, 43.896131], [-98.1359639, 43.8961257], [-98.1359608, 43.8960291]]},
]
import math, sys
from pathlib import Path
REF='94000567'; NAME='St. Scholastica Catholic Church'
GERS='b729ba79-f12c-4278-b777-ce11d01c6230'
ANG=0; EAVE=4.2; TOTAL=16.0
WALL=[0.98, 0.97, 0.94, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE='clapboard'  # white clapboard, whitened stage 5
ANCHOR=(-98.13580624999999, 43.896037183333334)
WKB='010300000001000000070000006f62ed94b38858c0d561e014b1f24540a5f44c2fb18858c05e17d929b1f24540163a6524b18858c018e71489aef245400c811255ae8858c0f49a68a1aef2454053758f6cae8858c044f7ac6bb4f24540f1fbeda1b38858c0744d373fb4f245406f62ed94b38858c0d561e014b1f24540'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,5.0)
    # Stage 1 massing: nave E-W in northern bar, transept toward rear (west), apse, east tower
    s.prism([(-9.5,1.6),(10.0,1.6),(10.0,8.6),(-9.5,8.6)],0,EAVE,mat="wall")          # nave
    s.prism([(-8.8,-1.1),(-3.2,-1.1),(-3.2,10.7),(-8.8,10.7)],0,EAVE,mat="wall")      # transept, strong projection
    s.prism([(-12.4,3.1),(-9.5,3.1),(-9.5,7.1),(-12.4,7.1)],0,3.8,mat="wall")         # apse
    s.prism([(9.6,3.2),(13.0,3.2),(13.0,7.4),(9.6,7.4)],0,10.4,mat="wall")            # tower
    s.prism([(-12.2,7.1),(-8.8,7.1),(-8.8,9.7),(-12.2,9.7)],0,3.2,mat="wall")         # sacristy N rear
    s.roof_gable(-9.5,10.0,1.6,8.6,EAVE,7.3,axis="u",over=0.45)
    s.roof_gable(-8.8,-3.2,-1.1,10.7,EAVE,6.9,axis="v",over=0.4)
    s.roof_gable(-12.4,-9.5,3.1,7.1,3.8,5.9,axis="u",over=0.35)
    s.roof_shed_v(-12.2,-8.8,7.1,9.7,3.9,3.2,over=0.3)
    s.pyramid(11.3,5.3,1.95,2.35,10.4,11.3,mat="roof")                                # broach transition
    s.cyl(11.3,5.3,1.52,11.2,11.75,mat="roof",seg=6)                                  # hexagonal spire drum
    s.cone(11.3,5.3,1.52,11.7,TOTAL,mat="roof",seg=6)                                 # broached hexagonal spire
    # Stage 2 openings/features
    S=((10.0,1.6),(-3.2,1.6)); N=((-3.2,8.6),(10.0,8.6))  # nave, forward of transept
    for t in (0.22,0.5,0.78):
        s.win(S,t,0.95,1.7,4.0,"gothic"); s.win(N,t,0.95,1.7,4.0,"gothic")            # nave 3/side
    for seg in (((-3.2,-1.1),(-8.8,-1.1)),((-8.8,10.7),(-3.2,10.7))):                # tripartite transept windows
        s.win(seg,0.5,1.55,1.45,4.35,"gothic")                                        # centre light
        s.win(seg,0.24,0.62,1.7,3.9,"gothic"); s.win(seg,0.76,0.62,1.7,3.9,"gothic")  # side lights
    s.win(((13.0,3.2),(13.0,7.4)),0.5,1.25,0.9,3.1,"door")                            # east entry
    s.win(((13.0,3.2),(13.0,7.4)),0.5,1.5,5.2,8.6,"gothic")                          # tower stained glass
    for seg in (((13.0,3.2),(13.0,7.4)),((9.6,7.4),(9.6,3.2)),((9.6,7.4),(13.0,7.4)),((13.0,3.2),(9.6,3.2))):
        s.win(seg,0.5,1.05,9.0,10.25,"gothic")                                         # belfry 4 sides
    s.win(((10.0,1.6),(13.0,1.6)),0.5,0.9,1.7,3.9,"gothic")                           # S of tower
    s.win(((-12.4,7.1),(-12.4,3.1)),0.28,0.7,1.8,3.6,"gothic")
    s.win(((-12.4,7.1),(-12.4,3.1)),0.72,0.7,1.8,3.6,"gothic")                        # apse pair
    s.win(((-12.2,9.7),(-8.8,9.7)),0.5,0.8,1.6,3.0,"gothic")                          # sacristy window
    s.win(((-8.8,9.7),(-8.8,7.1)),0.5,0.95,0.4,2.6,"door")                            # sacristy entry
    s.chimney(-12.0,5.1,3.8,6.6,w=0.65,mat="accent")                                   # brick apse chimney
    # Stage 3 materials/refinement: foundation, belt cornices, steps, lean-to, dormers
    s.band(-9.5,10.0,1.6,8.6,0,0.95,mat="trim",off=0.05)
    s.band(-8.8,-3.2,-1.1,10.7,0,0.95,mat="trim",off=0.05)
    s.band(9.6,13.0,3.2,7.4,4.75,5.0,mat="trim",off=0.09)                             # tower belt cornice
    s.band(9.6,13.0,3.2,7.4,8.75,9.0,mat="trim",off=0.09)
    s.band(9.6,13.0,3.2,7.4,10.15,10.45,mat="trim",off=0.1)
    s.steps(((13.0,3.2),(13.0,7.4)),0.5,w=1.8,top=0.9,n=5)
    s.prism([(10.0,7.4),(12.6,7.4),(12.6,8.6),(10.0,8.6)],0,2.4,mat="wall")           # basement lean-to N of tower
    s.roof_shed_v(10.0,12.6,7.4,8.6,2.9,2.4,over=0.2)
    for u,v in ((11.3,3.9),(11.3,6.7),(9.95,5.3),(12.65,5.3)):
        s.box(u-0.27,u+0.27,v-0.27,v+0.27,11.75,12.45,"trim")                         # spire dormer body
        s.pyramid(u,v,0.4,0.4,12.45,13.1,mat="roof")                                  # triangular dormer cap
    s.box(11.22,11.38,5.22,5.38,TOTAL-0.1,TOTAL+0.55,"accent")                         # cross finial stem
    s.box(11.02,11.58,5.24,5.36,TOTAL+0.28,TOTAL+0.42,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); stage-5 fix round applied; quality pending independent re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,extras={"held":True,"stage":5,"heldReason":'stage-5 fix: transept projection strengthened, large tripartite transept windows (3 nave windows forward of transept), white clapboard whitened, broached hexagonal spire + triangular dormers refined; shared/merged footprint split still inferred not surveyed, quality pending re-judge',"footprintProblem":'merged'}))
