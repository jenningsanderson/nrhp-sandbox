#!/usr/bin/env python3
"""Viewpoint (100006082), 2840 North Sunrock Ln., Tucson.
Evidence: Judith Chafee Viewpoint 1972-74: simple rectangle 2100sqft mortar-washed concrete block + rough/smooth poured concrete, white/gray/brown, two north clerestories full length, tripartite stepped north massing, north wall generously glazed, five projecting concrete sunscreens south/east, no west openings, oblique east entrance, carport SE, horizontal roofs between stepping wall planes. NPS PDFs not digitized; SAH Archipedia + Tucson Historic Preservation Foundation descriptions used.
MATCH: score 90.0 point-in-footprint, area 214.0m2 (~2100sqft house); 140.1m2 candidate 11m south rejected as separate guesthouse/1979 wing. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18m at 0deg, v depth 11m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100006082"; NAME='Viewpoint'; GERS="39f807be-ce01-46a0-a777-f9e8f0657070"
ANG=0; EAVE=3.6; TOTAL=5.0; W=18; D=11
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.55, 0.53, 0.5, 1]; ACCENT=[0.13, 0.17, 0.19, 1]; TEXTURE="stucco"
ANCHOR=(-111.05419501,32.26142754)
FOOTPRINTS=[
 {'gersId': '39f807be-ce01-46a0-a777-f9e8f0657070', 'version': 1, 'outline': [[-111.0540542, 32.2614843], [-111.0542241, 32.2614854], [-111.0542243, 32.2614561], [-111.0542587, 32.2614563], [-111.0542593, 32.2613909], [-111.0542401, 32.2613907], [-111.0542443, 32.2613789], [-111.0540551, 32.2613777], [-111.0540542, 32.2614843]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000884dbf9f75c35bc06f754a5178214040ec095c6878c35bc0d4b0845a7821404081c9326978c35bc07b6bbb647721404081817bf978c35bc0a5ea6866772140403fc0fffb78c35bc06b7ccb41752140406fe877ab78c35bc041fd1d4075214040a49f15bd78c35bc0a6ae21dd74214040a6ab85a375c35bc0acb310d374214040884dbf9f75c35bc06f754a5178214040",-111.05419501,32.26142754)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def pwalls(s,u0,u1,v0,v1,h0,h1):
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)
def flat(s,u0,u1,v0,v1,h):
    n=max(1,int(abs(u1-u0)/3.0))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a,b,v0,v1,h-0.18,h,mat='roof')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.4)
    # Stage 1 massing / Stage 2 openings / Stage 3 materials+features (final model)

    pwalls(s,-9,-3,-5.5,5.5,0,3.3); flat(s,-9,-3,-5.5,5.5,3.45)
    pwalls(s,-3,3,-5.5,5.5,0,4.3); flat(s,-3,3,-5.5,5.5,4.45)
    pwalls(s,3,9,-5.5,5.5,0,3.6); flat(s,3,9,-5.5,5.5,3.75)
    # north glazing + clerestory ribbons
    for t in (0.14,0.38,0.62,0.86): s.win(((-9,5.5),(9,5.5)),t,3.0,0.35,2.9)
    for t in (0.25,0.75): s.win(((-9,5.5),(9,5.5)),t,5.5,3.55,4.25)
    # south sunscreens: attached concrete slabs on short fins, windows behind
    for u in (-7.2,-3.6,0,3.6,7.2):
        s.box(u-1.5,u+1.5,-6.9,-5.5,2.75,2.95,mat='trim')
        s.box(u-1.5,u-1.32,-6.9,-5.5,0,2.75,mat='trim')
        s.win(((u+1.2,-5.5),(u-1.2,-5.5)),0.5,1.7,0.7,2.55)
    s.win(((9,-5.5),(9,5.5)),0.38,1.5,0.2,2.7,'door'); s.win(((9,-5.5),(9,5.5)),0.72,1.6,1.0,2.8)
    s.box(9,10.1,-1.8,1.2,2.8,3.0,mat='trim')  # east sunscreen/entry eyebrow attached
    # carport SE attached slab on posts
    s.box(4.5,9,-9.3,-5.5,2.55,2.75,mat='trim')
    for u,v in ((4.8,-9.0),(8.7,-9.0)): s.column(u,v,0,2.55,0.13,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.0m from nomination stories/dimensions and text proportion; Overture height None not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
