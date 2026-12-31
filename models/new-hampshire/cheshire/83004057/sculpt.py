#!/usr/bin/env python3
"""Mountain View Farm (83004057), Upper Jaffrey Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory form) + Photos PDF, cache-cheshire-7. Substantial 2.5-story frame clapboarded house in two sections: 1903 Georgian Revival main block, 6-bay, heavy dentiled cornice, columned porch across front, dormers, 6/1 windows, Palladian windows in gable ends and central dormer; set-back wing is original late-18th-c. farmhouse, updated 2/2 windows. Photo 1 viewed: white facade, black shutters, full-width columned porch, three dormers (central wide Palladian-like), dark shingle gable roof.
MATCH: Chosen b3648204 v4 score13.0 dist27.0m area338.7m2; next candidate 262m away. 25-50m band but convergence: only building near point and large stepped footprint (23.0x21.8m bbox) fits two-section main-block-plus-set-back-wing plan. Assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-72.06699581999999, 42.88911465700005].
Frame: u east, v north (ANG=0), explicit dimensions inside footprint outline.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004057"; NAME="Mountain View Farm"; GERS="b3648204-d250-43db-932b-b64e49013ca5"
ANG=0.0; EAVE=6.2; TOTAL=9.2
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.08, 0.1, 0.1, 1]; TEXTURE="clapboard"
ANCHOR=(-72.0674924, 42.8890971)
FOOTPRINTS=[{'gersId': 'b3648204-d250-43db-932b-b64e49013ca5', 'version': 4, 'outline': [[-72.0675346, 42.8890755], [-72.0675364, 42.8889969], [-72.0673339, 42.8889943], [-72.0673308, 42.8891251], [-72.0674917, 42.8891272], [-72.0674902, 42.88919], [-72.0676096, 42.8891916], [-72.0676123, 42.8890765], [-72.0675346, 42.8890755]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004d96a47c520452c06116da39cd71454088523184520452c069df81a6ca714540609ad8324f0452c04b6ab290ca714540dd00d8254f0452c0c046edd9ce7145401810b5c8510452c0f5fd8aebce7145403b736ac2510452c012f758fad0714540523937b7530452c05ff0c407d1714540ab538ac2530452c032923d42cd7145404d96a47c520452c06116da39cd714540",-72.0674924,42.8890971)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.0,12.5,-6.0,3.0,0,EAVE)  # 1903 main block, front south (-v)
    s.roof_gable(-3.0,12.5,-6.0,3.0,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-9.2,0.0,-1.5,9.8,0,5.6)  # original farmhouse wing, set back north-west
    s.roof_gable(-9.2,0.0,-1.5,9.8,5.6,8.4,axis='v',over=0.35)
    s.walls(-3.0,0.0,-6.0,-1.5,0,5.2)  # connector inside outline step
    s.roof_shed_v(-3.0,0.0,-6.0,-1.5,5.2,5.8,over=0.2)
    F=((-3.0,-6.0),(12.5,-6.0))
    for u in (-1.2,1.4,4.0,6.6,9.2,11.4):  # 6-bay upper front, black shutters (photo)
        s.win(F,(u+3.0)/15.5,0.95,3.9,5.9)
        s.box(u-0.75,u-0.52,-6.18,-6.02,3.9,5.9,mat='accent'); s.box(u+0.52,u+0.75,-6.18,-6.02,3.9,5.9,mat='accent')
    for u in (-1.2,1.4,9.2,11.4):  # ground front windows + black shutters
        s.win(F,(u+3.0)/15.5,1.0,0.9,2.9)
        s.box(u-0.78,u-0.55,-6.18,-6.02,0.9,2.9,mat='accent'); s.box(u+0.55,u+0.78,-6.18,-6.02,0.9,2.9,mat='accent')
    s.win(F,(6.6+3.0)/15.5,1.25,0.15,3.0,'door')
    s.dormer(-0.5,-4.7,'S',6.35,w=1.3,h=1.5,depth=1.6)
    s.dormer(4.8,-4.7,'S',6.35,w=2.6,h=1.6,depth=1.6)  # central wide Palladian dormer
    s.dormer(10.2,-4.7,'S',6.35,w=1.3,h=1.5,depth=1.6)
    E=((12.5,-6.0),(12.5,3.0)); s.win(E,0.5,1.1,4.0,6.0,'arch'); s.win(E,0.36,0.55,4.0,5.6); s.win(E,0.64,0.55,4.0,5.6); s.win(E,0.5,0.9,6.9,8.3,'arch')  # Palladian gable: arched centre + narrow flanks
    W=((-9.2,-1.5),(-9.2,9.8))
    for t in (0.25,0.55,0.85): s.win(W,t,0.9,1.0,2.7); s.win(W,t,0.9,3.6,5.2)
    Bk=((12.5,3.0),(-3.0,3.0))
    for u in (0.0,4.0,8.0,11.0): s.win(Bk,(12.5-u)/15.5,0.95,1.0,2.9); s.win(Bk,(12.5-u)/15.5,0.95,3.9,5.9)
    s.box(-3.3,12.8,-8.8,-6.0,0,0.35,mat='trim')  # porch deck across front
    for u in (-2.8,0.4,3.6,6.8,10.0,12.3):  # paired porch columns
        s.column(u-0.28,-8.45,0.35,3.35,r=0.12); s.column(u+0.28,-8.45,0.35,3.35,r=0.12)
    # screened porch: dark screen panels + white rails between column pairs,
    # bay at the door (u~6.8) left open
    for a,b in ((-2.5,0.1),(0.7,3.3),(3.9,6.5),(7.1,9.7),(10.3,12.0)):
        s.box(a,b,-8.52,-8.38,0.95,3.15,mat='accent')
        s.box(a,b,-8.55,-8.35,0.35,0.95,mat='trim')
    s.roof_shed_v(-3.3,12.8,-8.9,-5.9,3.35,3.95,over=0.12)
    s.band(-3.0,12.5,-6.0,3.0,5.85,6.2,mat='trim',off=0.1)  # dentiled cornice band
    s.brackets(((-3.0,-6.3),(12.5,-6.3)),5.9,n=14)
    s.chimney(2.0,-1.5,8.2,9.9,w=0.9,mat='roof'); s.chimney(-4.6,4.0,7.6,9.1,w=0.85,mat='roof')  # dark brick masonry, not white
    s.steps(((-3.3,-8.8),(12.8,-8.8)),(6.6+3.3)/16.1,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.2m main block (wing 5.6/8.4m, porch roof 3.35-3.95m) from 2.5-story form + photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
