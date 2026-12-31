#!/usr/bin/env python3
"""Old US Post Office (79003729), 322 Main Ave., Williston.
Evidence read/viewed 2026-12-30: 1915 Neoclassical Revival limestone-sheathed brick post office, rectangular two-story five bays wide x four deep, recessed three central facade bays with four colossal Composite columns, pilasters, deeply recessed windows, elaborate entablature with dentils/rosettes/medallions, flat roof. Photo viewed.
Match: assumptive: nearest merged footprint 11.3m score 28.7; building volume in north lobe by bay/dimension convergence; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
judge gate), stage-5 fix of judge largest discrepancy; re-judge pending, no self-judging."""
import math, sys
from pathlib import Path
REF='79003729'; NAME='Old US Post Office'; GERS='59c33284-827c-4010-86c1-35716bdb8e90'
ANG=0; EAVE=9.2; TOTAL=10.2
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.7, 0.66, 0.58, 1]; TEXTURE='stone'
ANCHOR=(-103.62516659285714,48.146750425)
FOOTPRINTS=[
 {"gersId": '59c33284-827c-4010-86c1-35716bdb8e90', "version": 2, "outline": [[-103.6251012, 48.1471931], [-103.6253599, 48.1471791], [-103.6253466, 48.1470697], [-103.6252549, 48.1470747], [-103.6252407, 48.1469586], [-103.6253272, 48.1469539], [-103.6253236, 48.1469248], [-103.6253852, 48.1469214], [-103.6253777, 48.1468613], [-103.6254501, 48.1468572], [-103.6254394, 48.1467726], [-103.6251888, 48.1467867], [-103.6251438, 48.1464304], [-103.6251935, 48.1464276], [-103.6251868, 48.1463746], [-103.6250989, 48.1463795], [-103.6251013, 48.1463987], [-103.6249292, 48.1464085], [-103.6249558, 48.1464557], [-103.6250072, 48.1464532], [-103.6250314, 48.1466692], [-103.625004, 48.1466706], [-103.6250069, 48.1466953], [-103.6250426, 48.1466935], [-103.6250586, 48.1468312], [-103.6250216, 48.1468331], [-103.6250259, 48.1468698], [-103.6250618, 48.1468679], [-103.6251012, 48.1471931]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001d0000002fac76a801e859c033593739d7124840b6ae87e505e859c0ce93c6c3d61248408ceabead05e859c0c4dd0f2ed31248407bca202d04e859c0d5480158d312484034a891f103e859c0d76e168acf1248402753605c05e859c08442a962cf124840b0da464d05e859c0557c8d6ece124840c159a54f06e859c0900a0852ce1248407449303006e859c02646e059cc124840ea31db5f07e859c050977b37cc1248405028fa3207e859c07579ce71c9124840d574e21703e859c06ffe15e8c91248400513245b02e859c0f291393bbe124840fe0a992b03e859c0ab9dbc23be12484004f97e0f03e859c088fb2367bc124840ff10d19e01e859c005a73e90bc124840f90be2a801e859c0a5564e31bd12484030140bd7fee759c09fad8383bd124840839c9c46ffe759c009e8740fbf124840eef0321e00e859c081327cfabe124840477eb38300e859c04daa6c0ec6124840a1f7c61000e859c071242b1ac61248408fd1f01c00e859c00bfd5de9c6124840d666adb200e859c0948444dac61248405945c9f500e859c02704615dcb124840cad2985a00e859c0333c516dcb124840cae9a16c00e859c091e22da1cc124840a63e350301e859c085aa3d91cc1248402fac76a801e859c033593739d7124840',-103.62516659285714,48.146750425)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    # Stage-5: 5x4-bay block proportions (was over-deep in merged footprint)
    s.walls(X(0.18),X(0.55),Y(0.845),Y(0.995),0,EAVE)
    s.box(X(0.18),X(0.55),Y(0.845),Y(0.995),EAVE,EAVE+0.5,mat='roof')

def identity(s):
    s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),0.100,1.15,1.2,3.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),0.300,1.15,1.2,3.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),0.500,1.15,1.2,3.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),0.700,1.15,1.2,3.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),0.900,1.15,1.2,3.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),0.100,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),0.300,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),0.500,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),0.700,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),0.900,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.845)),(X(0.55),Y(0.845))),0.125,1.15,1.2,3.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.845)),(X(0.55),Y(0.845))),0.375,1.15,1.2,3.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.845)),(X(0.55),Y(0.845))),0.625,1.15,1.2,3.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.845)),(X(0.55),Y(0.845))),0.875,1.15,1.2,3.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.845)),(X(0.55),Y(0.845))),0.125,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.845)),(X(0.55),Y(0.845))),0.375,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.845)),(X(0.55),Y(0.845))),0.625,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.845)),(X(0.55),Y(0.845))),0.875,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.55),Y(0.995)),(X(0.18),Y(0.995))),0.125,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.55),Y(0.995)),(X(0.18),Y(0.995))),0.375,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.55),Y(0.995)),(X(0.18),Y(0.995))),0.625,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.55),Y(0.995)),(X(0.18),Y(0.995))),0.875,1.15,5.2,7.8,"rect",mat='roof')
    s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),0.5,1.6,0.15,3.6,"door")

