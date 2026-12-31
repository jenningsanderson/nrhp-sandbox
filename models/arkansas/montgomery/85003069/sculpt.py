#!/usr/bin/env python3
"""Reeves-Melson House (85003069), SE of Montgomery adjacent to branch of Mazarn Creek, Bonnerdale.
Evidence: Reeves-Melson House (c.1882 log pen + c.1888 frame pen, dogtrot): facing west on stone piers, gable tin roof (replaced wood shake 1940) slope extending west as porch roof over full facade, turned porch posts (not original); north log pen 18x16 ft hewn pine dovetail, centred batten door + 4/4 window north of door, exterior gable-end (north) chimney; south frame/weatherboard pen 18x16 ft, two symmetrical 4/4 windows, south gable 4/4 window, former exterior stone chimney dismantled 1940s; open central hall with stair; rear (east) lean-to additions to both pens (frame + vertical plank kitchen). Section 7 read; B&W photos viewed (west front, north stone chimney).
MATCH: score 90.0 point-in-footprint, area 161.5 m2, margin 90; footprint includes pens+hall+lean-tos. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.3m at 16.4deg, v depth 15.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003069"; NAME="Reeves-Melson House"; GERS="b21169ec-20e5-4b40-b1fd-922f1c7dd933"
ANG=16.4; EAVE=3.4; TOTAL=5.8; W=10.3; D=15.8
WALL=[0.66, 0.56, 0.44, 1]; ROOF=[0.6, 0.58, 0.54, 1]; ACCENT=[0.4, 0.34, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-93.41045363,34.4360171)
FOOTPRINTS=[{'gersId': 'b21169ec-20e5-4b40-b1fd-922f1c7dd933', 'version': 4, 'outline': [[-93.4105314, 34.4360725], [-93.4104832, 34.4359359], [-93.4103758, 34.4359617], [-93.4104241, 34.4360983], [-93.4105314, 34.4360725]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ca3e7e25465a57c0ad174339d1374140ade3535b455a57c07fd360bfcc3741407804dc98435a57c07fe7cd97cd37414060bf7163445a57c0ac2bb011d2374140ca3e7e25465a57c0ad174339d1374140",-93.41045363,34.4360171)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
Nseg=((-W2,D2),(W2,D2)); Sseg=((W2,-D2),(-W2,-D2)); Wseg=((-W2,-D2),(-W2,D2)); Eseg=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    # two pens N/S, open hall centre, lean-tos east, porch west
    s.walls(-2.5,2.2,2.0,D2,0,EAVE); s.walls(-2.5,2.2,-D2,-2.0,0,EAVE)
    s.walls(2.2,W2,-D2,D2,0,2.7)
    s.roof_gable(-W2,2.6,-D2,D2,EAVE,TOTAL,axis='v',over=0.5)
    s.roof_shed_u(2.2,W2,-D2,D2,3.6,2.7)
    # Stage 2
    s.win(((-2.5,D2),(-2.5,2.0)),0.55,1.1,0.2,2.6,'door'); s.win(((-2.5,D2),(-2.5,2.0)),0.22,0.9,1.2,2.7)
    for t in (0.3,0.7): s.win(((-2.5,-2.0),(-2.5,-D2)),t,0.9,1.2,2.7)
    s.win(Nseg,0.5,0.9,1.2,2.7); s.win(Sseg,0.3,0.9,1.2,2.7)
    for t in (0.25,0.75): s.win(Eseg,t,0.9,1.1,2.4)
    # Stage 3
    for v in (-D2+0.5,-D2/2,0,D2/2,D2-0.5): s.column(-W2+0.3,v,0,3.1,0.09)
    s.box(-W2,-2.5,-D2,D2,0,0.3,mat='trim')  # porch deck
    s.chimney(0,D2+0.35,0,6.2,1.2)  # north exterior stone chimney
    s.band(-2.5,2.2,2.0,D2,1.6,1.75,mat='accent',off=0.05)  # log-pen chink band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text PDF photo pages (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
