#!/usr/bin/env python3
"""Wilder House (78003259), 346 S. Montezuma, Prescott.
Evidence: 1891 Queen Anne 2-story frame, 30x44ft, asymmetrical massing off rectangular core, California redwood, rectangular bay windows, shingled surfaces, oriel windows, half-timbering, stained-glass transoms. Front photo viewed.
MATCH: nearest 401m2/25.4m rejected vs 30x44ft (123m2); chosen 124.6m2 at 28.3m by exact size convergence, score11.7. identity_held: size-fit candidate at 28.3m; merged nearest rejected, neighbour risk flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="78003259"; NAME="Wilder House"; GERS="1378a49c-eb89-423a-a561-052f89c0853c"
ANG=0; EAVE=5.8; TOTAL=8.8
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-112.46993946,34.53700222)
FOOTPRINTS=[{'gersId': '1378a49c-eb89-423a-a561-052f89c0853c', 'version': 2, 'outline': [[-112.4698879, 34.5370403], [-112.4700158, 34.5370412], [-112.4700168, 34.5369451], [-112.4698889, 34.5369442], [-112.4698879, 34.5370403]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000050d2b2a4121e5cc028918ebcbd4441409c6626bd141e5cc0634d1bc4bd444140842458c1141e5cc0ac1ff69dba4441403890e4a8121e5cc071636996ba44414050d2b2a4121e5cc028918ebcbd444140",-112.46993946,34.53700222)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 5 fix: defining Queen Anne features legible - deep glazed rectangular
    # bay, oriel over entry, half-timber gable/upper panels, stained-glass transoms.
    s.walls(-7.0,2.0,-6.4,4.2,0,EAVE); s.roof_gable(-7.0,2.0,-6.4,4.2,EAVE,8.8,axis='u',over=0.35)
    s.walls(2.0,4.7,-4.0,4.2,0,EAVE); s.roof_gable(2.0,4.7,-4.0,4.2,EAVE,8.2,axis='v',over=0.35)
    # rectangular bay, deeper and wider, glazed on three faces
    s.walls(4.7,6.0,-3.8,-0.2,0,5.2); s.roof_hip(4.7,6.0,-3.8,-0.2,5.2,6.1,inset=0.45,over=0.2)
    s.box(4.7,6.05,-3.85,-0.15,3.35,3.6,mat='accent')
    # entry porch north of bay
    s.box(4.7,6.2,0.5,2.5,0,0.35,mat='trim'); s.roof_gable(4.7,6.2,0.5,2.5,3.2,4.1,axis='u',over=0.2)
    for v in (0.7,2.3): s.column(6.0,v,0.35,3.2,0.12)
    # oriel window above entry porch, on brackets
    s.walls(4.7,5.65,0.75,2.45,3.9,5.65,sides="NES")
    s.roof_hip(4.7,5.65,0.75,2.45,5.65,6.35,inset=0.4,over=0.18)
    for v in (0.95,1.6,2.25): s.box(4.85,5.45,v-0.11,v+0.11,3.45,3.92,mat='accent')
    E=((4.7,-4.0),(4.7,4.2)); B=((6.0,-3.8),(6.0,-0.2)); N=((-7.0,4.2),(4.7,4.2)); S=((2.0,-6.4),(-7.0,-6.4)); W=((-7.0,4.2),(-7.0,-6.4))
    BN=((4.7,-0.2),(6.0,-0.2)); BS=((6.0,-3.8),(4.7,-3.8)); O=((5.65,0.75),(5.65,2.45))
    W_(E,0.68,1.2,0.35,2.8,'door'); W_(E,0.92,0.9,1.0,2.9); W_(E,0.92,0.85,3.9,5.4)
    for t in (0.28,0.72):
        W_(B,t,1.0,0.95,2.95); W_(B,t,1.0,3.7,5.0)
        s.box(5.98,6.14,-3.8+3.6*t-0.55,-3.8+3.6*t+0.55,2.98,3.32,mat='accent')
        s.box(5.98,6.14,-3.8+3.6*t-0.55,-3.8+3.6*t+0.55,5.02,5.2,mat='accent')
    for seg in (BN,BS):
        W_(seg,0.55,0.8,0.95,2.95); W_(seg,0.55,0.8,3.7,5.0)
    for t in (0.3,0.7): W_(O,t,0.65,4.15,5.45)
    s.box(5.63,5.79,0.85,2.35,5.45,5.65,mat='accent')
    for t in (0.2,0.45,0.72,0.9): W_(N,t,0.9,1.0,2.9); W_(N,t,0.85,3.9,5.4)
    for t in (0.25,0.6,0.88): W_(S,t,0.9,1.0,2.9); W_(W,t,0.9,1.0,2.9)
    W_(S,0.6,1.1,3.9,5.4)
    # stained-glass transom over entry door
    s.box(4.68,4.86,0.95,2.05,2.85,3.18,mat='accent')
    # half-timbering: east gable + upper east wall panels
    s.box(4.68,4.88,-3.9,4.1,5.8,6.05,mat='accent')
    for v in (-3.4,-2.0,-0.6,0.8,2.2,3.6): s.box(4.68,4.88,v-0.13,v+0.13,6.05,7.55,mat='accent')
    for i in range(3):
        s.box(4.68,4.88,-1.2+i*0.45,-0.85+i*0.45,7.0+i*0.28,7.28+i*0.28,mat='accent')
        s.box(4.68,4.88,1.05-i*0.45,1.4-i*0.45,7.0+i*0.28,7.28+i*0.28,mat='accent')
    for v in (-3.9,3.9): s.box(4.68,4.88,v-0.14,v+0.14,3.6,5.8,mat='accent')
    s.band(-7.0,2.0,-6.4,4.2,3.5,3.72,mat='trim',off=0.07); s.band(2.0,4.7,-4.0,4.2,3.5,3.72,mat='trim',off=0.07)
    s.band(-7.0,2.0,-6.4,4.2,5.55,5.8,mat='accent',off=0.07); s.band(2.0,4.7,-4.0,4.2,5.55,5.8,mat='accent',off=0.07)
    s.steps(E,0.68,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 8.8m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
