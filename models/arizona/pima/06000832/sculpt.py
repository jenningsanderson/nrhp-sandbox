#!/usr/bin/env python3
"""Ramada House (06000832), 2801 E Camino Norberto, Tucson.
Evidence: 1975 Judith Chafee Ramada House, 3,800 sq ft, white mortar-washed slump-block walls, flat wood-joist/composite-asphalt roof, three levels east-west, full-height bay windows, and defining enormous ramada: 26ft tall on south facade, formal 20ft grid, 20 round Douglas-fir poles, horizontal beams and closely-spaced 2x4 lattice shading most of house. Section 7 read; Photos PDF fetched, text-led.
MATCH: score 35.2, polygon-overlap 1.00, area 272.2m2, bbox 24x27m; margin over next candidate (0.8). Modelled house+ramada within footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20m at 0deg, v depth 14m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06000832"; NAME='Ramada House'; GERS="b64f971b-3991-4881-9ee3-f59b13c7bd4d"
ANG=0; EAVE=5.6; TOTAL=8.0; W=20; D=14
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.45, 0.38, 0.3, 1]; ACCENT=[0.35, 0.25, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-110.93109372,32.30739511)
FOOTPRINTS=[
 {'gersId': 'b64f971b-3991-4881-9ee3-f59b13c7bd4d', 'version': 1, 'outline': [[-110.9311064, 32.3075058], [-110.9311897, 32.3074439], [-110.9311443, 32.3074003], [-110.9311322, 32.3074093], [-110.9310782, 32.3073575], [-110.9311128, 32.3073317], [-110.9310396, 32.3072615], [-110.9309339, 32.3073402], [-110.9311064, 32.3075058]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000002a464c3f97bb5bc0482a9d595c274040d0f7ae9c98bb5bc067ed5b525a274040d61643de97bb5bc0eaa39de45827404029d082ab97bb5bc03efe1c305927404030c104c996bb5bc01557957d57274040c438245a97bb5bc0154328a556274040fb511e2796bb5bc0f3e846585427404037cfc76b94bb5bc080df75ec562740402a464c3f97bb5bc0482a9d595c274040",-110.93109372,32.30739511)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def pwalls(s,u0,u1,v0,v1,h0,h1):
    # panelized walls (~3.5m panels) so openings render legibly, no shard quads
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.2)
    # Stage 1 massing / Stage 2 openings / Stage 3 materials+features (final model)
    pwalls(s,-W2,W2,-D2,D2,0,4.6); pwalls(s,-6,7,-D2,2,4.6,EAVE); s.box(-W2-0.3,W2+0.3,-D2-0.3,D2+0.3,4.6,4.85,mat='roof'); s.box(-6.3,7.3,-D2-0.3,2.3,EAVE,EAVE+0.25,mat='roof')
    for t in (0.12,0.3,0.5,0.7,0.88):
        s.win(F,t,2.2,0.5,4.2); s.win(Bk,t,1.8,0.8,3.6)
    s.win(F,0.5,1.6,0.15,3.2,'door')
    for t in (0.25,0.55,0.85):
        seg=((-6,2),(7,2)); s.win(seg,t,1.8,4.9,5.5)
    # ramada: pole grid + beams + lattice slats, tall south edge
    for u in (-10,-5,0,5,10):
        for v in (-9,-3,3,9): s.column(u,v,0,7.6 if v<0 else 6.9,0.16,mat='trim')
    for v in (-9,-3,3,9): s.box(-10.6,10.6,v-0.18,v+0.18,7.35 if v<0 else 6.65,7.65 if v<0 else 6.95,mat='trim')
    for u in [x*1.25 for x in range(-8,9)]: s.box(u-0.09,u+0.09,-9.6,9.6,7.55,7.8,mat='trim')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.0m from nomination stories/dimensions and photo/text proportion; Overture height None not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
