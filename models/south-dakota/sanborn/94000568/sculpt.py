#!/usr/bin/env python3
"""St. Scholastica Rectory (94000568), sanborn County, South Dakota. Nomination Section 7 read + photos viewed 2026-12-31 (NPS cache). 1906 American Foursquare rectory facing east: 2-story white clapboard, hipped roof with front (east) and south hipped dormers, wide boxed eaves, wraparound 1-story hipped porch (front + north side) with round columns/lattice skirting, polygonal bays south (1-story) and north (2-story), 1-over-1 sash, high concrete foundation, brick chimney. SHARED FOOTPRINT: same top candidate b729ba79 as church; L outline read as ML-merged church northern bar + rectory SE block (13.8x8.9m). Rectory modelled only in SE block; split inferred. No Mapillary used. Stage-5 fix round; candidate = stage 5, quality pending re-judge."""
FOOTPRINTS=[
 {'gersId': 'b729ba79-f12c-4278-b777-ce11d01c6230', 'version': 4, 'outline': [[-98.1359608, 43.8960291], [-98.1358145, 43.8960316], [-98.1358119, 43.8959514], [-98.1356404, 43.8959543], [-98.135646, 43.896131], [-98.1359639, 43.8961257], [-98.1359608, 43.8960291]]},
]
import math, sys
from pathlib import Path
REF='94000568'; NAME='St. Scholastica Rectory'
GERS='b729ba79-f12c-4278-b777-ce11d01c6230'
ANG=0; EAVE=6.4; TOTAL=8.9
WALL=[0.97, 0.95, 0.9, 1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.28, 0.25, 0.22, 1]; TEXTURE='clapboard'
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
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(6.0,-5.0)
    # Stage 1 massing in SE block x -0.5..13.3, y -9.5..-0.6
    s.prism([(2.4,-8.9),(10.8,-8.9),(10.8,-1.9),(2.4,-1.9)],0,EAVE,mat="wall")        # main foursquare cube
    s.prism([(7.6,-9.5),(10.4,-9.5),(10.8,-8.9),(7.2,-8.9)],0,3.3,mat="wall")         # S polygonal bay
    s.roof_hip(2.4,10.8,-8.9,-1.9,EAVE,8.7,inset=2.6,over=0.55)
    s.roof_hip(7.2,10.8,-9.55,-8.7,3.3,3.95,inset=0.9,over=0.25)                      # bay flared hip
    s.prism([(10.8,-8.9),(13.2,-8.9),(13.2,-0.7),(10.8,-0.7)],0,0.55,mat="trim")      # porch deck E
    s.prism([(6.9,-1.9),(13.2,-1.9),(13.2,-0.7),(6.9,-0.7)],0,0.55,mat="trim")        # porch deck N wrap, ends at bay
    s.roof_hip(10.6,13.35,-9.05,-0.55,3.35,4.6,inset=1.05,over=0.25)                  # porch hip E, raised
    s.roof_hip(6.7,13.35,-2.05,-0.45,3.35,4.35,inset=0.8,over=0.2)                   # porch hip N wrap (not shed)
    s.prism([(6.9,-1.9),(9.7,-1.9),(10.2,-0.8),(9.7,0.25),(6.9,0.25),(6.4,-0.8)],0,EAVE,mat="wall")  # N 2-story polygonal bay
    s.roof_hip(6.3,10.3,-2.0,0.4,EAVE,7.9,inset=1.2,over=0.3)  # main roof projects over bay
    # Openings/features
    E=((10.8,-8.9),(10.8,-1.9)); S=((10.8,-8.9),(2.4,-8.9)); N=((2.4,-1.9),(6.9,-1.9)); W=((2.4,-1.9),(2.4,-8.9))
    s.win(E,0.82,1.15,0.55,2.85,"door")                                               # entry N side of front
    s.win(E,0.38,1.5,1.0,2.9,"rect")                                                  # large fixed + transom
    for t in (0.3,0.72): s.win(E,t,0.95,3.9,5.9,"rect")
    for t in (0.18,0.42,0.66,0.88): s.win(S,t,0.95,3.9,5.9,"rect")                    # S 2nd four
    for t in (0.25,0.55): s.win(S,t,1.25,1.0,2.9,"rect")                              # S 1st paired
    s.win(((10.4,-9.5),(7.6,-9.5)),0.5,1.4,1.0,2.9,"rect")                            # S bay centre window
    s.win(((10.8,-8.9),(10.4,-9.5)),0.5,0.5,1.1,2.8,"rect"); s.win(((7.6,-9.5),(7.2,-8.9)),0.5,0.5,1.1,2.8,"rect")  # S bay angles
    for t in (0.25,0.55,0.85):
        s.win(N,t,0.95,3.9,5.9,"rect"); s.win(W,t,0.95,3.9,5.9,"rect")
        s.win(W,t,0.95,1.0,2.9,"rect")
    for z0,z1 in ((1.0,2.9),(3.9,5.9)):  # N bay tripartite windows, both stories
        s.win(((6.9,0.25),(9.7,0.25)),0.5,1.7,z0,z1,"rect")
        s.win(((10.2,-0.8),(9.7,0.25)),0.5,0.55,z0,z1,"rect"); s.win(((6.9,0.25),(6.4,-0.8)),0.5,0.55,z0,z1,"rect")
    s.win(((6.4,-0.8),(6.9,-1.9)),0.5,0.85,0.55,2.7,"door")                           # N bay door to porch
    for v in (-8.7,-6.4,-4.1,-1.8): s.column(13.05,v,0.55,3.35,r=0.11,mat="trim")     # porch round columns
    for u in (10.6,12.2): s.column(u,-0.85,0.55,3.35,r=0.11,mat="trim")  # N porch columns E of bay
    s.prism([(9.0,-6.6),(10.85,-6.6),(10.85,-4.2),(9.0,-4.2)],6.35,7.75,mat="wall")    # front hipped dormer body
    s.roof_hip(8.9,11.0,-6.78,-4.02,7.75,8.5,inset=0.9,over=0.15)
    for v in (-6.05,-5.4,-4.75): s.win(((10.85,v-0.3),(10.85,v+0.3)),0.5,0.5,6.6,7.55,"rect")  # band of three
    s.prism([(5.1,-8.95),(7.5,-8.95),(7.5,-7.2),(5.1,-7.2)],6.35,7.75,mat="wall")      # south hipped dormer body
    s.roof_hip(4.92,7.68,-9.1,-7.05,7.75,8.5,inset=0.9,over=0.15)
    for u in (5.65,6.3,6.95): s.win(((u+0.3,-8.95),(u-0.3,-8.95)),0.5,0.5,6.6,7.55,"rect")
    s.chimney(4.2,-5.4,7.4,9.3,w=0.7,mat="accent")
    # Stage 3 refinement: foundation, lattice skirting, belt/frieze, steps, rear shed
    s.band(2.4,10.8,-8.9,-1.9,0,0.9,mat="trim",off=0.05)
    s.band(10.8,13.2,-8.9,-0.7,0,0.55,mat="trim",off=0.04)                            # lattice skirting, light
    s.band(6.9,13.2,-1.9,-0.7,0,0.55,mat="trim",off=0.04)
    for v in [x/2 for x in range(-17,0)]: s.box(13.14,13.24,v-0.04,v+0.04,0.03,0.52,"accent")  # lattice uprights E
    s.rail(((13.15,-8.8),(13.15,-3.3)),0.55,1.45,n=14)                                # porch railing, front
    s.rail(((13.15,-1.15),(13.15,-0.8)),0.55,1.45,n=2)
    s.rail(((10.35,-0.8),(13.15,-0.8)),0.55,1.45,n=8)                                 # porch railing, north wrap
    s.band(2.4,10.8,-8.9,-1.9,3.35,3.55,mat="trim",off=0.06)                          # belt course
    s.band(2.4,10.8,-8.9,-1.9,6.05,6.4,mat="trim",off=0.08)                           # frieze/cornice
    s.steps(((13.2,-8.9),(13.2,-0.7)),0.82,w=1.9,top=0.55,n=4)
    s.prism([(-0.4,-8.6),(2.4,-8.6),(2.4,-5.6),(-0.4,-5.6)],0,2.9,mat="wall")         # rear stair shed
    s.roof_shed_u(-0.4,2.4,-8.6,-5.6,3.3,2.9,over=0.2)
    s.win(((-0.4,-5.6),(-0.4,-8.6)),0.72,1.0,0.4,2.5,"door")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); stage-5 fix round applied; quality pending independent re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,extras={"held":True,"stage":5,"heldReason":'stage-5 fix: porch + dormer roofs hipped, porch railing + light lattice skirting legible, south 1-story and north 2-story polygonal bays emphasised, main block more cube-like; shared/merged footprint split still inferred, quality pending re-judge',"footprintProblem":'merged'}))
