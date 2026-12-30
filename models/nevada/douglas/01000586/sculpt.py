#!/usr/bin/env python3
"""Gale, Lena N., Cabin (726 Cedar St., Zephyr Cove).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1940 Rustic 1-story peeled pine-log cabin, granite foundation, steep side-gable brown shingle roof enclosing loft, saddle-notched corners, casements with window boxes, full-width log porch N gable end, west deck, gabled dormer (Photos 1-2).
MATCH: ASSUMPTIVE <=25m: b70d5e34 113.7m2 at 19.6m chosen by cabin size; rejected 66179f91 297.2m2 12-vert complex at 18.3m as oversize/merged. Chosen GERS b70d5e34-c36f-45d8-90b3-d697301d30f8 v1, 113.7 m2,
dist 19.6 m, score 20.4, sources ['Esri Community Maps'], evidence ['dist 19.6m'].
Anchor = footprint ring vertex-mean (-119.94993935, 39.00349815), never NRHP point.
Frame u at -41 deg (footprint long axis), front -v. Heights eave 3.0 /
total 5.4 m from text/photos/Overture height None.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="01000586"; NAME="Gale, Lena N., Cabin"; GERS="b70d5e34-c36f-45d8-90b3-d697301d30f8"
ANG=-41; EAVE=3.0; TOTAL=5.0
WALL=[0.42,0.29,0.17,1]; ROOF=[0.32, 0.22, 0.16, 1]; ACCENT=[0.45,0.44,0.42,1]; TEXTURE="clapboard"
ANCHOR=(-119.94993935, 39.00349815)
FOOTPRINTS=[
 {'gersId': 'b70d5e34-c36f-45d8-90b3-d697301d30f8', 'version': 1, 'outline': [[-119.9498512, 39.0034942], [-119.9499552, 39.0035659], [-119.9500275, 39.0035021], [-119.9499235, 39.0034304], [-119.9498512, 39.0034942]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003f04b05ccafc5dc0e35c797f72804340922ae510ccfc5dc0bef0efd8748043403eb32440cdfc5dc0d17bbec172804340eb8cef8bcbfc5dc0f6e74768708043403f04b05ccafc5dc0e35c797f72804340",-119.94993935,39.00349815)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: porch moved to north gable end (+u), roof lowered, log identity.
    # Match remains assumptive (19.6 m) - flagged, not re-matched this round.
    s.box(-5.75,5.75,-4.50,4.50,0,0.60,mat='accent')  # granite foundation
    s.walls(-5.50,5.50,-4.25,4.25,0.60,3.00)  # peeled-log walls (clapboard tex = log courses)
    for cx,cy in [(-5.5,-4.25),(5.5,-4.25),(5.5,4.25),(-5.5,4.25)]:
        for i in range(7):  # saddle-notched corner log ends, alternating
            o=0.22 if i%2==0 else 0.05
            s.box(cx-0.18-(o if cx<0 else 0),cx+0.18+(o if cx>0 else 0),cy-0.18,cy+0.18,0.60+i*0.34,0.60+(i+1)*0.34,mat='wall')
    s.roof_gable(-5.50,5.50,-4.25,4.25,3.00,5.00,axis='u',over=0.55)  # brown shingle, lowered from 5.4
    s.box(5.50,7.90,-4.25,4.25,0.30,0.60,mat='trim')  # full-width porch deck, gable end
    s.roof_shed_u(5.50,7.90,-4.25,4.25,3.35,2.75,over=0.3)  # porch roof
    for v in [-3.9,-1.3,1.3,3.9]: s.column(7.65,v,0.60,2.75,0.18,mat='wall')  # log posts
    s.box(-7.90,-5.50,-3.0,3.0,0.25,0.50,mat='trim')  # west deck
    for v in [-2.8,2.8]: s.column(-7.65,v,0.50,1.30,0.12,mat='wall')
    s.rail(((-7.80,-3.0),(-7.80,3.0)),0.50,1.30,n=8)
    s.win(((5.50,-4.25),(5.50,4.25)),0.5,1.1,0.60,2.60,'door')  # entry under porch
    for t in [0.25,0.75]:
        s.win(((5.50,-4.25),(-5.50,-4.25)),t,1.1,1.05,2.45,'rect')  # casements
        u=5.50-11.0*t; s.box(u-0.65,u+0.65,-4.55,-4.28,0.82,1.05,mat='trim')  # window boxes
    s.win(((-5.50,4.25),(5.50,4.25)),0.5,1.1,1.05,2.45,'rect')  # rear single (no grid)
    s.dormer(0.0,-3.55,'S',3.35,w=1.0,h=1.1,depth=1.2)  # gabled dormer, photo scale
    s.chimney(3.90,0.0,3.00,5.90,0.75,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0/total 5.4 m from Section 7/photos; Overture height None. Match: ASSUMPTIVE <=25m: b70d5e34 113.7m2 at 19.6m chosen by cabin size; rejected 66179f91 297.2m2 12-vert complex at 18.3m as oversize/merged",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
