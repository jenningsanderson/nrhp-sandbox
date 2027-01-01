#!/usr/bin/env python3
"""Seminole High School (100007546), 501 North Timmons St., Seminole.
Evidence: 1930 three-story Art Deco brick/concrete/steel high school by J.O. Parr, expansive front lawn/flagpole/stone retaining wall; NPS PDFs not digitized, Oklahoma Historical Society summary used; bay rhythm inferred, flagged.
MATCH: chosen GERS 98bd2204-5de2-4cdb-97ed-2ff50eef3b17 v2, score 23.7, dist 16.3m, area 3107.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. identity_held: nearest 16.3m, 3108m2; NPS not digitized; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=73.5m at -81.7deg, v=42.3m (PCA bbox scaled to footprint area), front=long face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="100007546"; NAME='Seminole High School'; GERS="98bd2204-5de2-4cdb-97ed-2ff50eef3b17"
ANG=-81.7; EAVE=11.5; TOTAL=12.6; W=73.5; D=42.3
WALL=[0.5, 0.29, 0.22, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.82, 0.76, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-96.67825931,35.22789937)
FOOTPRINTS=[{'gersId': '98bd2204-5de2-4cdb-97ed-2ff50eef3b17', 'version': 2, 'outline': [[-96.6784936, 35.2277733], [-96.6784954, 35.2274416], [-96.6781654, 35.2274404], [-96.678165, 35.2275028], [-96.6780445, 35.2275023], [-96.6780441, 35.2275748], [-96.6780563, 35.2275749], [-96.6780544, 35.2279257], [-96.67806, 35.2279257], [-96.6780584, 35.22822], [-96.6780258, 35.2282198], [-96.6780254, 35.2282908], [-96.6784668, 35.2282924], [-96.6784673, 35.228199], [-96.6784834, 35.228199], [-96.6784842, 35.2280487], [-96.6784644, 35.2280486], [-96.6784645, 35.2280309], [-96.6782761, 35.2280302], [-96.6782766, 35.2279259], [-96.6783013, 35.227926], [-96.6783016, 35.2278598], [-96.6782743, 35.2278597], [-96.6782747, 35.2277726], [-96.6784936, 35.2277733]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000e6a26b706c2b58c07533edac279d4140225ff8776c2b58c0fddf6cce1c9d4140d791d90f672b58c003e55bc41c9d4140ae122c0e672b58c0cddfcecf1e9d4140e42ec214652b58c0e4219dcb1e9d4140baaf1413652b58c066b2c92b219d414031564046652b58c0fb71a02c219d41402b3a483e652b58c07eb559ab2c9d4140732ec555652b58c07eb559ab2c9d4140cc310f4f652b58c085251e50369d4140083653c6642b58c05ba6704e369d4140deb6a5c4642b58c025fd07a2389d4140fe5a03006c2b58c072f673af389d4140f2391c026c2b58c06dfdf49f359d41404078a3456c2b58c06dfdf49f359d41409376fe486c2b58c09a3226b3309d41400460f2f56b2b58c005734fb2309d4140cfbf5df66b2b58c01dfdd41d309d414024ca28e0682b58c00bc0f517309d414018a941e2682b58c0a83407ad2c9d41406515db49692b58c03cf4ddad2c9d4140c4341d4b692b58c05b898a822a9d4140e80d9cd8682b58c0c7c9b3812a9d4140128d49da682b58c063f60da7279d4140e6a26b706c2b58c07533edac279d4140",-96.67825931,35.22789937)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1 massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.06)
    # STAGE2 openings
    for t in [0.067, 0.133, 0.2, 0.267, 0.333, 0.4, 0.467, 0.533, 0.6, 0.667, 0.733, 0.8, 0.867, 0.933]: s.win(F,t,1.05,1.0,3.38)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Lf,t,0.95,1.0,3.38); s.win(Rt,t,0.95,1.0,3.38)
    for t in [0.071, 0.143, 0.214, 0.286, 0.357, 0.429, 0.5, 0.571, 0.643, 0.714, 0.786, 0.857, 0.929]: s.win(Bk,t,0.95,1.0,3.38)
    for t in [0.067, 0.133, 0.2, 0.267, 0.333, 0.4, 0.467, 0.533, 0.6, 0.667, 0.733, 0.8, 0.867, 0.933]: s.win(F,t,1.05,4.73,7.22)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Lf,t,0.95,4.73,7.22); s.win(Rt,t,0.95,4.73,7.22)
    for t in [0.071, 0.143, 0.214, 0.286, 0.357, 0.429, 0.5, 0.571, 0.643, 0.714, 0.786, 0.857, 0.929]: s.win(Bk,t,0.95,4.73,7.22)
    for t in [0.067, 0.133, 0.2, 0.267, 0.333, 0.4, 0.467, 0.533, 0.6, 0.667, 0.733, 0.8, 0.867, 0.933]: s.win(F,t,1.05,8.57,11.0)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Lf,t,0.95,8.57,11.0); s.win(Rt,t,0.95,8.57,11.0)
    for t in [0.071, 0.143, 0.214, 0.286, 0.357, 0.429, 0.5, 0.571, 0.643, 0.714, 0.786, 0.857, 0.929]: s.win(Bk,t,0.95,8.57,11.0)
    # STAGE3 features/materials
    s.box(-3.2,3.2,D2,D2+1.0,0,12.6,mat='wall'); s.win(F,0.5,3.0,0.3,3.8,'door'); s.column(0,D2+6,0,11,0.07,mat='accent'); s.band(-W2,W2,-D2,D2,11.0,11.6,mat='trim',off=0.08)
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    [s.box(x-0.42,x+0.42,D2,D2+0.38,0,11.5,mat='wall') for x in range(-30,31,10)]
    s.box(-4.6,4.6,D2-0.2,D2+1.0,11.5,12.05,mat='wall'); s.box(-3.2,3.2,D2-0.2,D2+1.0,12.05,12.6,mat='trim')
    s.box(-W2*0.7,W2*0.7,D2+5.2,D2+5.85,0,1.0,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/total 12.6m from documented storeys + photo proportion; Overture height 6.383683681488037 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
