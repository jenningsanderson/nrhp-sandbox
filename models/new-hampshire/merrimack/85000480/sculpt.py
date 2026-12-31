#!/usr/bin/env python3
"""Webster Congregational Church (85000480), Off NH 127 on Long St., Webster.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). Two-story clapboard Federal church, asphalt gable roof, south gable facade: 3 fanlight doorways (center double door+sidelights+24-light fan), Palladian center window flanked by arched windows, pediment semielliptical window; sides 5 windows/floor 12/9; rear 4/floor, 2 brick chimneys, 2 small gable windows; 3-stage tower at front: clock stage with balustrade+urns, open belfry with elliptical arches, lantern with arched louvers, balustrade, dome, spire, ball+weathervane. Photo 1 front viewed.
MATCH: Chosen c4efb5bd score28.6 dist11.4m area260.5m2 14.6x18.0m nearest <=25m, church-sized/form; rejected 2ded90ec 144.4m2 8.2x17.7m narrow (second contributing building/shed-like) at 14.6m. Assumptive, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 14.6m at 19.8deg, v depth 18.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000480"; NAME="Webster Congregational Church"; GERS="c4efb5bd-3745-4ddd-aaab-0487911631ff"
ANG=19.8; EAVE=8.2; TOTAL=22.0; W=14.6; D=18.0
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.35, 0.38, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-71.7158828,43.3299977)
FOOTPRINTS=[
 {'gersId': 'c4efb5bd-3745-4ddd-aaab-0487911631ff', 'version': 4, 'outline': [[-71.7160057, 43.3300517], [-71.7159295, 43.329899], [-71.71576, 43.3299438], [-71.7158362, 43.3300964], [-71.7160057, 43.3300517]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f94f9209d3ed51c09ebe54223faa4540772ff7c9d1ed51c0d6fd63213aaa45403df20703cfed51c04d4233993baa4540bf12a342d0ed51c080434d9940aa4540f94f9209d3ed51c09ebe54223faa4540",-71.7158828,43.3299977)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage 1
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,11.2,axis='v',over=0.35)
    s.walls(-2.6,2.6,-9.0,-5.0,7.0,13.6)  # clock stage
    s.walls(-2.2,2.2,-8.6,-5.4,13.6,16.6)  # belfry stage
    s.walls(-1.7,1.7,-8.3,-5.7,16.6,19.2)  # lantern
    s.pyramid(0,-7.0,1.9,1.9,19.2,20.4); s.cone(0,-7.0,0.55,20.2,TOTAL,seg=8)
    # stage 2
    F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2))
    for t,w in ((0.22,1.15),(0.5,1.9),(0.78,1.15)):
     s.win(F,t,w,0.3,3.0,'door'); s.win(F,t,w,3.05,3.85,'arch')
    s.win(F,0.5,1.5,4.6,7.3,'arch'); s.win(F,0.22,1.05,4.6,7.0,'arch'); s.win(F,0.78,1.05,4.6,7.0,'arch')
    s.win(F,0.5,1.7,8.7,9.6,'disc')
    for seg in (Lf,Rt):
     for i in range(5):
      t=(i+0.5)/5; s.win(seg,t,1.0,1.2,3.7); s.win(seg,t,1.0,4.7,7.2)
    for i in range(4):
     t=(i+0.5)/4; s.win(Bk,t,1.0,1.2,3.7); s.win(Bk,t,1.0,4.7,7.2)
    s.win(Bk,0.38,0.8,8.6,9.8); s.win(Bk,0.62,0.8,8.6,9.8)
    s.win(((2.6,-9.0),(-2.6,-9.0)),0.5,1.5,11.2,12.7,'disc')  # clock
    for seg in (((2.2,-8.6),(-2.2,-8.6)),((-2.2,-5.4),(2.2,-5.4)),((-2.2,-8.6),(-2.2,-5.4)),((2.2,-5.4),(2.2,-8.6))):
     s.win(seg,0.5,2.4,14.0,16.2,'arch')
    for seg in (((1.7,-8.3),(-1.7,-8.3)),((-1.7,-5.7),(1.7,-5.7)),((-1.7,-8.3),(-1.7,-5.7)),((1.7,-5.7),(1.7,-8.3))):
     s.win(seg,0.5,1.3,17.0,18.8,'arch')
    # stage 3
    s.band(-W2,W2,-D2,D2,7.75,8.2,mat='trim',off=0.1); s.band(-2.6,2.6,-9.0,-5.0,13.15,13.6,mat='trim',off=0.09)
    s.band(-2.2,2.2,-8.6,-5.4,16.2,16.6,mat='trim',off=0.09); s.band(-1.7,1.7,-8.3,-5.7,18.85,19.2,mat='trim',off=0.09)
    for u,v in ((-2.6,-9.0),(2.6,-9.0),(-2.6,-5.0),(2.6,-5.0)): s.cone(u,v,0.28,13.6,14.5,mat='trim',seg=8)
    s.rail(((2.6,-9.05),(-2.6,-9.05)),13.6,14.35,n=13); s.rail(((2.2,-8.65),(-2.2,-8.65)),16.6,17.3,n=11)
    s.chimney(-2.2,8.6,6.0,10.6,w=0.8,mat='accent'); s.chimney(2.2,8.6,6.0,10.6,w=0.8,mat='accent')
    s.steps(((W2,-D2),(-W2,-D2)),0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 22.0m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
