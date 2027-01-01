#!/usr/bin/env python3
"""Stanton, Lewis H., House (82003060), 907 Park St., Morris.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1881 two-story frame Stick Style house, polychromed detailing, irregular gable roof, broad exterior chimneys on north, south and west facades, three-story tower with pyramidal roof at northeast corner, south facade two-story window bay with angled windows ground level, east facade one-story window bay, double-hung 16/1 windows many upper panes pastel stained glass, painting emphasizes stick framing around clapboard. Name 'The Chimneys'.
MATCH: score 35.1, dist 4.9m, area 220.9m2, margin 14.4; main block plus west wing footprint fits house plan. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, coordinates in metres about anchor; explicit sub-masses in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003060"; NAME="Stanton, Lewis H., House"; GERS="8942e95b-27e2-4ee5-ae97-ec3430cb977f"
ANG=0.0; EAVE=6.8; TOTAL=12.2
WALL=[0.76, 0.68, 0.52, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.42, 0.3, 0.2, 1]; TEXTURE="wood"
ANCHOR=(-95.92394700,45.58700448)
FOOTPRINTS=[
 {'gersId': '8942e95b-27e2-4ee5-ae97-ec3430cb977f', 'version': 2, 'outline': [[-95.9239567, 45.5869905], [-95.9239582, 45.5869211], [-95.9238214, 45.5869196], [-95.9238181, 45.5870754], [-95.923987, 45.5870772], [-95.923988, 45.5870302], [-95.9240229, 45.5870306], [-95.9240237, 45.5869912], [-95.9239567, 45.5869905]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e35a481b22fb57c00648348122cb4640bff7922122fb57c08aea083b20cb46401316cbe31ffb57c0d2b0732e20cb4640fcbcf3d51ffb57c0a0a4654925cb464077bb5e9a22fb57c0171d7f5825cb46405f79909e22fb57c0d6613bce23cb46405310f23023fb57c0296096d123cb4640a70e4d3423fb57c01885138722cb4640e35a481b22fb57c00648348122cb4640",-95.92394700,45.58700448)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-0.9,10.0,-9.4,7.8,0,EAVE)
    s.roof_gable(-0.9,10.0,-9.4,7.8,EAVE,9.6,axis='v',over=0.55)
    s.walls(6.8,10.2,4.6,8.0,0,9.6)  # NE three-story tower
    s.pyramid(8.5,6.3,1.95,1.95,9.6,TOTAL,mat='roof')
    s.walls(-6.0,-0.9,-1.5,2.9,0,5.6); s.roof_gable(-6.0,-0.9,-1.5,2.9,5.6,7.6,axis='u',over=0.45)
    # Stage 2: openings/features
    for t in (0.2,0.45,0.7):
        s.win(((10.0,-9.4),(10.0,4.6)),t,1.05,1.1,3.0); s.win(((10.0,-9.4),(10.0,4.6)),t,1.05,4.0,6.1)
        s.win(((-0.9,7.8),(6.8,7.8)),t,1.05,1.1,3.0); s.win(((-0.9,7.8),(6.8,7.8)),t,1.05,4.0,6.1)
        s.win(((-0.9,-9.4),(10.0,-9.4)),t,1.05,4.0,6.1)
    s.win(((6.8,8.0),(10.2,8.0)),0.5,1.0,7.2,9.2); s.win(((10.2,4.6),(10.2,8.0)),0.5,1.0,7.2,9.2)
    s.win(((10.0,-9.4),(10.0,4.6)),0.88,1.15,0.25,2.9,'door')
    # Stage 3: materials/refinement
    s.chimney(2.5,8.15,0,10.4,1.15); s.chimney(4.5,-9.75,0,10.4,1.15); s.chimney(-6.35,0.7,0,8.8,1.15)
    s.prism([(1.5,-9.4),(5.5,-9.4),(6.4,-10.9),(0.6,-10.9)],0,6.4,mat='wall',cap='roof')  # south 2-story bay
    s.prism([(10.0,-5.5),(11.4,-4.2),(11.4,-0.8),(10.0,0.5)],0,3.4,mat='wall',cap='roof')  # east 1-story bay
    for u in (0.5,3.0,5.5): s.box(u-0.09,u+0.09,7.82,7.98,0,EAVE,mat='accent')  # stick framing
    s.band(-0.9,10.0,-9.4,7.8,3.35,3.6,mat='accent',off=0.07)
    s.roof_gable(7.5,10.6,-7.5,-1.5,6.4,9.4,axis='u',over=0.45)  # large front cross-gable (photo)
    s.roof_gable(8.2,10.6,0.2,4.4,6.2,8.6,axis='u',over=0.4)  # smaller front cross-gable (photo)
    s.steps(((10.0,-9.4),(10.0,4.6)),0.88,w=2.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 12.2m from nomination form, documented dimensions where given, and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
