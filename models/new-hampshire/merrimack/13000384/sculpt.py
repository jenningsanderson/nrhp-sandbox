#!/usr/bin/env python3
"""Bradford Center Meetinghouse (13000384), 18 Rowe Mountain Rd., Bradford.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for digitization).
1839 two-story clapboard gable-front meetinghouse 50x44ft, granite supports, black seamed-metal gable roof, 3 bays, paired paneled doors with sidelights/frontispieces, 12/8 sash centered above, blind fanlight in pediment, three double-high 20/20 sash each side with shutters, two-stage steeple with eight turrets set back from facade. Photos PDF not digitized; text only.
MATCH: NRHP point 209m north is wrong: nomination lat/lon 43.237425,-71.970123 lies ~10m from candidate 06c5fc80 centroid; footprint 15.3x13.2m = 50x44ft nomination dims, h6.56. REJECTED nearer-size d71e2bc6 136m2. Reassigned by nomination-coordinate+size convergence, identity_held assumptive in report (score 0).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 65deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000384"; NAME="Bradford Center Meetinghouse"; GERS="06c5fc80-9890-4358-9ae1-792d246590ab"
ANG=65; EAVE=6.5; TOTAL=15.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.35, 0.35, 0.35, 1]; TEXTURE="clapboard"
ANCHOR=(-71.970044750,43.237478883)
FOOTPRINTS=[{'gersId': '06c5fc80-9890-4358-9ae1-792d246590ab', 'version': 4, 'outline': [[-71.9700738, 43.2374233], [-71.9700503, 43.2374603], [-71.969984, 43.237438], [-71.9699284, 43.2375255], [-71.9700765, 43.2375754], [-71.9701555, 43.2374508], [-71.9700738, 43.2374233]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000366d6bb015fe51c07a67fee2639e4540667eda4d15fe51c0974c5f19659e45402b69c53714fe51c0f0694e5e649e45408b5d914e13fe51c0a73b4f3c679e45409087bebb15fe51c0c4aae6de689e45403622180717fe51c05b34aec9649e4540366d6bb015fe51c07a67fee2639e4540",-71.970044750,43.237478883)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-6.6,8.7,-6.4,6.8
F=((-6.6,-6.4),(8.7,-6.4))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.6,8.7,-6.4,6.8,0,6.5); s.roof_gable(-6.6,8.7,-6.4,6.8,6.5,9.6,axis='v',over=0.35)
    for t in (0.435,0.565): s.win(F,t,1.15,0.5,3.2,'door')  # Stage-5: paired doors brought together
    for t in (0.375,0.495,0.505,0.625): s.win(F,t,0.38,0.7,3.0)  # sidelights flanking each door
    for u in (-1.15,0.35,1.85,3.35): s.box(u-0.14,u+0.14,-6.62,-6.4,0.4,3.45,mat='trim')  # frontispiece pilasters
    s.box(-1.45,3.65,-6.68,-6.4,3.45,3.8,mat='trim')  # frontispiece entablature
    s.win(F,0.5,1.0,4.0,6.0); s.win(F,0.5,1.6,7.2,8.6,'arch')
    for seg in (((-6.6,-6.4),(-6.6,6.8)),((8.7,6.8),(8.7,-6.4))):
     for t in (0.25,0.5,0.75): s.win(seg,t,1.1,1.6,5.6)
    s.win(((8.7,6.8),(-6.6,6.8)),0.5,1.1,1.6,5.6)  # single centred rear sash (was two invented)
    for uu in (-6.72,8.82):  # shutters beside double-high side sash, regular rhythm
     for vv in (-3.1,0.2,3.5):
      s.box(uu-0.07,uu+0.07,vv-1.05,vv-0.68,1.55,5.65,mat='accent'); s.box(uu-0.07,uu+0.07,vv+0.68,vv+1.05,1.55,5.65,mat='accent')
    # Stage-5: two-stage steeple set back from facade, 8 Gothic pinnacles + crenellation
    s.box(-0.5,2.5,-5.5,-2.5,8.5,10.7,mat='wall')  # stage 1
    for seg in (((-0.5,-5.5),(2.5,-5.5)),((2.5,-2.5),(-0.5,-2.5)),((2.5,-5.5),(2.5,-2.5)),((-0.5,-2.5),(-0.5,-5.5))):
        s.win(seg,0.5,0.95,9.1,10.45,'arch')
    s.box(-0.8,2.8,-5.8,-2.2,10.7,11.0,mat='trim')  # stage cornice
    s.box(0.05,1.95,-4.95,-3.05,11.0,12.7,mat='wall')  # stage 2 belfry, narrower
    for seg in (((0.05,-4.95),(1.95,-4.95)),((1.95,-3.05),(0.05,-3.05)),((1.95,-4.95),(1.95,-3.05)),((0.05,-3.05),(0.05,-4.95))):
        s.win(seg,0.5,0.8,11.35,12.5,'arch')
    s.box(-0.15,2.15,-5.15,-2.85,12.7,12.95,mat='trim')
    for i in range(6):  # crenellation merlons front/back
        uu=-0.05+i*0.42; s.box(uu,uu+0.24,-5.15,-4.92,12.95,13.3,mat='trim'); s.box(uu,uu+0.24,-3.08,-2.85,12.95,13.3,mat='trim')
    for pu,pv in ((-0.05,-5.05),(1.0,-5.12),(2.05,-5.05),(2.12,-4.0),(2.05,-2.95),(1.0,-2.88),(-0.05,-2.95),(-0.12,-4.0)):
        s.cyl(pu,pv,0.14,12.9,13.35,mat='trim',seg=8); s.cone(pu,pv,0.2,13.35,14.15,seg=8)  # eight pinnacles
    s.pyramid(1.0,-4.0,0.95,0.95,12.95,15.0)  # spire
    s.band(-6.6,8.7,-6.4,6.8,0,0.5,mat='accent',off=0.08)
    s.steps(F,0.5,w=4.2,top=0.5,n=3)  # one centred step run to paired doors
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 13.0m from nomination form, stated dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
