#!/usr/bin/env python3
"""Durlin Hotel (83002988), Main St., Oatman.
Evidence: 1924 two-story poured adobe-conglomerate hotel, 47x66ft, textured stucco, shallow hip corrugated-metal roof, gablet ventilators front/rear ridgeline, symmetrical four-bay arcade (frame+stucco) on five square concrete columns on battered bases, raised recessed entry with transom + paired 4-light casements, double-hung flanking, four 1/1 double-hung second level, rough-cut stone foundation, three concrete steps. Photos 1+3 viewed.
MATCH: Point-in-footprint score90 dist0 area254.3m2 (20x12.8m vs 47x66ft=14.3x20.1m); margin 57.3 over Oatman Theatre. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.0m at 45.7deg, v depth 12.8m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002988"; NAME="Durlin Hotel"; GERS="da8ced14-0e4d-4786-a541-5885e29b022b"
ANG=45.7; EAVE=6.6; TOTAL=7.9; W=20.0; D=12.8
WALL=[0.78, 0.72, 0.64, 1]; ROOF=[0.58, 0.56, 0.54, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-114.38367610,35.02667940)
FOOTPRINTS=[
 {'gersId': 'da8ced14-0e4d-4786-a541-5885e29b022b', 'version': 2, 'outline': [[-114.3835493, 35.0267038], [-114.3836502, 35.0267839], [-114.3838029, 35.026655], [-114.383702, 35.0265749], [-114.3835493, 35.0267038]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d6f95c128c985cc0e7d6b5076b834140a68691b98d985cc09847a3a76d8341400ae7093a90985cc02fa3586e698341403a5ad5928e985cc07e326bce66834140d6f95c128c985cc0e7d6b5076b834140",-114.38367610,35.02667940)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.1,over=0.45)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.14,1.0,4.0,5.9,'rect')
    s.win(F,0.38,1.0,4.0,5.9,'rect')
    s.win(F,0.62,1.0,4.0,5.9,'rect')
    s.win(F,0.86,1.0,4.0,5.9,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.2,1.0,4.0,5.9,'rect')
    s.win(Lf,0.4,1.0,4.0,5.9,'rect')
    s.win(Lf,0.6,1.0,4.0,5.9,'rect')
    s.win(Lf,0.8,1.0,4.0,5.9,'rect')
    s.win(Rt,0.2,1.0,4.0,5.9,'rect')
    s.win(Rt,0.4,1.0,4.0,5.9,'rect')
    s.win(Rt,0.6,1.0,4.0,5.9,'rect')
    s.win(Rt,0.8,1.0,4.0,5.9,'rect')
    s.win(Bk,0.25,1.0,4.0,5.9,'rect')
    s.win(Bk,0.5,1.0,4.0,5.9,'rect')
    s.win(Bk,0.75,1.0,4.0,5.9,'rect')
    # Stage 3: materials/refinement + documented features
    for i in range(5):  # arcade columns on battered bases
        u=-W2+0.6+i*(W-1.2)/4; s.column(u,D2+0.15,0.45,3.35,0.24,mat='trim'); s.box(u-0.42,u+0.42,D2-0.28,D2+0.58,0,0.45,mat='trim')
    for t in (0.14,0.38,0.62,0.86): s.win(F,t,2.6,0.5,3.3,'arch')  # arcade arches
    s.win(F,0.5,1.7,0.55,3.1,'door'); s.steps(F,0.5,w=2.4,top=0.55,n=3)
    s.box(-0.8,0.8,-0.5,0.5,7.7,8.35,mat='roof')  # gablet ventilator (ridge)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 7.9m from nomination form stories + photo proportion; Overture height 3.394418954849243 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
