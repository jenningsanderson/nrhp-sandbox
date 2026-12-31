#!/usr/bin/env python3
"""Central City Opera House (73000474), Eureka St., Central City.
Evidence (text+photos): Renaissance Revival stone opera house walls 4ft stone brick near roof, north facade double-pitched shed/false mansard flanked two hipped roofs boxed cornices OPERA HOUSE lettering (not modelled), hooded oculus vent crown, symmetrical facade four arched 4/4 windows balcony level radiating voussoirs, curved wooden balcony center brackets balustrade, two centered double-door entrances lunettes Roman arch vaults, side wing double doors segmental arches, west windowless stone wall fire doors balconies/stairs, east two long fire balconies. Photo 1 viewed confirms mansard center, oculus, balcony, arched doors.
MATCH: score115 name-sim1 point-in dist0; footprint 35.3x17.0m includes wings/courtyard L addition, main hall modelled full width flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=35.3m at 46.7deg, v=17.0m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000474"; NAME='Central City Opera House'; GERS="794baa8a-f305-41a3-bf92-e8ad64552c25"
ANG=46.7; EAVE=8.6; TOTAL=12.4; W=35.3; D=17.0
WALL=[0.52, 0.47, 0.4, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="stone"
ANCHOR=(-105.51363968000001,39.801154780000005)
FOOTPRINTS=[
 {'gersId': '794baa8a-f305-41a3-bf92-e8ad64552c25', 'version': 2, 'outline': [[-105.5134081, 39.801211], [-105.5135528, 39.8013149], [-105.5137127, 39.801185], [-105.513835, 39.8010836], [-105.5136898, 39.8009794], [-105.5134081, 39.801211]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000019c0a5addb605ac0051901158ee643403b31900cde605ac015a6947c91e643408d823babe0605ac0db85e63a8de64340922232ace2605ac054ae4be889e643407bd22e4be0605ac086e2337e86e6434019c0a5addb605ac0051901158ee64340",-105.51363968000001,39.801154780000005)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,-W2+9,-D2,D2,EAVE,10.6,3.5,over=0.4); s.roof_hip(W2-9,W2,-D2,D2,EAVE,10.6,3.5,over=0.4)
    s.roof_shed_v(-9,9,-D2,D2,12.4,9.2,over=0.4)
    #STAGE2
    for t in (0.18,0.4,0.6,0.82): s.win(F,t,1.35,4.7,7.6,'arch')
    for t in (0.14,0.42,0.58,0.86): s.win(F,t,1.7,0.15,3.6,'door')
    s.win(F,0.5,1.5,9.7,11.2,'disc')
    #STAGE3
    s.box(-6,6,D2,D2+1.5,4.35,4.6,mat='trim')
    for u in (-5.5,-2.8,0,2.8,5.5): s.column(u,D2+1.35,0.2,4.35,0.13)
    s.rail(((-6,D2+1.45),(6,D2+1.45)),4.6,5.55,n=20)
    s.band(-W2,W2,-D2,D2,8.15,8.65,mat='trim',off=0.14)
    s.box(-W2-1.3,-W2,-4,4,4.3,4.55,mat='trim'); s.rail(((-W2-1.25,-4),(-W2-1.25,4)),4.55,5.45,n=14)
    s.box(W2,W2+1.3,-4,4,4.3,4.55,mat='trim'); s.rail(((W2+1.25,-4),(W2+1.25,4)),4.55,5.45,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6/total 12.4m inferred tall hall+mansard from photo.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
