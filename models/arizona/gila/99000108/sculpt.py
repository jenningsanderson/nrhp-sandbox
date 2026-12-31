#!/usr/bin/env python3
"""Perkins Store (99000108), AZ 288, 1.5 mi. SW of Young, Young.
Evidence: Long low one-story tabular sandstone store 72x15 ft, two-foot walls, side-gabled corrugated/tin roof, few double-hung windows east/west (defensive rifle ports), door near NW corner (original NE), sandstone fireplace/chimney north end flanked by rifle ports, later screened woodframe porch. Photos viewed.
MATCH: Nearest candidate dist 10.8m area 153.2m2 vs documented 100m2 + porch/additions; assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.3m at 102.2deg, v depth 8.5m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="99000108"; NAME="Perkins Store"; GERS="b6e5d932-ac06-430c-92a4-6839daae0b7f"
ANG=102.2; EAVE=3.2; TOTAL=4.8; W=22.3; D=8.5
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.55, 0.5, 0.46, 1]; ACCENT=[0.3, 0.24, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-110.961264,34.09596894)
FOOTPRINTS=[{'gersId':'b6e5d932-ac06-430c-92a4-6839daae0b7f','version':1,'outline':[[-110.9612609, 34.0960746], [-110.9613184, 34.0960644], [-110.9612836, 34.0959299], [-110.9613004, 34.0959269], [-110.9612841, 34.0958639], [-110.9611944, 34.0958799], [-110.9612274, 34.0960073], [-110.9612428, 34.0960046], [-110.9612609, 34.0960746]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000001b1b704c85bd5bc0f77c282c4c0c4140c1429c3d86bd5bc0aa2798d64b0c4140980ba6ab85bd5bc0b29a536e470c41406ee81cf285bd5bc041272955470c41408ceabead85bd5bc0faaead44450c41404b46843584bd5bc0006ce5ca450c414039c1edbf84bd5bc0b0d69af7490c4140fd60850085bd5bc0fea1f4e0490c41401b1b704c85bd5bc0f77c282c4c0c4140",-110.961264,34.09596894)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: documented 22 x 4.6 m store inside oversize footprint
    s.walls(-11,11,-2.3,2.3,0,EAVE)
    s.roof_gable(-11,11,-2.3,2.3,EAVE,TOTAL,axis='u',over=0.3)
    s.band(-11,11,-2.3,2.3,0,0.5,mat='trim',off=0.06)  # stone plinth
    F=((-11,2.3),(11,2.3))
    s.win(F,0.07,1.05,0.12,2.5,'door')   # door near corner
    s.win(F,0.38,0.85,1.15,2.45,'rect')  # few windows only
    s.win(F,0.78,0.85,1.15,2.45,'rect')
    s.win(((-11,2.3),(-11,-2.3)),0.5,0.8,1.15,2.4,'rect')
    # north-end sandstone fireplace/chimney flanked by rifle ports
    s.box(10.7,11.65,-0.75,0.75,0,TOTAL+0.75,mat='trim')
    s.box(10.55,11.8,-0.9,0.9,TOTAL+0.55,TOTAL+0.8,mat='accent')
    for v in (-1.55,1.55):
        s.win(((11.02,v-0.3),(11.02,v+0.3)),0.5,0.34,1.55,1.9,'rect')  # rifle port
    for u in (-6.5,0.5,6.5):  # rear rifle ports / small openings
        s.win(((11,-2.3),(-11,-2.3)),(11-u)/22,0.36,1.55,1.92,'rect')
    # later screened woodframe porch, partial width only
    s.box(-3.5,5.5,2.3,4.05,0.08,0.24,mat='trim')
    s.roof_shed_v(-3.7,5.7,2.2,4.25,2.95,2.65,over=0.1)
    [s.column(u,3.9,0.24,2.65,0.07) for u in (-3.3,-0.5,2.3,5.3)]
    s.rail(((-3.5,3.95),(5.5,3.95)),0.24,1.5,n=13)  # screen read
    s.box(-10.15,-9.0,2.3,2.95,0,0.2,mat='trim')  # low step at corner door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 4.8m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
