#!/usr/bin/env python3
"""Winks Panorama (80000901), SW of Pinecliffe, Pinecliffe.
Evidence (text+photos): Three-story wood/stone lodge rectangular cropped NW/SW 45deg corners irregular wing, NW main facade three bays SE three bays, stone/shingle sides, gabled roof dormers, first/basement stone, second gallery north/west/south stone piers red timber posts, second gallery+third green wood shingle balloon frame white trim, medium gable corniced eaves three gabled dormers east+west, two native rock chimneys south+northeast, simple flat windows single/double/fixed/double-hung. Photo 1 viewed dark shingle 3-story gable dormer/gallery. Boundary Increase 13001035 same GERS, modelled once here.
MATCH: score38.8 dist1.2m margin36.1; same GERS as 13001035 boundary increase (district) - primary ref here, duplicate flagged. Footprint 17.5x13.5m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=17.5m at -86.3deg, v=13.5m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000901"; NAME='Winks Panorama'; GERS="a059dae7-11dc-4f97-acae-f534c3bcf1e5"
ANG=-86.3; EAVE=8.4; TOTAL=11.2; W=17.5; D=13.5
WALL=[0.3, 0.38, 0.3, 1]; ROOF=[0.25, 0.22, 0.2, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-105.4573537,39.9210304625)
FOOTPRINTS=[
 {'gersId': 'a059dae7-11dc-4f97-acae-f534c3bcf1e5', 'version': 2, 'outline': [[-105.4573136, 39.9210343], [-105.4573209, 39.921121], [-105.4574567, 39.9211143], [-105.4574475, 39.9210047], [-105.4573578, 39.9210091], [-105.457355, 39.9209614], [-105.457287, 39.9209638], [-105.4572911, 39.9210351], [-105.4573136, 39.9210343]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000070143a0445d5ac0447fb273e4f54340bf51e1be445d5ac05454fd4ae7f54340827577f8465d5ac06030c912e7f54340c408e1d1465d5ac02cfb647be3f543408364a659455d5ac0c1e84da0e3f5434060eae74d455d5ac06ff02a10e2f54340b378b130445d5ac063e64c24e2f543401fd0e341445d5ac0ea7b687ae4f54340070143a0445d5ac0447fb273e4f54340",-105.4573537,39.9210304625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+1.5,W2-1.5,-D2+1.2,D2-1.2,0,5.6,mat='accent')
    s.walls(-W2+2.2,W2-2.2,-D2+1.8,D2-1.8,5.6,EAVE)
    s.roof_gable(-W2+2.2,W2-2.2,-D2+1.8,D2-1.8,EAVE,TOTAL,axis='v',over=0.45)
    #STAGE2
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.25,3.4,5.2); s.win(Bk,t,1.1,6.3,7.9); s.win(F,t,1.25,3.4,5.2)
    s.win(Bk,0.5,1.15,2.9,5.2,'door')
    for t in (0.3,0.7): s.win(Lf,t,1.1,3.4,5.2); s.win(Rt,t,1.1,3.4,5.2)
    #STAGE3
    s.roof_shed_v(-W2+1.2,W2-1.2,-D2-0.4,-D2+1.9,5.9,6.5,over=0.15)
    for u in (-6,-3,0,3,6): s.column(u,-D2-0.2,2.9,5.9,0.14,mat='accent')
    s.dormer(-4.5,-D2+2.6,'S',8.7,w=1.25,h=1.35,depth=1.3); s.dormer(0,-D2+2.6,'S',8.7,w=1.25,h=1.35,depth=1.3); s.dormer(4.5,-D2+2.6,'S',8.7,w=1.25,h=1.35,depth=1.3)
    s.dormer(-4.5,D2-2.6,'N',8.7,w=1.25,h=1.35,depth=1.3); s.dormer(4.5,D2-2.6,'N',8.7,w=1.25,h=1.35,depth=1.3)
    s.chimney(W2-2.8,-D2+2.5,7.5,11.8,1.0,mat='accent'); s.chimney(-W2+3,D2-2.5,7.5,11.8,1.0,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.4/total 11.2m three stories inferred; Overture 3.13m rejected.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
