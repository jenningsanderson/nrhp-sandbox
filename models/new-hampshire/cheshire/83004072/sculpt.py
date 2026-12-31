#!/usr/bin/env python3
"""Richardson, John, Homestead (83004072), Hancock Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory form) + Photos PDF, cache-cheshire-7. Substantial 2.5-story 5-bay frame clapboarded farmhouse (1798), 6/6 windows, central doorway with sidelights, corner pilasters joining entablature-like cornice across front, 2 inside original brick chimneys, pairs of 9/6 windows in gables; recent small brick 1-story addition on north set back; also north 1.5-story 3-door garage and gambrel-roofed barn. Photo 1 viewed: white gable-front house, dark shutters, 3-bay gable front, long 5-bay side, two brick chimneys.
MATCH: Chosen d276b84a v4 score16.6 dist23.4m area179.2m2; nearest defensible <=25m, stepped footprint fits house plus north addition/garage range. Assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-72.00124060199994, 42.91685430800004].
Frame: u east, v north (ANG=0), explicit dimensions inside footprint outline.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004072"; NAME="Richardson, John, Homestead"; GERS="d276b84a-0490-4b9f-b21e-fbd351e9fff8"
ANG=0.0; EAVE=6.0; TOTAL=9.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.30, 0.19, 0.15, 1]; TEXTURE="clapboard"  # brick chimneys/addition + dark shutters; TEXTURE="clapboard"
ANCHOR=(-72.0010924, 42.9171324)
FOOTPRINTS=[{'gersId': 'd276b84a-0490-4b9f-b21e-fbd351e9fff8', 'version': 4, 'outline': [[-72.0011748, 42.9171153], [-72.0011056, 42.9171198], [-72.0010957, 42.9170379], [-72.0009946, 42.9170445], [-72.001008, 42.9171556], [-72.0010825, 42.9171507], [-72.0010909, 42.9172209], [-72.0011868, 42.9172147], [-72.0011748, 42.9171153]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000014e5773f130052c0a314be0864754540ebf5381d120052c0cdc17d2e64754540a3eab2f3110052c0a4d8767f617545403f9ea74b100052c0043dd4b66175454033c2db83100052c0f0abcd5a65754540448655bc110052c07300b33165754540aff490df110052c0955a947e67754540f6cbcc71130052c08af4914a6775454014e5773f130052c0a314be0864754540",-72.0010924,42.9171324)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.5,5.0,-9.5,1.5,0,EAVE)  # main house, gable front south
    s.roof_gable(-5.5,5.0,-9.5,1.5,EAVE,TOTAL,axis='v',over=0.4)
    # north volumes separated and lowered: brick addition, 3-door garage,
    # gambrel barn (two-tier roof) as distinct masses
    s.walls(-4.6,0.6,1.5,4.8,0,2.9,mat='accent')  # small 1-story brick addition, set back
    s.roof_shed_v(-4.6,0.6,1.5,4.8,3.35,2.95,over=0.2)
    s.win(((-4.6,4.8),(0.6,4.8)),0.5,0.85,0.95,2.45)
    s.walls(-7.0,-1.4,5.2,9.3,0,2.6)  # 1.5-story 3-door garage
    s.roof_gable(-7.0,-1.4,5.2,9.3,2.6,4.3,axis='v',over=0.28)
    s.walls(-0.8,3.6,4.8,9.3,0,2.8)  # gambrel-roofed barn
    s.roof_gable(-0.8,3.6,4.8,9.3,2.8,4.5,axis='v',over=0.3)  # steep lower gambrel slope
    s.roof_gable(0.15,2.65,5.1,9.0,4.35,5.5,axis='v',over=0.15)  # shallow upper slope
    s.win(((-0.8,9.3),(3.6,9.3)),0.5,1.9,0.1,2.5,'door')  # barn door, north gable
    F=((-5.5,-9.5),(5.0,-9.5))  # gable front (photo)
    for u in (-3.6,3.4): s.win(F,(u+5.5)/10.5,1.0,1.0,2.9); s.win(F,(u+5.5)/10.5,1.0,3.9,5.7)
    s.win(F,(-0.2+5.5)/10.5,1.25,0.15,2.95,'door'); s.win(F,(-0.2+5.5)/10.5,1.0,3.9,5.7)
    s.win(F,0.42,0.8,6.8,8.1); s.win(F,0.58,0.8,6.8,8.1)  # paired gable 9/6
    E=((5.0,-9.5),(5.0,1.5))  # long 5-bay side
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(E,t,0.95,1.0,2.9); s.win(E,t,0.95,3.9,5.7)
    W=((-5.5,1.5),(-5.5,-9.5))
    for t in (0.25,0.55,0.85): s.win(W,t,0.95,1.0,2.9); s.win(W,t,0.95,3.9,5.7)
    NW=((-7.0,9.3),(-7.0,5.2))
    for t in (0.2,0.5,0.8): s.win(NW,t,1.1,0.1,2.35,'door')  # 3 garage doors
    s.chimney(-0.2,-6.0,8.2,9.7,w=0.9,mat='accent'); s.chimney(-0.2,0.0,8.2,9.7,w=0.9,mat='accent')  # 2 inside brick chimneys
    s.band(-5.5,5.0,-9.5,1.5,5.68,6.0,mat='trim',off=0.1)  # entablature cornice
    for u in (-5.45,4.95): s.box(u-0.15,u+0.15,-9.66,-9.5,0.2,5.68,mat='trim')  # corner pilasters
    for u in (-3.6,-0.2,3.4):
        for h0,h1 in ((1.0,2.9),(3.9,5.7)):  # shutters both floors (photo)
            s.box(u-0.8,u-0.56,-9.68,-9.52,h0,h1,mat='accent'); s.box(u+0.56,u+0.8,-9.68,-9.52,h0,h1,mat='accent')
    s.steps(F,(-0.2+5.5)/10.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.0m main (north range 3.2/5.4m) from 2.5-story form + photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