def finish(s):
    s.column(X(0.165),Y(0.875),0,8.4,0.34)
    s.column(X(0.165),Y(0.917),0,8.4,0.34)
    s.column(X(0.165),Y(0.958),0,8.4,0.34)
    s.column(X(0.165),Y(0.99),0,8.4,0.34)
    s.band(X(0.18),X(0.55),Y(0.845),Y(0.995),8.35,9.25,mat='trim',off=0.12)
    s.band(X(0.18),X(0.55),Y(0.845),Y(0.995),0,0.7,mat='trim',off=0.06)
    s.steps(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),0.5,w=3.0,top=0.6,n=3)

def stage5_fix(s):
    # Stage-5 fix: colossal columns with bases/capitals, projecting entablature/dentils, recessed triple-window central bays
    for f in (0.875,0.917,0.958,0.99):
        s.column(X(0.15),Y(f),0.35,8.35,0.46)
        s.box(X(0.13),X(0.17),Y(f)-0.55,Y(f)+0.55,0,0.4,mat='trim')
        s.box(X(0.13),X(0.17),Y(f)-0.58,Y(f)+0.58,8.3,8.65,mat='trim')
    s.box(X(0.125),X(0.205),Y(0.835),Y(1.005),8.6,9.35,mat='trim')
    s.box(X(0.14),X(0.19),Y(0.85),Y(0.99),8.85,9.15,mat='accent')
    for i in range(11):
        f=0.855+i*0.0135
        s.box(X(0.135),X(0.175),Y(f)-0.16,Y(f)+0.16,8.32,8.6,mat='trim')
    for f in (0.855,0.896,0.938,0.98):
        s.box(X(0.165),X(0.195),Y(f)-0.28,Y(f)+0.28,0.7,8.35,mat='trim')
    s.box(X(0.17),X(0.56),Y(0.83),Y(0.87),8.6,9.35,mat='trim')
    s.box(X(0.17),X(0.56),Y(0.98),Y(1.01),8.6,9.35,mat='trim')
    for f in (0.24,0.34,0.44,0.54):
        s.box(X(f)-0.28,X(f)+0.28,Y(0.825),Y(0.865),0.7,8.6,mat='trim')
    for t in (0.4,0.5,0.6):
        s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),t,0.95,5.1,7.9,"rect",mat='roof')
        s.win(((X(0.18),Y(0.995)),(X(0.18),Y(0.845))),t,0.95,1.1,3.9,"rect",mat='roof')

def build():
    s=make(); massing(s); identity(s); finish(s); stage5_fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.2m, total 10.2m from Section 7/photo proportions; Overture height 6.55m.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
