#!/usr/bin/env python3
"""Tabor House (96000979), 631 W. Lafayette, Checotah.
Evidence read/viewed: Two-story Prairie School Tabor House faces south, one-story partial wraparound porch hipped wood-shingle roof tapered columns sandstone piers, east long bay window + porte-cochere/sleeping porch above with ribbon windows and drive-through, hipped main roof flared wide boxed eaves wood shingles, asbestos shingle siding painted gray white/blue trim, 1/1 windows, south two large windows each floor + small center upper, west stepped stair windows; photos show porch, porte-cochere right, hip roof.
MATCH: point-in-footprint score 90.0 area 270.3 m2 23.0x15.8 m incl porch/porte-cochere. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 23.0m at -104.3deg, v depth 15.8m, centre offset (1.56,-1.59) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000979"; NAME="Tabor House"; GERS="82d48ba8-12d6-4b64-9f9a-6e5717866c08"
ANG=-104.3; EAVE=6.3; TOTAL=8.7; W=23.0; D=15.8; CU=1.56; CV=-1.59
WALL=[0.55, 0.58, 0.6, 1]; ROOF=[0.38, 0.33, 0.27, 1]; ACCENT=[0.25, 0.35, 0.55, 1]; TEXTURE="clapboard"
ANCHOR=(-95.52802118,35.47049478)
FOOTPRINTS=[
 {'gersId': '82d48ba8-12d6-4b64-9f9a-6e5717866c08', 'version': 2, 'outline': [[-95.5279568, 35.47047], [-95.5279389, 35.4705276], [-95.5279926, 35.4705386], [-95.52798, 35.4705791], [-95.5280362, 35.4705907], [-95.5280523, 35.4705391], [-95.5281119, 35.4705514], [-95.5281585, 35.4704014], [-95.5280197, 35.4703728], [-95.5279979, 35.4704427], [-95.5280099, 35.4704452], [-95.5279995, 35.4704788], [-95.5279568, 35.47047]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000da6c510bcae157c0e3df675c38bc414051723dc0c9e157c0c4ee963f3abc4140ec6179a1cae157c0b840dd9b3abc41404b3ca06ccae157c02f579aef3bbc4140aa865858cbe157c0a026e9503cbc4140f7c4df9bcbe157c0a1fe0ea03abc414038c8da95cce157c0230b3d073bbc4140af264f59cde157c00e7ff21c36bc414033c92313cbe157c0c776082d35bc4140d436b4b7cae157c02b92657737bc4140b61d09eacae157c0b4475e8c37bc41407b336abecae157c00dbb39a638bc4140da6c510bcae157c0e3df675c38bc4140",-95.52802118,35.47049478)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0+1.5,U1-4.5,V0,V1-2.4,0,EAVE); s.roof_hip(U0+1.5,U1-4.5,V0,V1-2.4,EAVE,TOTAL,4.4)
    HF=((U0+1.5,V1-2.4),(U1-4.5,V1-2.4))
    for t in (.22,.78): s.win(HF,t,1.25,.95,2.95); s.win(HF,t,1.25,3.95,5.85)
    s.win(HF,.5,.8,4.2,5.7)
    for seg in (((U0+1.5,V0),(U0+1.5,V1-2.4)),((U1-4.5,V1-2.4),(U1-4.5,V0))):
     for t in [.25,.5,.75]: s.win(seg,t,1.0,.95,2.9); s.win(seg,t,1.0,3.95,5.8)
    for t in (.3,.65): s.win(Bk,t,1.1,.95,2.9); s.win(Bk,t,1.0,3.95,5.8)
    s.box(U0+.6,U1-3.6,V1-2.4,V1,2.95,3.25,mat='roof')
    for u in [U0+1.1+i*3.4 for i in range(5)]: s.column(u,V1-.45,.55,2.95,.14); s.box(u-.3,u+.3,V1-.75,V1-.15,0,.55,mat='accent')
    s.box(U1-4.5,U1,V1-6.5,V1-1.0,3.15,5.75,mat='wall')
    s.roof_hip(U1-4.5,U1,V1-6.5,V1-1.0,5.75,7.0,1.8)
    for t in (.25,.5,.75): s.win(((U1,V1-1.0),(U1,V1-6.5)),t,1.0,3.7,5.35)
    for v in (V1-1.5,V1-6.0): s.column(U1-.45,v,.55,3.15,.14)
    s.rail(((U0+.8,V1-.35),(U1-3.8,V1-.35)),.55,1.35,n=15)
    s.chimney(CU-3,CV,7.6,9.1,.65)
    # stage-5 fix: tapered columns/sandstone piers, porch+porte-cochere mass, ribbon windows, gray/blue palette
    for u in [U0+1.1+i*3.4 for i in range(5)]:
     s.box(u-.48,u+.48,V1-.95,V1+.05,0,.85,mat='accent'); s.column(u,V1-.45,.8,3.0,.26)
    s.box(U0+.5,U1-3.5,V1-.25,V1+.12,2.9,3.3,mat='roof')
    s.box(U1-4.7,U1+.15,V1-6.7,V1-.8,3.05,3.35,mat='roof')
    for t in (.18,.38,.58,.78): s.win(((U1+.02,V1-1.0),(U1+.02,V1-6.5)),t,1.25,3.65,5.5)
    s.band(U0+1.5,U1-4.5,V0,V1-2.4,3.25,3.55,mat='accent',off=.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 8.7m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
