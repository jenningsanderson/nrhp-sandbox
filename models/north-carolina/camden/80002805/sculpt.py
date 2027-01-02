#!/usr/bin/env python3
"""Lamb-Ferebee House (80002805), NW of Camden on NC 343, Camden.
Evidence: Ca.1825 two-story double-pile nearly-square frame Federal dwelling, three bays wide, gable roof, one-story shed-roof porch on front (west) and side (south) elevations (1930s/40s, replacing original front porch), one-story frame ell, two double-shouldered exterior chimneys on north elevation, original fenestration retained at first/second floors. East side of NC 343.
MATCH: Chosen candidate 0: score 38.2 (>=34), dist 1.8 m, area 70.3 m2, ML height 6.37 m, margin 38.2 over all other candidates (score 0, >=152 m). Footprint is an L/notched 9.3x9.3 m ML outline, smaller than a full double-pile square, so model massing is fitted inside it (main block + west ell/porch block) and footprint fit is flagged for the judge. Identity confidence: high on location, footprint completeness uncertain.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg from east, computed from footprint outline axes.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002805"; NAME="Lamb-Ferebee House"; GERS="4384289e-173f-486f-a74c-60f0a712109d"
ANG=0.0; EAVE=5.4; TOTAL=7.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-76.19602653,36.35184653)
FOOTPRINTS=[
 {"gersId": "4384289e-173f-486f-a74c-60f0a712109d", "version": 4, "outline": [[-76.1959789, 36.3517966], [-76.1959715, 36.3518771], [-76.1960313, 36.3518807], [-76.1960332, 36.3518602], [-76.1960694, 36.3518624], [-76.1960749, 36.3518022], [-76.1959789, 36.3517966]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000308d15eb8a0c53c008ecc5ab072d4240addc0bcc8a0c53c00d5b0e4f0a2d4240839fddc68b0c53c0fb4b416d0a2d424089bbd5ce8b0c53c0cbe149c1092d4240c42fab668c0c53c09658bed3092d424041c4bc7d8c0c53c097d4bfda072d4240308d15eb8a0c53c008ecc5ab072d4240",-76.19602653,36.35184653)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing inside notched ML footprint: main block east, 1-storey ell west
    s.walls(-1.0,4.9,-5.5,3.8,0,EAVE)
    s.roof_gable(-1.0,4.9,-5.5,3.8,EAVE,TOTAL,axis='v',over=0.3)
    s.walls(-4.3,-1.0,-4.9,1.75,0,3.0)
    s.roof_shed_u(-4.3,-1.0,-4.9,1.75,2.9,3.5,over=0.2)
    # STAGE2
    Wf=((-1.0,3.8),(-1.0,-5.5)); Sf=((4.9,-5.5),(-1.0,-5.5)); Nf=((-1.0,3.8),(4.9,3.8)); Ef=((4.9,-5.5),(4.9,3.8))
    for t in (0.2,0.5,0.8):  # three-bay west front, upper floor clear of ell roof
        s.win(Wf,t,0.9,3.7,5.1)
    s.win(Wf,0.5,1.1,0.15,2.45,'door')
    for t in (0.3,0.7):
        s.win(Sf,t,0.9,0.9,2.5); s.win(Sf,t,0.9,3.7,5.1)
        s.win(Nf,t,0.9,0.9,2.5); s.win(Nf,t,0.9,3.7,5.1)
    for t in (0.18,0.5,0.82):
        s.win(Ef,t,0.9,0.9,2.5); s.win(Ef,t,0.9,3.7,5.1)
    s.win(((-4.3,1.75),(-4.3,-4.9)),0.35,0.85,0.9,2.4)
    s.win(((-1.0,-4.9),(-4.3,-4.9)),0.5,0.85,0.9,2.4)
    # STAGE3
    for u in (0.4,3.4):  # two double-shouldered exterior chimneys, north elevation
        s.box(u-0.55,u+0.55,3.8,4.35,0,3.2,mat='accent')
        s.chimney(u,4.05,3.2,7.9,0.85,mat='accent')
    for v in (-4.6,-2.6,-0.6,1.45):  # shed porch posts, west front of ell
        s.column(-4.45,v,0,2.85,0.09)
    s.box(-4.65,-4.15,-5.0,1.85,2.85,3.05,mat='roof')
    for u in (-3.9,-2.4):  # south porch posts
        s.column(u,-5.05,0,2.85,0.09)
    s.band(-1.0,4.9,-5.5,3.8,5.15,5.4,mat='trim',off=0.07)
    s.steps(((-4.3,-0.5),(-4.3,-2.5)),0.5,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.4m from storey count + photo/nomination proportion; Overture ML height 6.366255283355713 noted in README.",photo_credit="NRHP nomination (not digitized at NPS; NC HPO extract)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
