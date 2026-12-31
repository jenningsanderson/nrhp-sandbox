#!/usr/bin/env python3
"""Period Revival House (85001623), 905 N. Lehmberg, Casa Grande.
Evidence: Text addendum + inventory form in Photos PDF, photo viewed: L-shaped single-story stucco Tudor Revival, steep primary gable ridge parallel front facade intersected by steep projecting frontispiece gable clapboarded on gable end, small gable dormer north side, wood-shingle roof, flat carport north face, clapboard gable ends tall narrow vents, open-eave lattice porch protecting central entry, awning over large three-light casement south facade + small window by front door, two stucco chimneys east and front slope by dormer.
MATCH: Nearest score 32.2 dist 7.8m area 208.5m2 25.9x8.0m N-S rectangle, margin 4.9 over 448m2 L south; score<34 identity_held. Length read as house south segment + north carport inside footprint.
Frame: u at 89.4deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85001623"; NAME="Period Revival House"; GERS="965a3b22-c8d6-4751-aecc-82c7a7f9ef2a"
ANG=89.4; EAVE=3.5; TOTAL=6.4
WALL=[0.94, 0.89, 0.79, 1]; ROOF=[0.4, 0.31, 0.21, 1]; ACCENT=[0.22, 0.18, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-111.74354028,32.8825675); CENTER=(-5, 0)
FOOTPRINTS=[
 {'gersId': '965a3b22-c8d6-4751-aecc-82c7a7f9ef2a', 'version': 2, 'outline': [[-111.7434959, 32.8826844], [-111.743582, 32.8826851], [-111.7435846, 32.8824506], [-111.7434986, 32.8824499], [-111.7434959, 32.8826844]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("0103000000010000000500000072cdd36f95ef5bc03e586bcdfb7040403cf9f4d896ef5bc050954ad3fb704040cbb3dce396ef5bc0f4aa2924f4704040cbe7267b95ef5bc0e26d4a1ef470404072cdd36f95ef5bc03e586bcdfb704040",-111.74354028,32.8825675)
T,_th=uv_transform(ANG)
F=((-13.0,2.0),(3.0,2.0)); Bk=((3.0,-4.0),(-13.0,-4.0)); Lf=((-13.0,-4.0),(-13.0,2.0)); Rt=((3.0,2.0),(3.0,-4.0)); PF=((-9.0,4.0),(-3.0,4.0))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: cross-gable massing (u=north, v=west; front west at v+)
    s.walls(-13.0,3.0,-4.0,2.0,0,3.5)  # main house, south segment
    s.roof_gable(-13.0,3.0,-4.0,2.0,3.5,6.25,axis='u',over=0.35)  # steep primary gable panelled  # steep ridge parallel front
    s.walls(-9.0,-3.0,2.0,4.0,0,3.5)  # projecting frontispiece inside footprint width
    for i in range(4): s.roof_gable(-9.0,-3.0,2.0+2.0*i/4,2.0+2.0*(i+1)/4,3.5,5.9,axis='v',over=0.03)  # projecting frontispiece gable, panelled, valley-clipped
    for i in range(5): s.box(3.0+6.0*i/5,3.0+6.0*(i+1)/5,-3.6,3.6,2.7,2.92,mat='roof')  # carport SHRUNK to 6m, panelled, attached
    for i in range(4): s.box(-1.5+4.0*i/4,-1.5+4.0*(i+1)/4,2.0,4.0,0,0.35,mat='trim')  # lattice porch deck
    s.roof_shed_u(-1.5,2.5,2.0,4.0,3.25,2.8,over=0.03)
    # Stage 2: openings + porch/carport columns
    s.win(PF,0.5,1.35,1.0,2.75)
    s.win(F,0.78,1.15,0.15,2.55,'door')  # central entry under lattice porch
    s.win(F,0.68,0.75,1.25,2.35)
    s.win(Lf,0.5,2.2,1.0,2.7)  # large three-light south casement
    for t in (0.25,0.6):
        s.win(Bk,t,1.15,1.0,2.6); s.win(Rt,t,1.15,1.0,2.6)
    for u in (-1.2,0.5,2.2):
        s.column(u,3.8,0.35,2.8,0.08)
    for u,v in ((8.6,3.3),(8.6,-3.3),(5.8,3.3)):
        s.column(u,v,0,2.75,0.09)
    s.rail(((-1.5,3.9),(2.5,3.9)),0.35,1.3,n=11); s.rail(((-1.5,2.1),(-1.5,3.9)),0.35,1.3,n=5); s.rail(((2.5,3.9),(2.5,2.1)),0.35,1.3,n=5)  # lattice porch 3 sides
    # Stage 3: clapboard gable/vent, dormer, chimneys, awning
    for u in (-8.2,-6.0,-3.8):
        s.box(u-0.09,u+0.09,3.95,4.12,3.5,5.35,mat='trim')  # clapboard gable-end boards read
    s.win(PF,0.5,0.45,4.35,5.45)  # tall narrow gable vent
    s.dormer(1.2,0.8,'N',4.35,w=1.25,h=1.15,depth=1.35)  # small north-side gable dormer on front slope
    s.chimney(-5.0,-3.4,5.2,7.3,0.8,mat='wall')  # east stucco chimney
    s.chimney(0.2,1.15,5.0,7.1,0.75,mat='wall')  # front-slope chimney by dormer
    s.box(-13.65,-13.0,-2.2,0.4,2.8,2.98,mat='roof')  # south window awning
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 6.4m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
