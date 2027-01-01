#!/usr/bin/env python3
"""Creek County Courthouse (85000679), 222 E. Dewey Ave., Sapulpa.
Evidence: 1915 Creek County Courthouse, three-story + partial attic in monumental pediment, faced quarry granite, rusticated ground floor + water table, pediment on six Corinthian columns + two flanking pilaster pairs, Greek-fret band, three marble insets in low parapet, six central 1/1 window units with sidelights 2nd/3rd, ornate pointed entrance cornice on brackets, double door + transom.
MATCH: GERS f2d3d18d-f22e-479c-aa95-704999b48242 v2 score 115.0 dist 0.0m area 953.3m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']; score115 name+point-in; front assumed south (Dewey). Anchor=footprint ring vertex-mean, never NRHP point [-96.11066495299997, 35.99841679600007].
Frame: ANG 0 (u=east width 33.2m, v=north depth 31.4m), front S. Bbox centre offset (-3.10,-3.23)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85000679"; NAME="Creek County Courthouse"; GERS="f2d3d18d-f22e-479c-aa95-704999b48242"
ANG=0.0; EAVE=12.6; TOTAL=15.2; W=33.2; D=31.4; CX=-3.103; CY=-3.229
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="stone"
ANCHOR=(-96.11054050,35.99841396)
FOOTPRINTS=[{'gersId': 'f2d3d18d-f22e-479c-aa95-704999b48242', 'version': 2, 'outline': [[-96.1103991, 35.998527], [-96.1107591, 35.9985087], [-96.1107544, 35.9982425], [-96.1103908, 35.9982646], [-96.1103991, 35.998527]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000800063c7100758c0259694bbcfff4140000f56ad160758c0c0a21122cfff4140d7789f99160758c0187d0569c6ff4140e0f192a4100758c094e06822c7ff4140800063c7100758c0259694bbcfff4140",-96.11054050,35.99841396)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame so bbox centred on footprint bbox centre
_T=T
def T(u,v):
    x,y=_T(u,v); return [x+CX,y+CY]
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/bay rhythm (6 bays x 3 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(3):
            for i in range(6): s.win(F,(i+0.5)/6,1.15,0.55+fl*4.20,3.65+fl*4.20)
    for fl in range(3):
            for i in range(6): s.win(Bk,(i+0.5)/6,1.05,0.6+fl*4.20,3.60+fl*4.20)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    for i,u in enumerate((-11,-6.6,-2.2,2.2,6.6,11)): s.column(u,-D2-1.7,3.9,11.6,0.42)
    s.box(-14.5,14.5,-D2-2.3,-D2+0.2,11.6,12.35,mat='trim')  # entablature
    s.roof_gable(-14.5,14.5,-D2-2.3,-D2+3.5,12.35,15.4,axis='v',over=0.15)  # monumental pediment
    for t in (0.2,0.32,0.44,0.56,0.68,0.8): s.win(F,t,1.9,4.6,7.3); s.win(F,t,1.9,8.1,10.9)
    s.win(F,0.5,2.4,0.25,3.6,'door'); s.band(-W2,W2,-D2,D2,3.75,4.1,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.6m/total 15.2m from nomination form/story count + photo proportion; Overture height 12.29499340057373 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
