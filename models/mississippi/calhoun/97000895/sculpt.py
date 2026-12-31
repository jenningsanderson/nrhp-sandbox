#!/usr/bin/env python3
"""New Liberty School (97000895), Jct. of Co. Rd. 428, and Co. Rd. 427, Vardaman.
Evidence: One-story wood-frame vernacular school, wood lap siding, hipped asphalt-shingle roof, brick-pier foundation; east facade three bays with entrance flanked by two 4/4 windows, north elevation two windows (four more closed), west two window openings, south shed-roof porch addition on 4x4 columns with metal roof and enclosed toilet portion at west end. Photos 1-5 exterior viewed.
MATCH: Nearest footprint 6.5m, score 33.5 (just below 34), no other candidate within 189m, at junction of Co. Rds 427/428: assumptive match flagged. 166.4m2 11.4x14.5m fits school+porch.
Frame: u width 11.4m at -90deg, v depth 14.5m, front facade at +v (unless build() notes otherwise).
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Stage-5 fix round addressing independent-judge largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF="97000895"; NAME='New Liberty School'; GERS="79effc67-458f-4fa9-9b41-c36cedd117ed"
ANG=-90; EAVE=3.9; TOTAL=6.1; W=11.4; D=14.5
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.45, 0.27, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-89.2250710,33.8858618)
FOOTPRINTS=[
 {'gersId': '79effc67-458f-4fa9-9b41-c36cedd117ed', 'version': 4, 'outline': [[-89.2251524, 33.8859103], [-89.2251463, 33.885807], [-89.2249897, 33.8858134], [-89.2249957, 33.8859166], [-89.2251524, 33.8859103]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006ba79ce5684e56c043d83a8265f1404030d406cc684e56c0b0c8af1f62f14040f5db323b664e56c0e6ad5f5562f14040664f5d54664e56c0e4fd13b765f140406ba79ce5684e56c043d83a8265f14040",-89.2250710,33.8858618)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: angled recessed double-door entrance, brick piers, metal porch roof.
    s.walls(-W2,W2,-D2,D2,0.45,EAVE,sides="ESW")             # front (+v/east) built below with recess
    s.seg((-W2,D2),(-2.2,D2),0.45,EAVE)
    s.seg((2.2,D2),(W2,D2),0.45,EAVE)
    s.seg((-2.2,D2),(-0.95,D2-1.35),0.45,EAVE)               # angled recess cheeks
    s.seg((0.95,D2-1.35),(2.2,D2),0.45,EAVE)
    s.seg((-0.95,D2-1.35),(0.95,D2-1.35),0.45,EAVE)          # recess back wall
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.4,over=0.45)
    Rb=((-0.95,D2-1.35),(0.95,D2-1.35))
    s.win(Rb,0.28,0.8,0.5,2.85,'door')                       # two classroom doors
    s.win(Rb,0.72,0.8,0.5,2.85,'door')
    s.win(((-W2,D2),(-2.2,D2)),0.45,1.0,1.25,3.2)            # flanking 4/4 windows
    s.win(((2.2,D2),(W2,D2)),0.55,1.0,1.25,3.2)
    for t in (0.3,0.7):
        s.win(Lf,t,1.0,1.25,3.2); s.win(Bk,t,1.0,1.25,3.2)
    s.win(Rt,0.5,1.05,0.5,2.85,'door')
    s.box(W2,W2+2.7,-D2,D2,3.15,3.38,mat='trim')             # south porch metal roof (light read)
    for v in (-D2+0.4,-3.5,0,3.5,D2-0.4): s.column(W2+2.4,v,0.45,3.15,0.1)
    s.box(W2,W2+2.7,-D2,-D2+3.6,0.45,3.15,mat='wall')        # enclosed toilet portion
    for u in (-W2+0.4,-1.9,1.9,W2-0.4):                      # brick piers, no solid band
        for v in (-D2+0.4,0,D2-0.4):
            s.box(u-0.26,u+0.26,v-0.26,v+0.26,0,0.45,mat='accent')
    s.steps(F,0.5,w=1.8,top=0.5,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.1m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
