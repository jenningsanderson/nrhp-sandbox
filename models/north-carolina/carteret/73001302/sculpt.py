#!/usr/bin/env python3
"""Gibbs House (73001302), 903 Front St., Beaufort.
Evidence: ca.1851 Greek Revival frame house, five bays wide x four deep, nearly square/boxlike, very shallow hip roof with unusually wide boxed eaves below molded cornice, two interior chimneys with molded caps, low stuccoed-brick foundation; two-tier porch protecting three central bays of main (south) facade, four paneled square posts with molded caps at each level, balustrade with bulbous turned balusters; central entrance wide single door with sidelights under five-light transom; large windows 9/9 first level, 9/6 second, louvered shutters front; one-story hip-roof rear porch, ca.1900 one-story kitchen wing NE corner. NPS PDFs not digitized; NC HPO nomination PDF (CR0004) Section 7 read via text extract.
MATCH: score 34.9, dist 5.1 m, area 155.9 m2 rectangle 15.1x10.3 m (5-bay front x 4-bay depth), margin 34.9 over neighbours >130 m away.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 35.3deg, W=15.1m D=10.3m.
No procedural generator; explicit dimensions from evidence above; heights inferred from storey count/form unless noted."""
import math, sys
from pathlib import Path
REF="73001302"; NAME='Gibbs House'; GERS="957d1f68-ae91-4632-8cb3-8d9782224425"
ANG=35.3; EAVE=6.9; TOTAL=8.7; W=15.1; D=10.3
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-76.65475500,34.71930425)
FOOTPRINTS=[
 {'gersId': '957d1f68-ae91-4632-8cb3-8d9782224425', 'version': 4, 'outline': [[-76.654655, 34.719306], [-76.65472, 34.719381], [-76.654855, 34.719303], [-76.65479, 34.719227], [-76.654655, 34.719306]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006dca15dee52953c086e81038125c41406002b7eee62953c0902e36ad145c4140d027f224e92953c01475e61e125c4140ddef5014e82953c039b35da10f5c41406dca15dee52953c086e81038125c4140",-76.65475500,34.71930425)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing (u along 5-bay front, front SE at -v)
    s.walls(-7.55,7.55,-5.15,5.15,0,6.9); s.roof_hip(-7.55,7.55,-5.15,5.15,6.9,8.7,4.2,over=0.85)
    s.walls(4.2,7.55,5.15,8.0,0,3.2); s.roof_hip(4.2,7.55,5.15,8.0,3.2,4.3,1.4,over=0.3)  # kitchen wing (NE, approx)
    # Stage 2: openings
    Bk=((7.55,-5.15),(-7.55,-5.15)); F=((-7.55,5.15),(7.55,5.15)); Lf=((-7.55,-5.15),(-7.55,5.15)); Rt=((7.55,5.15),(7.55,-5.15))
    for t in (0.1,0.3,0.7,0.9):
        s.win(Bk,t,1.15,0.85,3.35); s.win(Bk,t,1.15,4.15,6.35)
    s.win(Bk,0.5,1.7,0.35,3.15,'door'); s.win(Bk,0.5,1.2,4.15,6.35,'door')
    for seg in (Lf,Rt):
        for t in (0.14,0.38,0.62,0.86):
            s.win(seg,t,1.05,0.85,3.35); s.win(seg,t,1.05,4.15,6.35)
    for t in (0.15,0.38,0.62,0.85):
        s.win(F,t,1.05,0.85,3.35); s.win(F,t,1.05,4.15,6.35)
    # Stage 3: refinement — two-tier porch over central three bays
    s.box(-4.6,4.6,-7.3,-5.15,3.45,3.68,mat='trim'); s.box(-4.6,4.6,-7.3,-5.15,6.55,6.85,mat='roof')
    s.box(-4.6,4.6,-7.3,-5.15,0.25,0.5,mat='trim')
    for u in (-4.35,-1.5,1.5,4.35):
        s.column(u,-7.05,0.5,3.45,0.17,mat='trim'); s.column(u,-7.05,3.68,6.55,0.17,mat='trim')
    s.rail(((-4.6,-7.15),(4.6,-7.15)),0.5,1.35,n=17); s.rail(((-4.6,-7.15),(4.6,-7.15)),3.68,4.5,n=17)
    s.box(-6.5,6.5,5.15,7.0,3.1,3.35,mat='roof')  # rear one-story porch roof
    for u in (-6,-3,0,3,6): s.column(u,6.8,0,3.1,0.12,mat='trim')
    s.chimney(-3.4,0,7.4,9.3,0.85); s.chimney(3.4,0,7.4,9.3,0.85)
    s.band(-7.55,7.55,-5.15,5.15,6.55,6.9,mat='trim',off=0.1)
    s.steps(Bk,0.5,w=2.4,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 8.7m inferred from documented storey count and form; Overture height None not directly used.",photo_credit="see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
