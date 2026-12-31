#!/usr/bin/env python3
"""Huddleston Store and McKinzie Store (84000007), AR 88, Pine Ridge.
Evidence: Huddleston Store (1912, larger) + McKinzie Store (1904, smaller, moved 1972 to north side of Huddleston, joined by rear addition): two one-story frame general stores, board-and-batten, steep tin/metal gable roofs, false fronts (Huddleston siding false front not above ridge, McKinzie stepped), full front porches with tin shed roofs (Huddleston on four square posts), double-door centre entrance flanked by pairs of double-hung windows (Huddleston), single panelled door flanked by one window each side (McKinzie), signage on false front/porch (lettering not modelled), rear lean-to feed room, stone/cinder foundation. Section 7 read; B&W photo of Huddleston front viewed.
MATCH: score 0.0, dist 218.2 m from NRHP point (point ~220 m west, erroneous), area 267.0 m2, named 'Lum and Abner Museum and Gift Shop' in Overture/OSM; museum address 4562 AR-88 coordinate (34.582985,-93.902598) falls on this footprint - name/address convergence, identity_held. Unnamed 248 m2 building 45 m north rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.7m at -5.1deg, v depth 17.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000007"; NAME="Huddleston Store and McKinzie Store"; GERS="261356cd-e0cb-4f2f-8024-80d18618d9b2"
ANG=-5.1; EAVE=4.0; TOTAL=6.8; W=19.7; D=17.8
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.35, 0.28, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-93.90265562,34.58308135)
FOOTPRINTS=[{'gersId': '261356cd-e0cb-4f2f-8024-80d18618d9b2', 'version': 2, 'outline': [[-93.9025868, 34.5831486], [-93.9026348, 34.5831521], [-93.9026391, 34.5831126], [-93.902707, 34.5831176], [-93.9027096, 34.5830943], [-93.9027405, 34.5830966], [-93.902743, 34.5830734], [-93.9027632, 34.5830749], [-93.9027713, 34.5830004], [-93.9025577, 34.5829847], [-93.9025501, 34.5830548], [-93.9025708, 34.5830563], [-93.9025491, 34.5830913], [-93.9025868, 34.5831486]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e00000048f36cfbc37957c0a6da029da44a4140d18ec0c4c47957c0ff0b5fbaa44a4140d1a5c9d6c47957c05971056fa34a4140b3b794f3c57957c06bdcf698a34a414041727cfec57957c0f47d82d5a24a414094111780c67957c053b4cde8a24a4140596c938ac67957c072153026a24a414011024ddfc67957c02a4fc532a24a41401d514601c77957c008c7d1c19f4a414031105f81c37957c0c0481e3e9f4a414019a07e61c37957c04ee3288aa14a4140c61451b8c37957c0071dbe96a14a414031e24c5dc37957c0830a58bca24a414048f36cfbc37957c0a6da029da44a4140",-93.90265562,34.58308135)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
Nseg=((-W2,D2),(W2,D2)); Sseg=((W2,-D2),(-W2,-D2)); Wseg=((-W2,-D2),(-W2,D2)); Eseg=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    # larger Huddleston west, smaller McKinzie east, joined rear
    s.walls(-W2,1.5,-D2+2.2,D2,0,EAVE); s.roof_gable(-W2,1.5,-D2+2.2,D2,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(1.5,W2,-D2+2.2,D2-1.5,0,3.6); s.roof_gable(1.5,W2,-D2+2.2,D2-1.5,3.6,6.0,axis='v',over=0.35)
    # Stage 2
    s.win(( (1.5,-D2+2.2),(-W2,-D2+2.2)),0.5,2.0,0.2,2.9,'door')
    for t in (0.16,0.3,0.7,0.84): s.win(((1.5,-D2+2.2),(-W2,-D2+2.2)),t,1.0,1.2,2.9)
    s.win(((W2,-D2+2.2),(1.5,-D2+2.2)),0.5,1.2,0.2,2.8,'door')
    for t in (0.2,0.8): s.win(((W2,-D2+2.2),(1.5,-D2+2.2)),t,1.0,1.2,2.8)
    # Stage 3
    # false fronts + full porches south
    s.walls(-W2,1.5,-D2+2.2,-D2+2.35,EAVE,6.2,sides='S')
    s.walls(1.5,W2,-D2+2.2,-D2+2.35,3.6,5.6,sides='S')
    s.box(-W2+0.6,1.5,-D2+2.2,-D2+2.32,4.6,5.8,mat='accent')  # sign band, lettering not modelled
    s.roof_shed_v(-W2,W2,-D2,-D2+2.2,3.0,3.5)
    for u in (-W2+0.6,-4,0.8,4.5,W2-0.6): s.column(u,-D2+0.3,0,3.0,0.1)
    s.box(-W2+1,0,D2,D2+0.01,0,0.01,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 6.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text PDF photo pages (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
