#!/usr/bin/env python3
"""Miller, Cleo F., House (91001897), Jct. of Broadway and Coffey Sts., Lebo.
Evidence: c.1899 one-story frame Queen Anne cottage, SW corner Broadway/Coffey, N facade, hipped roof projecting cross gables asphalt (orig cedar), 31x49ft overall incl 5ft wrap porch N+E and 9ft-dia corner pergola, front rect 26x24ft + rear ell, German lap siding, shingled gable faces, paired brackets, classical entablature, lacy verge/bow-tie frieze, fretwork porch+turned columns, transomed single-hung windows N/E flanking entries under gables, 1/1 elsewhere, putty/white current colours, chimneys/finials removed. Historic photo viewed.
MATCH: score26.3 dist13.7m area130.5m2, nearest, margin15.0; 14.0x9.7m matches 49x31ft overall dimensions but long axis E-W vs nomination N-S: assumptive <=25m at named junction, identity_held orientation. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u east width 14.0m, v north depth 9.7m (footprint bbox axes).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91001897"; NAME="Miller, Cleo F., House"; GERS="5309cf02-da42-4b7e-9ad5-81e6cdb3e20a"
ANG=0.0; EAVE=3.4; TOTAL=6.8; W=14.0; D=9.7
WALL=[0.72, 0.68, 0.58, 1]; ROOF=[0.35, 0.3, 0.3, 1]; ACCENT=[0.3, 0.35, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-95.86259398, 38.41542254)
FOOTPRINTS=[{'gersId': '5309cf02-da42-4b7e-9ad5-81e6cdb3e20a', 'version': 4, 'outline': [[-95.8626562, 38.4153873], [-95.862498, 38.4153904], [-95.8625007, 38.4154754], [-95.8626588, 38.4154723], [-95.8626562, 38.4153873]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000044ac59c235f757c03d563a692b35434063b7cf2a33f757c043893b832b354340bcd1223633f757c071a5434c2e354340d36641cd35f757c06b7242322e35434044ac59c235f757c03d563a692b354340",-95.86259398,38.41542254)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix (judge 3/3/3/3/2, wrong-building/orientation held):
    # footprint identity/orientation cannot be resolved by sculpting and
    # stays identity_held; within it, compact front block + rear ell
    # proportions, smaller cross gables with shingled faces, sloped porch
    # roofs (not flat slabs), OPEN fretwork pergola (columns+rails+cone,
    # no solid drum).
    import math as _m
    # compact front block (east) + narrower rear ell (west), porch N+E
    s.walls(-1.2,5.2,-4.85,3.1,0.45,EAVE)   # front block
    s.walls(-7.0,-1.2,-3.6,1.6,0.45,EAVE)   # rear ell
    s.roof_hip(-1.2,5.2,-4.85,3.1,EAVE,5.9,2.6,over=0.4)
    s.roof_hip(-7.0,-1.2,-3.6,1.6,EAVE,5.5,2.2,over=0.4)
    s.roof_gable(-0.4,3.2,0.6,3.9,3.5,5.35,axis='v',over=0.3,gable='roof')  # N cross gable, shingled face
    s.roof_gable(3.4,6.1,-2.2,0.4,3.5,5.35,axis='u',over=0.3,gable='roof')  # E cross gable, shingled face
    s.box(-7.0,7.0,3.1,4.85,0.3,0.5,mat='trim'); s.box(5.2,7.0,-4.85,4.85,0.3,0.5,mat='trim')
    s.roof_shed_v(-1.2,7.0,3.1,4.95,3.45,3.0,over=0.08)  # sloped N porch roof
    s.roof_shed_u(5.2,7.1,-4.85,4.95,3.45,3.0,over=0.08)  # sloped E porch roof
    # open corner pergola: ring of turned columns + rails, cone cap only
    for i in range(8):
        a=_m.radians(i*45+22)
        s.column(6.0+1.35*_m.cos(a),3.9+1.35*_m.sin(a),0.5,3.05,0.075)
    s.rail(((4.75,4.85),(7.0,4.85)),0.5,1.3,n=4); s.rail(((7.0,2.6),(7.0,4.85)),0.5,1.3,n=4)
    s.cone(6.0,3.9,1.85,3.05,5.35,mat='roof',seg=10)
    N=((-1.2,3.1),(5.2,3.1)); E=((5.2,-4.85),(5.2,3.1)); S=((5.2,-4.85),(-7.0,-4.85)); Wd=((-7.0,1.6),(-7.0,-3.6))
    s.win(N,0.44,1.1,0.55,3.0,'door'); s.win(E,0.56,1.1,0.55,3.0,'door')
    for t in (0.14,0.30,0.62,0.84): s.win(N,t,0.92,1.0,3.0)
    for t in (0.16,0.36,0.82): s.win(E,t,0.92,1.0,3.0)
    for t in (0.18,0.42,0.66,0.88): s.win(S,t,0.88,1.1,2.8)
    for t in (0.3,0.7): s.win(Wd,t,0.88,1.1,2.8)
    for u in (-6.7,-4.5,-2.3,-0.1,2.1,4.3): s.column(u,4.65,0.5,3.05,0.09)
    for v in (-4.5,-2.3,-0.1,2.1): s.column(6.8,v,0.5,3.05,0.09)
    s.rail(((-6.9,4.8),(4.6,4.8)),0.5,1.35,n=14); s.rail(((7.0,-4.7),(7.0,2.4)),0.5,1.35,n=10)
    s.band(-1.2,5.2,-4.85,3.1,3.15,3.42,mat='trim',off=0.09)  # classical entablature
    s.brackets(N,3.15,n=9); s.brackets(E,3.15,n=7)  # paired-bracket / lacy frieze suggestion
    s.steps(((-7.0,4.85),(7.0,4.85)),0.44,w=1.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.8m from nomination dimensions + photo proportion.",photo_credit="NRHP nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
