#!/usr/bin/env python3
"""Burlington Gymnasium (07001249), 450 11th St., Burlington.
Evidence (text+photos): Gymnasium 137x70ft, 2 stories balcony, concrete skeleton/block stucco, wood-truss barrel roof asphalt, flat lobby/stage ends, pilasters above parapet, Deco ziggurat crenellation, vertical 10-light steel sash. Photo1 viewed. Footprint is whole school complex.
MATCH: candidate#0 score90.0 dist0.0m area5887m2 name=None evidence=['point-in-footprint', 'dist 0.0m']; problem: merged school-complex footprint 5887m2; modelled gym only per text dims, anchor is complex vertex-mean. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 41.8m at 72.3deg, v depth 21.3m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='07001249'; NAME='Burlington Gymnasium'; GERS='a81c1c58-d6ac-4471-b91b-ad912ac2ffca'
ANG=72.3; EAVE=8.6; TOTAL=10.6; W=41.8; D=21.3
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco/concrete block'
ANCHOR=(-102.26337436, 39.3052319875)
FOOTPRINTS=[{"gersId":'a81c1c58-d6ac-4471-b91b-ad912ac2ffca',"version":4,"outline":[[-102.2636146, 39.3056763], [-102.2638888, 39.3056761], [-102.2638877, 39.3048472], [-102.2638131, 39.3048471], [-102.2638145, 39.3047376], [-102.2634543, 39.304734], [-102.2634544, 39.3048114], [-102.2628677, 39.3048116], [-102.2628673, 39.3050041], [-102.2633565, 39.3050076], [-102.26336, 39.3048933], [-102.2634544, 39.3048942], [-102.2634539, 39.3049261], [-102.2636114, 39.3049283], [-102.2636066, 39.305135], [-102.2634961, 39.3051342], [-102.2634279, 39.3051892], [-102.2634115, 39.305179], [-102.2633728, 39.3051786], [-102.2633719, 39.3051652], [-102.2632648, 39.3051639], [-102.2632667, 39.3051794], [-102.2632281, 39.3051798], [-102.2631309, 39.3052509], [-102.2630739, 39.3052165], [-102.2629186, 39.3053333], [-102.2631735, 39.3055312], [-102.2628652, 39.3055298], [-102.2628645, 39.3056769], [-102.2632256, 39.3056787], [-102.2632267, 39.3055327], [-102.2632744, 39.3055002], [-102.2633212, 39.3055385], [-102.2633885, 39.3054918], [-102.2633978, 39.3054973], [-102.2634772, 39.3054372], [-102.2634692, 39.3054303], [-102.2635969, 39.3053295], [-102.2636107, 39.3053292], [-102.2636146, 39.3056763]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000028000000e16fc50fdf9059c0c6d4a76620a74340f771d98de39059c09c55fa6420a7434044543c89e39059c07a23a93b05a7434068305750e29059c0e663d23a05a743407a6d3656e29059c047ee44a401a74340669f6c6fdc9059c059fd118601a7434030ffd76fdc9059c05739590f04a743402fab0bd3d29059c081b8061104a74340052c5ed1d29059c0ad52d55f0aa7434019ac38d5da9059c00784317d0aa74340c6c4e6e3da9059c0802260be06a7434030ffd76fdc9059c0bbdeecc506a743403c20bf6ddc9059c0329985d107a7434094765902df9059c0fc0ffae307a74340a08037eede9059c0b7eee6a90ea74340e807bf1edd9059c010f230a30ea74340a7d6b100dc9059c0d48b907010a74340fb78e8bbdb9059c08736001b10a74340fba99619db9059c03338a51710a74340dd4bd015db9059c04bf03ca70fa74340088c9a54d99059c0bc35559c0fa743400ea8925cd99059c0da345b1e10a74340d938acbad89059c02d33b62110a743404a84fc22d79059c08b49247612a74340983be933d69059c08cd9925511a74340a62089a8d39059c09cf05c2915a7434020eba9d5d79059c02df477a51ba743406a508fc8d29059c00a7ab9991ba74340e2b19fc5d29059c04352b06b20a7434014de2fb0d89059c0bacac97a20a74340c7fbccb4d89059c0e62d0db21ba74340f077de7cd99059c0f2f56ba11aa74340fb952941da9059c09e95b4e21ba743401f69705bdb9059c01c19f55a1aa74340a8357282db9059c0164218891aa74340774f79cfdc9059c0ac7df09018a743403660ebaddc9059c08eda0e5718a74340ed3488c5de9059c084807c0915a743400bd869ffde9059c0c641f80615a74340e16fc50fdf9059c0c6d4a76620a74340',-102.26337436,39.3052319875)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.38,'rect')
        s.win(Bk,t,1.05,0.9,3.38,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,0.9,3.38,'rect'); s.win(Rt,t,1.0,0.9,3.38,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,4.9,7.38,'rect')
        s.win(Bk,t,1.05,4.9,7.38,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,4.9,7.38,'rect'); s.win(Rt,t,1.0,4.9,7.38,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.0,4.22,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 10.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
