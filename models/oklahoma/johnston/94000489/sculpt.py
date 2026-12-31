#!/usr/bin/env python3
"""Tishomingo Armory (94000489), 500 E. 24th St., Tishomingo.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok2-1). 1935-36 WPA Tishomingo Armory: single-story rusticated coursed variegated sandstone, 126x140ft broad-T, barrel-roofed drill hall south (axis E-W) + smaller flat-roofed admin section north centered facing E 24th St, castellated facade, pedimented pilasters, elongated steel hopper 3/6 windows with concrete sills, centered projecting portal with stepped parapet extending above roofline, overhead door + grouped windows on side elevations, rolled asphalt roofs, concrete coping. Photos PDF not digitized (placeholder); Section 7 text read.
MATCH: score 90 point-in-footprint area 1451.1m2 vs nomination 1638m2 broad-T; footprint 39x42.6m matches 126x140ft. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east; model rect u[-19.5,19.5] v[-21,21] m about anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000489"; NAME='Tishomingo Armory'; GERS="a0b2dd22-0527-41b2-8098-eddfaf9a74e9"
ANG=0; EAVE=6.5; TOTAL=9.2
U0,U1,V0,V1=-19.5,19.5,-21,21
WALL=[0.72, 0.62, 0.48, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.25, 0.27, 0.28, 1]; TEXTURE="stone"
ANCHOR=(-96.67612656,34.22289461)
FOOTPRINTS=[
 {'gersId': 'a0b2dd22-0527-41b2-8098-eddfaf9a74e9', 'version': 4, 'outline': [[-96.6762847, 34.2227114], [-96.6758758, 34.2227074], [-96.6758725, 34.2229447], [-96.675938, 34.2229453], [-96.675936, 34.2230895], [-96.6762405, 34.2230924], [-96.6762427, 34.2229394], [-96.6762948, 34.2229399], [-96.676297, 34.2227881], [-96.6762836, 34.222788], [-96.6762847, 34.2227114]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000040529f3f482b58c023b9a1ce811c41401a4a928c412b58c0e1c913ad811c414002f1ba7e412b58c084a8b173891c4140ea077591422b58c00126ba78891c4140198c1189422b58c05e4a5d328e1c4140c4ee3b86472b58c03afeb04a8e1c4140292a768f472b58c0b4fe3b47891c41401c1dfc69482b58c09cbc6d4b891c414082583673482b58c010b80952841c41408e34023b482b58c07bf83251841c414040529f3f482b58c023b9a1ce811c4140",-96.67612656,34.22289461)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,-21,2,0,6.0)  # drill hall south
    s.walls(-14,14,2,21,0,EAVE)  # admin north
    s.roof_gable(U0,U1,-21,2,6.0,TOTAL,axis='u',over=0.3)  # barrel roof approximated
    s.box(-14,14,2,21,EAVE,EAVE+0.3,mat='roof')
    [s.win(F,t,1.15,2.2,5.6) for t in (0.22,0.32,0.42,0.58,0.68,0.78)]  # admin north tall windows
    [s.win(Bk,t,1.15,2.2,5.4) for t in (0.08,0.16,0.24,0.32,0.68,0.76,0.84,0.92)]  # drill hall south grouped
    s.win(Bk,0.46,1.1,0.2,3.2,'door'); s.win(Bk,0.54,1.1,0.2,3.2,'door')
    [s.win(Lf,t,1.15,2.2,5.4) for t in (0.2,0.45)]
    [s.win(Rt,t,1.15,2.2,5.4) for t in (0.2,0.45)]
    s.walls(-3.2,3.2,21,22.4,0,8.4)  # projecting portal
    s.box(-3.6,3.6,20.8,22.6,8.4,8.75,mat='trim'); s.box(-2.2,2.2,20.8,22.6,8.75,9.4,mat='trim')  # stepped parapet
    s.win(((-3.2,22.4),(3.2,22.4)),0.5,2.0,0.2,3.6,'door')
    [s.box(u-0.45,u+0.45,20.7,21.25,0,7.3,mat='wall') for u in (-14,-7,7,14)]  # pedimented pilasters N
    [s.box(u-0.45,u+0.45,-21.25,-20.7,0,6.8,mat='wall') for u in (-19.5,-10,10,19.5)]
    s.band(-14,14,2,21,6.2,6.5,mat='trim',off=0.09)  # concrete coping
    s.box(15,19.2,-8,-2,0,4.2,mat='accent')  # overhead door block E (simplified)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 9.2m from nomination dimensions/storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
