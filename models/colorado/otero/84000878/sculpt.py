#!/usr/bin/env python3
"""Sculpt Sciumbato, Daniel, Grocery Store (84000878), 706 2nd St., La Junta.
Evidence (text+photos): Name historic Daniel Sc±umbato/Grocery Store and or common Daniel Sciumbato Grocery Store 2. Houses in the area vary from small shotgun dwellings to larger two-story structures. The Sciumbato Grocery is composed of two distinct parts: A one-story frame grocery of c. 1908 construction and, attached to the rear (south), a two-story brick residence built for the owner c. Located on the property when it was purchased by Daniel Sciumbato in 1901 was a tworoom adobe house, A frame commercial structure was constructed in front of the adobe c. A single wood storefront lintel extends across the bays.
MATCH: score 12.7 dist 27.3m area 301m2 margin 12.7; WEAK/assumptive match (nearest by far, next candidate 273.5m) flagged held-identity; chosen GERS 012efd83-a7c9-49be-8d6a-e2a26acb11e6 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 22.9m at 91.5deg, v depth 13.1m, front facade at +v (street side inference where not documented).
Form: 2-story pyramidal roof, frame/brick; false-front store + pyramidal house. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84000878'; NAME='Sciumbato, Daniel, Grocery Store'; GERS='012efd83-a7c9-49be-8d6a-e2a26acb11e6'
ANG=91.5; EAVE=7.7; TOTAL=13.2; W=22.9; D=13.1
WALL=[0.6, 0.45, 0.32, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='frame/brick'
ANCHOR=(-103.55337499999999,37.986252300000004)
FOOTPRINTS=[{"gersId":'012efd83-a7c9-49be-8d6a-e2a26acb11e6',"version":2,"outline":[[-103.5534529, 37.9863544], [-103.5534462, 37.9861472], [-103.5532971, 37.9861502], [-103.5533038, 37.9863574], [-103.5534529, 37.9863544]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000001658b6c56be359c0032269dc40fe42401c469ca96be359c05f854a123afe42402f5e3d3869e359c0d0f8742b3afe42402970575469e359c0749593f540fe42401658b6c56be359c0032269dc40fe4240',-103.55337499999999,37.986252300000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,6.0,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.071,1.05,0.9,2.8,'rect')
    s.win(Bk,0.071,1.0,0.9,2.8,'rect')
    s.win(F,0.214,1.05,0.9,2.8,'rect')
    s.win(Bk,0.214,1.0,0.9,2.8,'rect')
    s.win(F,0.357,1.05,0.9,2.8,'rect')
    s.win(Bk,0.357,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.643,1.05,0.9,2.8,'rect')
    s.win(Bk,0.643,1.0,0.9,2.8,'rect')
    s.win(F,0.786,1.05,0.9,2.8,'rect')
    s.win(Bk,0.786,1.0,0.9,2.8,'rect')
    s.win(F,0.929,1.05,0.9,2.8,'rect')
    s.win(Bk,0.929,1.0,0.9,2.8,'rect')
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    s.win(F,0.071,1.05,4.5,6.4,'rect')
    s.win(Bk,0.071,1.0,4.5,6.4,'rect')
    s.win(F,0.214,1.05,4.5,6.4,'rect')
    s.win(Bk,0.214,1.0,4.5,6.4,'rect')
    s.win(F,0.357,1.05,4.5,6.4,'rect')
    s.win(Bk,0.357,1.0,4.5,6.4,'rect')
    s.win(F,0.5,1.05,4.5,6.4,'rect')
    s.win(Bk,0.5,1.0,4.5,6.4,'rect')
    s.win(F,0.643,1.05,4.5,6.4,'rect')
    s.win(Bk,0.643,1.0,4.5,6.4,'rect')
    s.win(F,0.786,1.05,4.5,6.4,'rect')
    s.win(Bk,0.786,1.0,4.5,6.4,'rect')
    s.win(F,0.929,1.05,4.5,6.4,'rect')
    s.win(Bk,0.929,1.0,4.5,6.4,'rect')
    s.win(Lf,0.125,1.0,4.5,6.4,'rect'); s.win(Rt,0.125,1.0,4.5,6.4,'rect')
    s.win(Lf,0.375,1.0,4.5,6.4,'rect'); s.win(Rt,0.375,1.0,4.5,6.4,'rect')
    s.win(Lf,0.625,1.0,4.5,6.4,'rect'); s.win(Rt,0.625,1.0,4.5,6.4,'rect')
    s.win(Lf,0.875,1.0,4.5,6.4,'rect'); s.win(Rt,0.875,1.0,4.5,6.4,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.95,4.2,mat='trim',off=0.05)  # stringcourse
    s.prism([(-6.3,D2),(6.3,D2),(6.3,D2+1.9),(-6.3,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-6.3,D2),(6.3,D2),(6.3,D2+1.9),(-6.3,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-6.05,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(6.05,D2+1.65,0.45,2.95,0.12)
    s.chimney(6.4,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.7m/total 13.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
