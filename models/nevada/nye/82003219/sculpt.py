#!/usr/bin/env python3
"""Board and Batten Miners Cabin (Oddie Ave., Tonopah).
Evidence: Wood-frame miners cabin on sloping site, two adjacent levels, board-and-batten, double-pitched (gable) and shed roofs, wood shingles on pitched roof, corrugated metal on shed, stovepipe, varied independent windows, doorways in both gable walls, east entry under small pitched canopy approached by wooden stair, separate stone cellar not modelled (photo 1980 viewed).
MATCH: Nearest 11.4 m assumptive (named Pace, 22.4x7.1 m) - long for a cabin, may be merged/converted; flagged unverified.
Frame u at 17.5 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -10.87..10.87 m, V -3.4..3.45 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003219"; NAME='Board and Batten Miners Cabin'; GERS="914cc2cd-5a09-41e0-8837-9ab84c56090b"
ANG=17.5; EAVE=3.2; TOTAL=5.4
U0,U1,V0,V1=-10.87,10.87,-3.4,3.45
WALL=[0.58, 0.48, 0.38, 1]; ROOF=[0.4, 0.34, 0.29, 1]; ACCENT=[0.36, 0.3, 0.26, 1]; TEXTURE="board"
ANCHOR=(-117.231209, 38.069487450000004)
FOOTPRINTS=[
 {'gersId': '914cc2cd-5a09-41e0-8837-9ab84c56090b', 'version': 1, 'outline': [[-117.231099, 38.0695477], [-117.231343, 38.0694877], [-117.231319, 38.0694267], [-117.231075, 38.0694877], [-117.231099, 38.0695477]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dac87553ca4e5dc08a8164f0e608434025cade52ce4e5dc0b57c13f9e408434061fc34eecd4e5dc00ffc5ef9e208434016fbcbeec94e5dc0b57c13f9e4084340dac87553ca4e5dc08a8164f0e6084340",-117.231209,38.069487450000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind='rect',mat='accent'):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    # stage 1: footprint lock + massing
    s.box(U0,U0+11.5,V0,V1,0,0.45,mat='accent')  # stage-5: main gable level only
    s.walls(U0,U0+11.5,V0,V1,0.45,3.2)
    s.roof_gable(U0,U0+11.5,V0,V1,3.2,5.4,axis='u',over=0.4)
    # stage 2: openings / identity features
    W(((U0,V0),(U0+11.5,V0)),[0.25,0.55,0.85],1.0,1.0,2.4,mat='roof'); W(((U0+11.5,V1),(U0,V1)),[0.3,0.7],1.0,1.0,2.4,mat='roof')
    s.walls(U0+11.5,U1,V0+0.9,V1,0,2.5); s.roof_shed_u(U0+11.5,U1,V0+0.9,V1,3.4,2.5)  # lower shed level, plan stepped in
    W(((U1,V0),(U1,V1)),[0.5],1.0,0.05,2.4,'door'); W(((U0,V0),(U0,V1)),[0.5],1.0,0.05,2.4,'door')
    s.roof_gable(U1-0.4,U1+1.4,-1.1,1.1,2.7,3.5,axis='u',over=0.15)  # entry canopy
    # stage 3: materials / refinement
    s.cyl(U0+3,0,0.09,4.6,5.4,mat='accent',seg=8); s.steps(((U1+1.6,-1.2),(U1+1.6,1.2)),0.5,w=1.2,top=0.9,n=4)

    # stage 5 fix: split-level read, both gable doorways, attached canopy/stair
    for _i in range(12):
        _u=U0+0.5+_i*0.95; s.box(_u-0.05,_u+0.05,V0-0.10,V0,0.45,3.2,mat='trim')
    s.win(((U0+11.5,V0+0.9),(U1,V0+0.9)),0.45,0.95,0.9,2.2,mat='roof')
    s.roof_gable(U1-0.3,U1+1.7,-1.35,1.35,2.65,3.55,axis='u',over=0.15)
    s.column(U1+1.45,-1.15,0.9,2.65,0.09,mat='trim'); s.column(U1+1.45,1.15,0.9,2.65,0.09,mat='trim')
    s.steps(((U1+1.7,-1.2),(U1+1.7,1.2)),0.5,w=1.5,top=0.9,n=4)
    s.rail(((U1+1.7,-1.2),(U1+0.2,-1.2)),0.9,1.75,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Split-level cabin; heights inferred from 1980 photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
