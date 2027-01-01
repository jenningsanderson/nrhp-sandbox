#!/usr/bin/env python3
"""Colorado Salt Works (01000033), 3858 US 285, Hartsel, Colorado.
Evidence: Section 7 + Photo 1 barn viewed: L-shaped two-story kettle house monitor roof ventilation, vertical board siding square nails, large openings fuel/salt, upper glazing, mortise-tenon; rectangular barn 500ft west not modelled (photo 1 is barn).
MATCH: score52 dist18m margin52; 252m2/23.5x10.7m kettle house leg.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -68.7deg, W=23.5m D=10.7m centred CU=0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="01000033"; NAME='Colorado Salt Works'; GERS="72b18cd6-4dc5-40d2-8516-3649115bacc8"
ANG=-68.7; EAVE=6.4; TOTAL=9.4; W=23.5; D=10.7; CU=0.0; CV=-0.0
WALL=[0.62, 0.52, 0.42, 1]; ROOF=[0.46, 0.42, 0.38, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-105.94622875,38.953272325)
FOOTPRINTS=[
 {'gersId': '72b18cd6-4dc5-40d2-8516-3649115bacc8', 'version': 4, 'outline': [[-105.9463356, 38.9533539], [-105.9462373, 38.9531561], [-105.9461219, 38.9531907], [-105.9462202, 38.9533886], [-105.9463356, 38.9533539]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000984231C3907C5AC0CD012780077A43405870E4268F7C5AC0D0BDE204017A4340E1A1DE428D7C5AC0F9AC2127027A434022742BDF8E7C5AC08AB03CA3087A4340984231C3907C5AC0CD012780077A4340",-105.94622875,38.953272325)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=5; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.65), (4.2, 5.85)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.6,h0,h1,'rect')
            s.win(Bk,t,1.6,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.6,h0,h1,'rect')
            s.win(Rt,t,1.6,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-W2+3,CU+W2-3,CV-1.8,CV+1.8,8.2,9.8,mat='wall')
    s.roof_gable(CU-W2+3,CU+W2-3,CV-1.8,CV+1.8,9.8,10.8,axis='u',over=0.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story monitor form; monitor above total.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
