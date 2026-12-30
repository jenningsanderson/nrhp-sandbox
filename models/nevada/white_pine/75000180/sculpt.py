#!/usr/bin/env python3
"""Rhodes Cabin (Lehman Caves National Monument, Baker).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1928 one-room log cabin 19x11ft, chinked logs, plank/sod roof on log beams (restored, concrete footing, cement chinking), front+side doors, 2 windows back 1 end 1 front (Photo 1).
MATCH: NAME-EXACT reassignment: d9070f76 'Rhodes Cabin' 25.6m2 at 63.6m; rejected cb79c598 Great Basin Visitor Center merged 1079.7m2 at 4.9m. Chosen GERS d9070f76-701b-46b2-900e-fcde8818164d v1, 25.6 m2,
dist 63.6 m, score 25.0, sources ['OpenStreetMap'], evidence ["name-sim 1.00 'Rhodes Cabin'"].
Anchor = footprint ring vertex-mean (-114.21977724999999, 39.0060744), never NRHP point.
Frame u at 50 deg (footprint long axis), front -v. Heights eave 2.45 /
total 3.05 m from text/photos/Overture height None.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled. Stage-5 fix applied 2026-12-30 per JUDGE.md; pending independent re-judge."""
import math, sys
from pathlib import Path
REF="75000180"; NAME="Rhodes Cabin"; GERS="d9070f76-701b-46b2-900e-fcde8818164d"
ANG=50; EAVE=2.45; TOTAL=3.05
WALL=[0.40, 0.28, 0.17, 1]; ROOF=[0.36, 0.33, 0.20, 1]; ACCENT=[0.20, 0.16, 0.12, 1]; TEXTURE="board"
ANCHOR=(-114.21977724999999, 39.0060744)
FOOTPRINTS=[
 {'gersId': 'd9070f76-701b-46b2-900e-fcde8818164d', 'version': 1, 'outline': [[-114.2197362, 39.0060817], [-114.2197759, 39.0061071], [-114.2198183, 39.0060671], [-114.2197786, 39.0060417], [-114.2197362, 39.0060817]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d42f6c28108e5cc0534dff48c7804340bcbcefce108e5cc0ff62111ec8804340fd63c680118e5cc0710a86cec680434015d742da108e5cc0c4f473f9c5804340d42f6c28108e5cc0534dff48c7804340",-114.21977724999999,39.0060744)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def fr(v,u,w,a,b,k='rect',m='accent'): s.win(((30,v),(-30,v)),(30-u)/60,w,a,b,k,m)
    def bk(v,u,w,a,b,k='rect',m='accent'): s.win(((-30,v),(30,v)),(u+30)/60,w,a,b,k,m)
    def lf(u,v,w,a,b,k='rect',m='accent'): s.win(((u,-30),(u,30)),(v+30)/60,w,a,b,k,m)
    def rt(u,v,w,a,b,k='rect',m='accent'): s.win(((u,30),(u,-30)),(30-v)/60,w,a,b,k,m)

    # Stage-5: low plank/sod roof on log beams, chinked log courses, saddle-notched
    # corners, concrete footing, exact documented openings, brackets removed.
    s.box(-3.05,3.05,-1.85,1.85,0,0.30,mat='trim')  # concrete footing
    s.walls(-2.90,2.90,-1.68,1.68,0.30,2.45)  # 19x11 ft one-room log cabin
    for i in range(7): s.band(-2.90,2.90,-1.68,1.68,0.52+i*0.27,0.60+i*0.27,mat='trim',off=0.035)  # chinking/log courses
    for cu in (-2.90,2.90):
        for cv in (-1.68,1.68):
            for i in range(5): s.box(cu-0.16,cu+0.16,cv-0.16,cv+0.16,0.38+i*0.42,0.66+i*0.42,mat='wall')  # saddle-notched corners
    s.roof_gable(-2.90,2.90,-1.68,1.68,2.45,3.05,axis='u',over=0.18)  # low plank/sod roof
    for v in (-1.82,1.82): s.box(-3.15,3.15,v-0.09,v+0.09,2.28,2.46,mat='wall')  # log beams
    for u in (-2.4,-1.2,0,1.2,2.4):
        s.box(u-0.09,u+0.09,-1.95,-1.68,2.30,2.46,mat='wall'); s.box(u-0.09,u+0.09,1.68,1.95,2.30,2.46,mat='wall')
    fr(-1.70,-1.55,0.85,0.30,2.02,'door'); fr(-1.70,1.45,0.62,1.18,1.78)  # front door + 1 front window
    rt(2.92,0,0.85,0.30,2.02,'door')  # side door (east end)
    bk(1.70,-1.40,0.62,1.18,1.78); bk(1.70,1.40,0.62,1.18,1.78)  # 2 back windows
    lf(-2.92,0,0.62,1.18,1.78)  # 1 end window opposite side door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.45/total 3.05 m from Section 7/photos; Overture height None. Match: NAME-EXACT reassignment: d9070f76 'Rhodes Cabin' 25.6m2 at 63.6m; rejected cb79c598 Great Basin Visitor Center merged 1079.7m2 at 4.9m",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
