#!/usr/bin/env python3
"""National Woodenware Company Superintendent's Residence (82002929), SW Elm St. and Ione Ave., Hill City.
Evidence: 1910 superintendent residence: rectangular 1.5-storey clapboard, gable roof/boxed cornice/gable returns, two interior brick chimneys, three pedimented dormers east + central dormer west, Tuscan pedimented portico/sunburst sheltering principal entrance offset west on north facade, elevated veranda Tuscan columns/turned balustrade east+south. Photo viewed (veranda, dormers).
MATCH: chosen candidate idx0 score 90.0 dist 0.0m area 139.1m2 margin_vs_other 73.2 sources OpenStreetMap,Microsoft ML Buildings name=None; footprint 16.0x9.8m at 90deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 16.0m at 90deg, v depth 9.8m, centre offset (-1.93,0.01).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002929"; NAME="National Woodenware Company Superintendent's Residence"; GERS="a9052fd1-a649-4af9-a59d-1dd4b214a945"
ANG=90; EAVE=5.0; TOTAL=8.4; W=16.0; D=9.8; CU=-1.93; CV=0.01
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.6, 0.52, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-93.59443068,46.99295293)
FOOTPRINTS=[{'gersId': 'a9052fd1-a649-4af9-a59d-1dd4b214a945', 'version': 2, 'outline': [[-93.5944893, 46.992863], [-93.5943661, 46.9928655], [-93.5943714, 46.9929879], [-93.5944304, 46.9929867], [-93.5944313, 46.9930079], [-93.5944956, 46.9930066], [-93.5944893, 46.992863]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009b54d91c0c6657c048348122167f474078561c180a6657c0d1e97937167f4740602b572e0a6657c070e93d3a1a7f4740e2efcd250b6657c076ee2c301a7f4740004e94290b6657c0b79503e21a7f47406be745370c6657c028db1bd71a7f47409b54d91c0c6657c048348122167f4740",-93.59443068,46.99295293)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+1.8,W2-0.8,-D2+1.6,D2,0,EAVE); s.roof_gable(-W2+1.8,W2-0.8,-D2+1.6,D2,EAVE,TOTAL,axis='u',over=0.4)  # u=north
    # Stage 2: openings/features
    s.win(Rt,0.38,1.25,1.1,3.7,'door')  # north entrance offset west
    for seg in (F,Bk):
        for t in (0.3,0.55,0.8): s.win(seg,t,1.0,1.5,3.8)
    for t in (0.3,0.7): s.win(Lf,t,1.0,1.5,3.8); s.win(Rt,t,1.0,1.5,3.8)
    # Stage 3: materials/refinement
    # veranda east (-v) + south (-u)
    s.box(-W2+1.8,W2-0.8,-D2,-D2+1.6,0.9,1.15,mat='trim'); s.box(-W2,-W2+1.8,-D2,D2,0.9,1.15,mat='trim')
    s.box(-W2+1.8,W2-0.8,-D2,-D2+1.6,3.9,4.15,mat='roof'); s.box(-W2,-W2+1.8,-D2,D2,3.9,4.15,mat='roof')
    for u in (-5,-2,1,4,7): s.column(u,-D2+0.35,1.15,3.9,0.14,mat='trim')
    for v in (-3,0,3): s.column(-W2+0.35,v,1.15,3.9,0.14,mat='trim')
    s.rail(((-W2+1.8,-D2+0.35),(W2-0.8,-D2+0.35)),1.15,2.05,n=13)
    for u in (-4,0,4): s.dormer(u,-D2+1.9,'W',5.15,w=1.25,h=1.35,depth=1.7)  # east dormers
    s.dormer(0,D2-0.3,'E',5.15,w=1.25,h=1.35,depth=1.7)  # west dormer
    for u in (-3.5,3.5): s.chimney(u,0.8,6.6,9.1,0.68)
    for v in (-2.2,-0.4): s.column(W2-0.35,v,1.0,4.1,0.16,mat='trim')
    s.pyramid(W2-0.4,-1.3,0.8,1.5,4.1,5.0,mat='roof'); s.steps(Rt,0.38,w=1.8,top=1.0,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 8.4m from nomination form + photo proportion; Overture height 5.472409248352051 noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
