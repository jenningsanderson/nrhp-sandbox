#!/usr/bin/env python3
"""Crawford House (84002998), 600 N. 13th St., Clinton.
Evidence read/viewed: 1906 one-and-one-half-story modified Victorian/plains cottage, frame, clapboard siding, paired double-hung sash on east and south, panel-and-glass front door facing southeast, veranda with wooden balustrade on six posts with decorative brackets wrapping south/east, asphalt-shingled hipped roof with gabled dormers east and south, flat centre with brick chimney; 1982 metal carport on north (not modelled). Photos 1-3 viewed.
MATCH: ASSUMPTIVE: nearest candidate 8.0m, score 32.0, margin 10.0 over 167m2 neighbour at 18m; 10.6x13.6m outline with NE notch fits house+SE veranda plan and cottage scale; no address/road convergence in data, identity_held flagged for judge/coordinator. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, u -6.2..4.4m, v -7.9..5.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002998"; NAME="Crawford House"; GERS="3078894b-c14b-4c1c-bfd8-98f6f5fbdf9d"
ANG=0.0; EAVE=3.4; TOTAL=6.4; U0,U1=-6.2,4.4; V0,V1=-7.9,5.8
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.16, 0.18, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-98.97627732,35.51936463)
FOOTPRINTS=[{'gersId': '3078894b-c14b-4c1c-bfd8-98f6f5fbdf9d', 'version': 4, 'outline': [[-98.976343, 35.5194174], [-98.9763461, 35.5192952], [-98.9762309, 35.5192933], [-98.9762286, 35.5193827], [-98.9762581, 35.5193832], [-98.9762572, 35.519416], [-98.976343, 35.5194174]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006dab59677cbe58c097fcf4447cc24140f0445a747cbe58c0227cde4378c241400f362b917abe58c01644ee3378c24140df9a85877abe58c0d94ddf217bc2414020fd40037bbe58c0c10b11267bc24140039f7aff7abe58c0738236397cc241406dab59677cbe58c097fcf4447cc24140",-98.97627732,35.51936463)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))

def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: massing - main cottage block, hipped roof, wraparound veranda decks
    s.walls(-5.2,2.8,-5.4,5.4,0,3.4)
    s.roof_hip(-5.2,2.8,-5.4,5.4,3.4,6.2,2.6,over=0.35)
    s.box(-5.6,4.2,-7.8,-5.4,0,0.35,mat='trim')      # south veranda deck
    s.box(2.8,4.2,-5.4,2.0,0,0.35,mat='trim')        # east veranda deck
    s.box(-5.7,4.3,-7.9,-5.3,2.92,3.08,mat='roof')   # veranda roofs
    s.box(2.7,4.3,-5.4,2.1,2.92,3.08,mat='roof')
    # Stage 2: openings - paired sash east/south, SE door
    SM=((-5.2,-5.4),(2.8,-5.4)); EM=((2.8,-5.4),(2.8,5.4))
    NM=((2.8,5.4),(-5.2,5.4)); WM=((-5.2,5.4),(-5.2,-5.4))
    s.win(SM,0.22,0.9,1.0,2.6); s.win(SM,0.36,0.9,1.0,2.6)
    s.win(SM,0.82,1.1,0.2,2.7,'door')
    s.win(EM,0.28,0.9,1.0,2.6); s.win(EM,0.42,0.9,1.0,2.6)
    s.win(EM,0.72,0.9,1.0,2.6)
    s.win(NM,0.35,0.9,1.0,2.6); s.win(NM,0.65,0.9,1.0,2.6)
    s.win(WM,0.35,0.9,1.0,2.6); s.win(WM,0.65,0.9,1.0,2.6)
    # Stage 3: dormers, chimney, veranda posts/balustrade/brackets
    s.dormer(-1.2,-4.7,'S',3.55,w=1.5,h=1.6,depth=1.7)   # south gabled dormer
    s.dormer(2.1,0.2,'E',3.55,w=1.5,h=1.6,depth=1.7)     # east gabled dormer
    s.chimney(-1.2,0.0,5.2,6.9,0.65,mat='accent')         # central brick chimney
    for u in (-5.3,-2.6,0.1,2.8,4.0):
        s.column(u,-7.55,0.35,2.92,0.09)
    s.column(4.0,-3.5,0.35,2.92,0.09); s.column(4.0,1.8,0.35,2.92,0.09)
    s.rail(((-5.5,-7.7),(4.1,-7.7)),0.35,1.15,n=16)
    s.rail(((4.1,-7.7),(4.1,1.9)),0.35,1.15,n=14)
    s.brackets(((-5.4,-7.6),(4.0,-7.6)),2.92,n=7)
    s.steps(((-5.6,-7.8),(4.2,-7.8)),0.82,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.4m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
