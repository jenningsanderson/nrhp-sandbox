#!/usr/bin/env python3
"""Pace House (03000591), 61 E. Coffee St., Hazlehurst.
Evidence: c.1900 one-story gabled-ell cottage, minimal Folk Victorian, cross-gabled asphalt roof, two interior brick chimneys, painted pine novelty siding, diamond gable vents, brick-pier foundation with lattice, 2/2 windows, shed-roof front and rear porches on paired turned posts with spindle balustrades/jigsaw brackets, front/rear doors with 3-pane sidelights+transom; gabled front at NE end, recessed wing with entry, extra broad rear gable room. Photo 1 viewed (NW front). Contributing storage building not modelled.
MATCH: score 90.0 point-in-footprint, margin 65.2; 370.9m2, 18.4x22.0m rectangle at 61 E Coffee St, named Hazlehurst Museum Society (museum use) - identity strong. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 45deg, main rect U-9.2..9.2 x V-11..11 m about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000591"; NAME="Pace House"; GERS="7eea8eb1-5009-4626-96a4-25fd8565ffd8"
ANG=45; EAVE=3.5; TOTAL=6.4
U0,U1,V0,V1=-9.2,9.2,-11,11
WALL=[0.86, 0.83, 0.74, 1]; ROOF=[0.3, 0.29, 0.29, 1]; ACCENT=[0.2, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-82.59628940,31.86783530)
FOOTPRINTS=[
 {'gersId': '7eea8eb1-5009-4626-96a4-25fd8565ffd8', 'version': 2, 'outline': [[-82.5963112, 31.867958], [-82.5964353, 31.8678425], [-82.5962676, 31.8677126], [-82.5961435, 31.8678281], [-82.5963112, 31.867958]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000448f73f629a654c0344dd87e32de3f4084ebf6fe2ba654c0319413ed2ade3f40866a943f29a654c0bf53b76922de3f40450e113727a654c0c10c7cfb29de3f40448f73f629a654c0344dd87e32de3f40",-82.59628940,31.86783530)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # recessed front wing (SW, -u) + gabled front ell (NE, +u)
    s.walls(-9.2,2.5,-6,8.5,0,EAVE)
    s.roof_gable(-9.2,2.5,-6,8.5,EAVE,5.9,axis='u',over=0.35)
    s.walls(2.5,9.2,-6,11,0,EAVE)
    s.roof_gable(2.5,9.2,-6,11,EAVE,TOTAL,axis='v',over=0.35)
    # broad rear gable room
    s.walls(-7,7,-11,-6,0,EAVE)
    s.roof_gable(-7,7,-11,-6,EAVE,5.7,axis='v',over=0.35)
    # Stage 2: openings/features
    WF1=((-9.2,8.5),(2.5,8.5)); GF=((2.5,11),(9.2,11))
    s.win(WF1,0.62,1.5,0.25,2.8,'door')  # entry in recessed wing
    for t in (0.18,0.38): s.win(WF1,t,1.0,1.0,2.8)
    for t in (0.30,0.72): s.win(GF,t,1.0,1.0,2.8)
    for t in (0.25,0.55,0.85):
        s.win(Lf,t,1.0,1.0,2.8); s.win(Rt,t,1.0,1.0,2.8)
    s.win(Bk,0.5,1.4,0.25,2.8,'door')
    for t in (0.18,0.82): s.win(Bk,t,1.0,1.0,2.8)
    # Stage 3: materials/refinement
    # front shed porch across recessed wing, paired turned posts + spindle rail
    s.box(-9.2,2.5,8.5,11,0,0.45,mat='trim')
    s.roof_shed_v(-9.2,2.5,8.5,11,3.55,3.15,over=0.25)
    for u in (-8.6,-5.2,-1.8,1.8):
        s.column(u-0.18,10.7,0.45,3.2,0.09); s.column(u+0.18,10.7,0.45,3.2,0.09)
    s.rail(((-9.0,10.75),(-2.6,10.75)),0.45,1.25,n=17)
    s.rail(((0.6,10.75),(2.3,10.75)),0.45,1.25,n=5)
    # rear shed porch, stage-5 pulled inside rectangular footprint (was beyond)
    s.box(-6,6,-11,-8.6,0,0.4,mat='trim')
    s.roof_shed_v(-6,6,-11,-8.6,3.15,3.55,over=0.15)
    for u in (-5.4,-1.8,1.8,5.4): s.column(u,-10.75,0.4,3.2,0.09)
    s.rail(((-5.8,-10.8),(-1.2,-10.8)),0.4,1.2,n=11); s.rail(((1.2,-10.8),(5.8,-10.8)),0.4,1.2,n=11)
    # diamond gable vent: crossed thin boxes approximating diamond (not disc)
    s.box(5.45,6.25,10.95,11.15,4.55,5.35,mat='accent')
    s.box(5.65,6.05,11.1,11.28,4.35,5.55,mat='trim')
    s.band(U0,U1,V0,V1,0,0.5,mat='accent',off=0.05)  # lattice-covered pier foundation
    for u,v in ((-3,1),(5.8,-2)): s.chimney(u,v,5.2,6.9,0.75)
    s.steps(((-9.2,11),(2.5,11)),0.62,w=1.8,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 6.4m from nomination stories/form + photo proportion; Overture height 5.557650566101074 checked.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
