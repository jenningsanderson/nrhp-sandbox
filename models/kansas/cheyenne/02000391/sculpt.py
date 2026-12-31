#!/usr/bin/env python3
"""Cheyenne County Courthouse (02000391), 212 E. Washington St., St. Francis.
Evidence: 1924-25 Classical Revival four-story (ground/first/second + parapet-screened third-floor jail) buff-brick courthouse, 100x84 ft stated, rectangular, flat roof, dressed limestone foundation/belt course/sills/cornice/parapet balustrade, nine bays N/S and five E/W, paired/tripartite sash windows, south projecting pavilion with six quarter-engaged Tuscan columns on pedestals, plain entablature inscribed Cheyenne County, three semicircular-arched doors with keystones, grand stair with torcheres, limestone clock encasement (timepiece removed) on parapet. Photos 1-3 viewed (south entrance/exterior).
MATCH: score 115.0 point-in-footprint, name-sim 1.00, dist 0.0m, area 693.8m2, margin 98.8 over 48.4m2 neighbour; 30.5x23.4m footprint converges with stated 100x84ft. Identity confident.
Anchor = primary footprint ring vertex-mean, never NRHP point. Frame u=east, v=north (footprint axes ~cardinal).
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF='02000391'; NAME='Cheyenne County Courthouse'; GERS='0dfec9ca-ce5c-40af-9c1b-3cf1e2a263aa'
EAVE=12.2; TOTAL=13.0
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.25, 0.28, 0.32, 1]; TEXTURE='brick'
ANCHOR=(-101.79955858,39.77452810)
FOOTPRINTS=[
 {'gersId': '0dfec9ca-ce5c-40af-9c1b-3cf1e2a263aa', 'version': 3, 'outline': [[-101.7993577, 39.7746513], [-101.7997095, 39.7746471], [-101.7997074, 39.7745439], [-101.7997053, 39.7744399], [-101.7995181, 39.7744422], [-101.7993535, 39.7744442], [-101.7993577, 39.7746513]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000700000092d332ad287359c0e6a617c627e343403c33c1702e7359c07b38dca227e34340a157f2672e7359c07ce8274124e34340067c235f2e7359c0d79bbdd820e34340d803f74d2b7359c037d208ec20e343405c1c959b287359c0d7c9cffc20e3434092d332ad287359c0e6a617c627e34340',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(0)

W=30.5; D=23.4; W2=W/2; D2=D/2
S=((W2,-D2),(-W2,-D2)); N=((-W2,D2),(W2,D2)); E=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
def stage1(s):
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL-0.35,mat='wall')  # parapet-screened jail floor mass
    s.box(-W2+0.4,W2-0.4,-D2+0.4,D2-0.4,TOTAL-0.35,TOTAL,mat='roof')  # flat roof
    s.box(-7.5,7.5,-D2-1.1,-D2,0,10.6,mat='wall')  # south entrance pavilion projection
def stage2(s):
    for seg,n in ((S,9),(N,9)):
        for i in range(n):
            t=(i+0.5)/n
            if seg is S and i in (3,4,5): continue
            s.win(seg,t,1.7,1.0,3.0); s.win(seg,t,1.7,4.4,7.0); s.win(seg,t,1.7,8.2,10.8)
    for seg in (E,Wf):
        for i in range(5):
            t=(i+0.5)/5
            s.win(seg,t,1.6,1.0,3.0); s.win(seg,t,1.6,4.4,7.0); s.win(seg,t,1.6,8.2,10.8)
    for u in (-3.6,0,3.6):
        seg=((u+1.1,-D2-1.1),(u-1.1,-D2-1.1)); s.win(seg,0.5,1.5,2.2,5.6,'arch')
    seg=((1.1,D2),(-1.1,D2)); s.win(seg,0.5,1.6,0.2,2.8,'door')  # north grade entrance (inferred centre)
def stage3(s):
    for u in (-6.4,-3.85,-1.28,1.28,3.85,6.4):
        s.column(u,-D2-1.25,2.0,10.2,0.42,mat='trim')
        s.box(u-0.55,u+0.55,-D2-1.75,-D2-0.75,0.4,2.0,mat='trim')  # pedestals
    s.box(-7.8,7.8,-D2-1.8,-D2-0.6,10.2,11.1,mat='trim')  # entablature
    s.box(-5.5,5.5,-D2-1.86,-D2-1.78,10.45,10.9,mat='accent')  # inscription band, lettering not modelled
    s.band(-W2,W2,-D2,D2,3.55,3.85,mat='trim',off=0.09)  # limestone belt course
    s.band(-W2,W2,-D2,D2,11.35,11.75,mat='trim',off=0.12)  # cornice
    s.band(-W2,W2,-D2,D2,12.25,12.65,mat='trim',off=0.08)  # parapet balustrade (lattice simplified)
    s.box(-1.3,1.3,-D2-1.5,-D2-0.7,11.1,12.9,mat='trim')  # clock encasement
    seg=((1.0,-D2-1.52),(-1.0,-D2-1.52)); s.win(seg,0.5,1.15,11.65,12.8,'disc')
    s.steps(((4.5,-D2-1.1),(-4.5,-D2-1.1)),0.5,w=7.0,top=2.2,n=6)
    for u in (-5.2,5.2): s.column(u,-D2-3.4,0,3.4,0.09,mat='accent')  # torcheres

def build():
    s=UVSculptor(PTS,T,_th); stage1(s); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.2m/total 13.0m from nomination dimensions/form and photo proportion; see README.",photo_credit="NRHP nomination Text/Photos PDFs (cache-ks1-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
