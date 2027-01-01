#!/usr/bin/env python3
"""Grantsville School and Meetinghouse (90 N. Cooley Ln., Grantsville).
Evidence: 1867 one-story adobe brick Greek Revival temple-form school/meetinghouse, stone foundation stucco, facade double doors flanked pair windows, three windows each side, rear no openings, 6/6 sash shutters originally, cornice returns pedimented doorway, wood shingle roof, concrete porch/ramp. Photos viewed: white temple form, side windows.
MATCH: Nearest 18.2m score 21.8 named 'Donner-Reed Museum' 129.7m2; <=25m name/size convergence, identity held. Old Grantsville Church candidate rejected (separate record).
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="95001432"; NAME='Grantsville School and Meetinghouse'; GERS="1e808dd4-d8ae-4b2d-b8fe-78bb23e3b114"
ANG=0; EAVE=4.6; TOTAL=7.4
WALL=[0.96, 0.94, 0.89, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.4739064, 40.601968875)
FOOTPRINTS=[
 {'gersId': '1e808dd4-d8ae-4b2d-b8fe-78bb23e3b114', 'version': 2, 'outline': [[-112.4738245, 40.6020102], [-112.4739883, 40.6020123], [-112.4739883, 40.6019265], [-112.4738245, 40.6019265], [-112.4738245, 40.6020102]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cae2fe23531e5cc0e16d94ab0e4d4440f2cb05d3551e5cc0162532bd0e4d4440f2cb05d3551e5cc0410c74ed0b4d4440cae2fe23531e5cc0410c74ed0b4d4440cae2fe23531e5cc0e16d94ab0e4d4440",-112.4739064,40.601968875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-6.9,6.9,-4.7,4.8  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a,b,c,d,0,0.5,mat='trim'); s.walls(a,b,c,d,0.5,4.6)
    s.roof_gable(a,b,c,d,4.6,7.4,axis='u',over=0.55)
    # identity: openings/features

    W(((b,c),(b,d)),[.5],1.7,0.5,3.6,'door'); W(((b,c),(b,d)),[.16,.84],1.05,1.5,4.0)
    for seg in [((a,d),(b,d)),((b,c),(a,c))]: W(seg,[.22,.5,.78],1.05,1.5,4.0)
    # materials/refinement

    s.band(a,b,c,d,4.25,4.65,off=0.2)
    s.box(b-0.15,b+0.3,c,d,4.6,5.1,mat='trim')
    s.roof_gable(b,b+1.8,-1.8,1.8,3.9,4.9,axis='u',over=0.3)
    for v in (-1.5,1.5): s.column(b+1.5,v,0.5,3.9,0.12)
    s.box(b,b+1.9,c+1,d-1,0,0.5,mat='trim')
    s.steps(((b,c),(b,d)),0.5,w=2.2,top=0.5,n=3)
    # Stage 5: three 6/6 per side, double doors + pair windows, pedimented doorway, returns, ramp
    for seg in [((a,d),(b,d)),((b,c),(a,c))]: W(seg,[.36,.64],1.02,1.5,4.0)
    W(((b,c),(b,d)),[.5],1.85,0.5,3.65,'door'); W(((b,c),(b,d)),[.16,.84],1.08,1.45,4.05)
    s.roof_gable(b-0.2,b+2.1,-2.1,2.1,4.05,5.15,axis='u',over=0.3)
    for v in (-1.8,1.8): s.column(b+1.75,v,0.5,4.05,0.14)
    s.box(b-0.25,b+0.4,c-0.25,d+0.25,4.55,5.15,mat='trim'); s.box(a-0.4,a+0.25,c-0.25,d+0.25,4.55,5.15,mat='trim')
    s.box(b,b+2.3,c+0.7,d-0.7,0,0.52,mat='trim'); s.roof_shed_u(b+1.8,b+4.2,-1.1,1.1,0.52,0.05,over=0.1,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m, ridge 7.4 from photos; Overture ML 4.1 approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
