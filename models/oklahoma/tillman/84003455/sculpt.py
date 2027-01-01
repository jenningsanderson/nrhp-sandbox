#!/usr/bin/env python3
"""Tillman County Courthouse (84003455), Gladstone and Main Sts., Frederick.
Evidence: 1921 three-story concrete-slab courthouse resembling dressed stone, rusticated first floor, curved north main wall projecting ~15ft, projecting cornice flat roof, south triple doorways with triangular pediments/scrolled brackets, single door other sides, Tuscan columns/pilasters between 2nd/3rd floor bays, six pilasters on curved wall, 1/1 windows, frieze inscription south (lettering not modelled). Photos front viewed.
MATCH: exact-name candidate score 35.7 dist29.3 margin19.0; curved north wall in outline confirms identity; GERS 0b3608ac-ca17-45d8-9ff0-9d9c31d88cf4 v1 score 35.7 dist 29.3m area 778.9m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u 29.5m at 182.0deg, v depth 29.8m, front at +v, centre offset (0.2,7.59).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003455"; NAME='Tillman County Courthouse'; GERS="0b3608ac-ca17-45d8-9ff0-9d9c31d88cf4"
ANG=182.0; EAVE=11.5; TOTAL=12.3; W=29.5; D=29.8; CU=0.2; CV=7.59
WALL=[0.72, 0.66, 0.55, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.3, 0.28, 0.25, 1]; TEXTURE="ashlar"
ANCHOR=(-99.01769104,34.39148543)
FOOTPRINTS=[{'gersId': '0b3608ac-ca17-45d8-9ff0-9d9c31d88cf4', 'version': 1, 'outline': [[-99.0177829, 34.3915226], [-99.0178439, 34.3915228], [-99.0178452, 34.3912873], [-99.0175354, 34.3912863], [-99.0175342, 34.3915217], [-99.0176025, 34.391522], [-99.0176333, 34.3915448], [-99.0176758, 34.3915516], [-99.0177106, 34.3915511], [-99.0177466, 34.3915441], [-99.0177829, 34.3915226]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000657be35a23c158c08c529d691d324140b8bbbd5a24c158c0b5d14a6b1d324140ff98316024c158c08a6bc6b3153241406d61cc4c1fc158c0b9ef62ab15324140f0e3c3471fc158c0509610621d324140fb743c6620c158c00fd594641d32414084b46be720c158c09d75d7231e32414090bbad9921c158c02659e25c1e324140b9f2a32b22c158c03e9bb0581e3241405fa7a2c222c158c08b38f81d1e324140657be35a23c158c08c529d691d324140",-99.01769104,34.39148543)
T0,_th=uv_transform(ANG)
def T(u,v): return T0(u+CU,v+CV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    # Stage 5 fix: curved north wall built as the footprint's arc polygon
    # (projecting ~15 ft) with chord-bay windows and six pilasters; south
    # triple doorways get pediments/brackets, rusticated first floor bands,
    # Tuscan pilasters between upper bays on south/sides.
    s=UVSculptor(PTS,T,_th)
    # local frame: front (south, triple doors) at +v; curved north wall at -v.
    # Outline arc (uv, centre-offset removed): chord v~-2.7 rel. centre line.
    arc=[(8.1,-12.0),(4.7,-14.3),(1.3,-15.0),(-1.9,-15.0),(-5.7,-14.0),(-8.5,-11.4)]
    s.walls(-W2,W2,-10.4,D2,0,EAVE)                           # main rectangular block
    s.prism([(-8.5,-10.4),(8.5,-10.4)]+arc,0,EAVE,mat='wall',cap='roof')
    s.box(-W2-.15,W2+.15,-10.4,D2+.15,EAVE,TOTAL,mat='roof')  # projecting cornice roof
    for i in range(7):
        t=(i+.5)/7; s.win(F,t,1.2,4.6,7.4); s.win(F,t,1.2,8.2,10.8)
    for (u0,v0),(u1,v1) in zip(arc,arc[1:]):                   # curved-wall bays
        seg=((u0,v0),(u1,v1))
        s.win(seg,.5,1.15,4.6,7.4); s.win(seg,.5,1.15,8.2,10.8); s.win(seg,.5,1.1,.7,3.3)
    for u,v in arc: s.column(u,v,4.2,11.0,.2)                  # six curved-wall pilasters
    for t in (.38,.5,.62):                                     # south triple doorways
        s.win(F,t,1.4,.2,3.4,'door')
        u=-W2+W*t
        s.roof_gable(u-1.15,u+1.15,D2,D2+.85,3.55,4.25,axis='v',over=.1)
        s.box(u-1.0,u-.78,D2,D2+.3,3.15,3.55,mat='trim')
        s.box(u+.78,u+1.0,D2,D2+.3,3.15,3.55,mat='trim')
    for seg in (Lf,Rt):
        for t in (.25,.5,.75): s.win(seg,t,1.1,4.6,7.4); s.win(seg,t,1.1,8.2,10.8)
        s.win(seg,.5,1.3,.2,3.2,'door')
    s.band(-W2,W2,-10.4,D2,11.0,11.55,mat='trim',off=.14)     # cornice
    s.band(-W2,W2,-10.4,D2,3.9,4.25,mat='trim',off=.1)
    for h in (1.15,2.3,3.45):                                  # rusticated first floor
        s.band(-W2,W2,-10.4,D2,h,h+.22,mat='trim',off=.07)
    for i in range(8):                                         # Tuscan pilasters, south
        u=-W2+W*i/7; s.column(u,D2+.14,4.2,11.0,.19)
    for v in (-6.0,0.0,6.0,12.0):
        s.column(-W2-.14,v,4.2,11.0,.19); s.column(W2+.14,v,4.2,11.0,.19)
    s.box(-6,6,D2,D2+.2,10.5,11.0,mat='trim')                 # frieze inscription panel
    s.steps(F,.5,w=5,top=.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/total 12.3m from story count, nomination dims and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
