#!/usr/bin/env python3
"""Weleetka Town Hall and Jail (93000156), Jct. of OK 75 and Seminole, Weleetka.
Evidence: Section 7 + 3 photos viewed: 1910 Romanesque Revival coursed quarry-faced sandstone, originally 80x40ft two-story with 3-story corner tower; 1940 redesign removed 2nd floor + tower upper stories, now one-story gabled (asphalt) with offset one-story gabled entry portal, arched entries with stone voussoirs retained, 8/2 sashes some remaining west, north-end addition. Model is present (1940) form per photos.
MATCH: score 90 point-in-footprint, margin 89.9; footprint 14.5m wide x 43m long incl. north addition (narrower west part) - longer than original 80ft, addition included. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -7.3..7.8m, v -22.9..20.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000156"; NAME='Weleetka Town Hall and Jail'; GERS="b865a6a4-1a39-4b65-9b2f-ea6078a1156c"
ANG=0; EAVE=4.6; TOTAL=7.6
U0=-7.31; U1=7.79; V0=-22.90; V1=20.29
WALL=[0.58, 0.42, 0.32, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-96.13651416,35.33591736)
FOOTPRINTS=[{'gersId': 'b865a6a4-1a39-4b65-9b2f-ea6078a1156c', 'version': 4, 'outline': [[-96.1365876, 35.3357102], [-96.1364284, 35.3357121], [-96.1364344, 35.3360446], [-96.1364827, 35.336044], [-96.1364837, 35.3361009], [-96.1365947, 35.3360995], [-96.1365876, 35.3357102]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000081c2ead9bd0858c081f7448df8aa4140b80f2f3ebb0858c08d2f359df8aa414029835957bb0858c0ab7f6b8203ab4140113eef21bc0858c02e02637d03ab4140f9fb2026bc0858c0fdd3b25a05ab4140a553b2f7bd0858c0da59f44e05ab414081c2ead9bd0858c081f7448df8aa4140",-96.13651416,35.33591736)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,14.0,0,EAVE); s.roof_gable(U0,U1,V0,14.0,EAVE,TOTAL,axis='v',over=0.45)
    s.walls(U0,2.9,14.0,V1,0,4.0); s.roof_gable(U0,2.9,14.0,V1,4.0,6.2,axis='v',over=0.35)
    s.win(Rt,0.12,1.7,0.15,3.1,'arch'); s.win(Rt,0.38,1.5,0.15,3.0,'arch')
    for t in (0.55,0.68,0.8,0.92): s.win(Rt,t,1.0,1.3,3.2)
    for t in (0.15,0.3,0.45,0.6,0.75,0.9): s.win(Lf,t,1.0,1.3,3.2)
    s.win(Bk,0.5,1.6,0.15,3.0,'arch'); s.win(Bk,0.5,0.9,5.2,6.4,'disc')
    s.box(U1-0.1,U1+1.6,-19.5,-15.5,0,3.6,mat='wall')  # offset entry portal, SE
    s.roof_gable(U1-0.1,U1+1.6,-19.5,-15.5,3.6,5.0,axis='u',over=0.3)
    s.win(((U1+1.6,-19.5),(U1+1.6,-15.5)),0.5,1.5,0.15,3.0,'arch')
    s.chimney((U0+U1)/2,-8,6.4,8.0,0.8); s.chimney((U0+U1)/2,6,6.4,8.0,0.8)
    #STAGE5 fix: remove floating fragment, 8/2 sashes, voussoir arches, addition break
    for t in (0.15,0.3,0.45,0.6):  # paired narrow 8/2 sashes, west
        s.win(Lf,t-0.018,0.62,1.3,3.2); s.win(Lf,t+0.018,0.62,1.3,3.2)
    for i in range(5):  # voussoir blocks over east arched entries
        f=i/4; s.box(U1,U1+0.34,-19.5+f*4-0.4,-19.5+f*4+0.4,2.9+0.7*(1-(2*f-1)**2),3.35+0.7*(1-(2*f-1)**2),mat='trim')
    s.band(U0,U1,13.7,14.3,0,4.65,mat='trim',off=0.16)  # break at north addition junction
    s.box(U0,2.9,14.0,V1,3.95,4.25,mat='trim')  # addition coping, lower than original eave
    s.win(Bk,0.5,1.15,4.9,6.1,'arch')  # gable vent, south
    s.steps(((U1+1.6,-19.5),(U1+1.6,-15.5)),0.5,w=2.4,top=0.3,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok2-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
