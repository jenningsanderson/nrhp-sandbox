#!/usr/bin/env python3
"""Roosevelt Hall (85001819), Hawkins Ave, Barrett.
Evidence: NPS nomination Section 7 + Photos PDF viewed (looking southeast).
1934 symmetrical woodframe community auditorium/gymnasium, 42x110ft,
western red cedar clapboard, gabled wood-shingle roof, curvilinear gable
parapet on main (NW) facade with raised name/date letters, rounded arched
entrance, multipaned double door, sidelights, semicircular transom, arched
overhang on brackets, two pairs of double-hung windows flanking separated
by clapboard pilasters, band of six square balcony windows above entrance,
nine-bay sidewalls 1/1 sash. 1978 plant added at rear sharing a wall.
MATCH: point-in-footprint score 90.0, 870.3m2, 13.6x63.6m = hall + rear
1978 plant merged; hall modelled in NW 33.5m (centre offset CV=+15.0m
toward front from anchor), plant not modelled. Identity confident,
footprint merged/too-long.
Frame: u NE across front (22.6deg), v NW to front; W=12.8 D=33.5.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001819"; NAME="Roosevelt Hall"; GERS="c2371004-8959-4648-8b7e-2f117d3cc957"
ANG=22.6; EAVE=5.6; TOTAL=9.3; W=12.8; D=33.5; CU=0.0; CV=15.0
WALL=[0.76, 0.72, 0.64, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.2, 0.21, 0.23, 1]; TEXTURE="clapboard"
ANCHOR=(-95.88840563, 45.9108129)
FOOTPRINTS=[
 {'gersId': 'c2371004-8959-4648-8b7e-2f117d3cc957', 'version': 2, 'outline': [[-95.8883254, 45.9105243], [-95.8881638, 45.9105718], [-95.8884859, 45.9111015], [-95.8886474, 45.911054], [-95.8883254, 45.9105243]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000314dc752daf857c04d5b6d0f8cf446406e9ffaacd7f857c076d4e29d8df4464042ddf6f3dcf857c014eb54f99ef446403a2b5899dff857c0eb71df6a9df44640314dc752daf857c04d5b6d0f8cf44640",-95.88840563,45.9108129)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # model centre offset from anchor (merged footprints)
W2=W/2; D2=D/2
# segments about model centre; F=+v face, Bk=-v, Lf=-u, Rt=+u
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.walls(-W2-0.1,W2+0.1,-D2-0.1,D2+0.1,0,0.9,mat='accent')  # raised foundation
    s.roof_gable(-W2,W2,-D2,D2,EAVE,8.8,axis='v',over=0.4)
    # curvilinear front parapet: stepped arch profile across the front
    for i in range(13):
        u=-W2+ (i+0.5)*(W/13); h=6.1+3.2*max(0.0,1-(u/(W2*0.92))**2)**0.5
        s.box(u-W/26,u+W/26,D2-0.25,D2+0.3,EAVE-0.4,h,mat='wall')
    # Stage 2: openings/features
    s.win(F,0.5,2.0,0.9,3.9,'arch')  # rounded arched entrance
    for t in (0.13,0.27,0.73,0.87):
        s.win(F,t,1.15,1.5,4.1)  # two pairs flanking windows
    for i in range(6):
        s.win(F,0.30+i*0.08,0.78,4.55,5.45)  # six square balcony windows
    for seg in (Lf,Rt):
        for i in range(9):
            s.win(seg,(i+0.5)/9,1.05,1.7,4.2)  # nine-bay sidewalls
    s.win(Bk,0.5,1.1,0.9,3.2,'door')
    # Stage 3: materials/refinement
    s.box(-1.9,1.9,D2,D2+1.15,4.15,4.45,mat='trim')  # arched entry overhang slab
    s.brackets((( -1.8,D2+1.05),(1.8,D2+1.05)),4.15,n=5)
    for u in (-4.6,-2.2,2.2,4.6):
        s.box(u-0.28,u+0.28,D2,D2+0.22,0.9,5.6,mat='trim')  # clapboard pilasters
    s.box(-3.1,3.1,D2+0.3,D2+0.42,6.85,7.35,mat='accent')  # ROOSEVELT HALL raised-letter band, lettering not modelled
    s.box(-1.15,1.15,D2+0.3,D2+0.42,8.55,9.05,mat='accent')  # date block
    s.steps(F,0.5,w=2.6,top=0.9,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m, ridge 8.8m, parapet top 9.3m from photo proportion vs 12.8m front; Overture 4.9m is merged-footprint mean.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
