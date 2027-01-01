#!/usr/bin/env python3
"""Sculpt Wrightsman House (97000045), 209 Bauer Ave., Mancos.
Evidence (text+photos): The two and a half story house has a basement and a wide, partially inset, full-width front porch. There is a decorative half-timbering effect in the gambrel end above the porch. The multi-planed roof line, covered with standing seam metal and capped with three finials, is a profusion of gambrel and hipped roofs punctuated by eyebrow, hipped, and shed roof dormers. Four sandstone chimneys, two with metal caps, pierce the roof's eastern slopes and the ridge. The majority of windows are flat arched, double hung with an upper sash of leaded diamond lights above a single light sash. The windows of the stone construction are large with stone lugsills, while the windows in the shingled portion are smaller with an architrave trim and a decorative crown.
MATCH: score 33.8 dist 6.2m area 396m2 margin 8.5; chosen GERS 64030d21-3b2a-422a-a463-1e171ee08ca1 v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 26.6m at 90.9deg, v depth 14.9m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood/stucco; tudor gables, porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='97000045'; NAME='Wrightsman House'; GERS='64030d21-3b2a-422a-a463-1e171ee08ca1'
ANG=90.9; EAVE=6.8; TOTAL=11.9; W=26.6; D=14.9
WALL=[0.7, 0.6, 0.48, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood/stucco'
ANCHOR=(-108.290714625,37.345753)
FOOTPRINTS=[{"gersId":'64030d21-3b2a-422a-a463-1e171ee08ca1',"version":3,"outline":[[-108.290624, 37.345926], [-108.290773, 37.345923], [-108.290766, 37.345699], [-108.290813, 37.345698], [-108.290812, 37.345645], [-108.290654, 37.345648], [-108.290656, 37.345742], [-108.290619, 37.345743], [-108.290624, 37.345926]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000b1db679599125bc0056b9c4d47ac4240d4635b069c125bc094f7713447ac42407b32ffe89b125bc045a165dd3fac42401b1021ae9c125bc0742502d53fac42403352efa99c125bc0518369183eac4240e71c3c139a125bc0c2f693313eac4240b7989f1b9a125bc0446d1b4641ac424029266f8099125bc014e97e4e41ac4240b1db679599125bc0056b9c4d47ac4240',-108.290714625,37.345753)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.062,1.05,0.9,2.8,'arch')
    s.win(Bk,0.062,1.0,0.9,2.8,'arch')
    s.win(F,0.188,1.05,0.9,2.8,'arch')
    s.win(Bk,0.188,1.0,0.9,2.8,'arch')
    s.win(F,0.312,1.05,0.9,2.8,'arch')
    s.win(Bk,0.312,1.0,0.9,2.8,'arch')
    s.win(F,0.438,1.5,0.12,2.75,'door')
    s.win(Bk,0.438,1.0,0.9,2.8,'arch')
    s.win(F,0.562,1.5,0.12,2.75,'door')
    s.win(Bk,0.562,1.0,0.9,2.8,'arch')
    s.win(F,0.688,1.05,0.9,2.8,'arch')
    s.win(Bk,0.688,1.0,0.9,2.8,'arch')
    s.win(F,0.812,1.05,0.9,2.8,'arch')
    s.win(Bk,0.812,1.0,0.9,2.8,'arch')
    s.win(F,0.938,1.05,0.9,2.8,'arch')
    s.win(Bk,0.938,1.0,0.9,2.8,'arch')
    s.win(Lf,0.125,1.0,0.9,2.8,'arch'); s.win(Rt,0.125,1.0,0.9,2.8,'arch')
    s.win(Lf,0.375,1.0,0.9,2.8,'arch'); s.win(Rt,0.375,1.0,0.9,2.8,'arch')
    s.win(Lf,0.625,1.0,0.9,2.8,'arch'); s.win(Rt,0.625,1.0,0.9,2.8,'arch')
    s.win(Lf,0.875,1.0,0.9,2.8,'arch'); s.win(Rt,0.875,1.0,0.9,2.8,'arch')
    s.win(F,0.062,1.05,4.05,5.95,'arch')
    s.win(Bk,0.062,1.0,4.05,5.95,'arch')
    s.win(F,0.188,1.05,4.05,5.95,'arch')
    s.win(Bk,0.188,1.0,4.05,5.95,'arch')
    s.win(F,0.312,1.05,4.05,5.95,'arch')
    s.win(Bk,0.312,1.0,4.05,5.95,'arch')
    s.win(F,0.438,1.05,4.05,5.95,'arch')
    s.win(Bk,0.438,1.0,4.05,5.95,'arch')
    s.win(F,0.562,1.05,4.05,5.95,'arch')
    s.win(Bk,0.562,1.0,4.05,5.95,'arch')
    s.win(F,0.688,1.05,4.05,5.95,'arch')
    s.win(Bk,0.688,1.0,4.05,5.95,'arch')
    s.win(F,0.812,1.05,4.05,5.95,'arch')
    s.win(Bk,0.812,1.0,4.05,5.95,'arch')
    s.win(F,0.938,1.05,4.05,5.95,'arch')
    s.win(Bk,0.938,1.0,4.05,5.95,'arch')
    s.win(Lf,0.125,1.0,4.05,5.95,'arch'); s.win(Rt,0.125,1.0,4.05,5.95,'arch')
    s.win(Lf,0.375,1.0,4.05,5.95,'arch'); s.win(Rt,0.375,1.0,4.05,5.95,'arch')
    s.win(Lf,0.625,1.0,4.05,5.95,'arch'); s.win(Rt,0.625,1.0,4.05,5.95,'arch')
    s.win(Lf,0.875,1.0,4.05,5.95,'arch'); s.win(Rt,0.875,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-7.3,D2),(7.3,D2),(7.3,D2+1.9),(-7.3,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-7.3,D2),(7.3,D2),(7.3,D2+1.9),(-7.3,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-7.05,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(7.05,D2+1.65,0.45,2.95,0.12)
    s.chimney(7.4,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-6.7,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(6.7,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.9m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
