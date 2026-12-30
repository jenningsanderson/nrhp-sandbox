#!/usr/bin/env python3
"""Yerington Grammar School (84002075), Yerington, Nevada.
Evidence: 1912 Yerington Grammar School, 2.5-story masonry Italianate/Renaissance Revival, T-plan (rear addition), hip main roof + gable side pavilions with pediments, bracketed cornice, central hip cupola with finial, 2 brick chimneys, rusticated concrete 1st floor + belt course, brick 2nd floor, stucco pediments, west facade symmetric: central entry double door, triple window above, pedimented dormer with louver + PUBLIC SCHOOL 1912, pavilions 3 windows each floor. Photo 1 west elevation.
Match: FRAGMENTED: top cand0 36.5 m2 shed rejected by size; cand2 203.3 m2 (score 28, 12 m) chosen as largest fragment, cand1 128.9 + cand0 are adjacent fragments of same school cluster (extent ~24x46 m). Model full school centred SE of cand2 anchor (offset u+4,v-13), facade west (-u), width N-S. Anchor unverified/fragmented flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): west rhythm restored (pavilions 3/floor + pediment discs, triple window, entry portico), tall cupola+finial, pedimented louver dormer + signage band, rusticated trim first floor vs brick second, side/rear windows both floors; fragmented-cluster anchor still flagged."""
import math, sys
from pathlib import Path
REF="84002075"; NAME='Yerington Grammar School'; GERS="c632c753-5147-47f6-bf00-a4fdb8c30f7e"
ANG=0; EAVE=8.8; TOTAL=17.8
WALL=[0.58,0.34,0.27,1]; ROOF=[0.3,0.28,0.28,1]; ACCENT=[0.16,0.18,0.2,1]; TEXTURE="brick"
ANCHOR=(-119.16001975,38.98414015)
FOOTPRINTS=[
 {'gersId': 'c632c753-5147-47f6-bf00-a4fdb8c30f7e', 'version': 4, 'outline': [[-119.160099, 38.9842067], [-119.1601014, 38.9840754], [-119.1599405, 38.9840736], [-119.1599381, 38.9842049], [-119.160099, 38.9842067]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d447e00f3fca5dc08680327cfa7d4340ce42f1193fca5dc029e6c52ef67d4340943314773cca5dc0b26dac1ff67d43409a38036d3cca5dc00f08196dfa7d4340d447e00f3fca5dc08680327cfa7d4340",-119.16001975,38.98414015)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-4,10,-29,3,0,8.8); s.roof_hip(-4,10,-29,3,8.8,11.6,inset=6,over=0.6)
    for cv in (-24.5,-1.5):
     s.walls(-5.2,2,cv-5.5,cv+5.5,0,8.8); s.roof_gable(-5.2,2,cv-5.5,cv+5.5,8.8,11.9,axis='u',over=0.5,gable='trim')
    s.walls(10,16,-18,-8,0,7.6); s.roof_hip(10,16,-18,-8,7.6,9.8,inset=3,over=0.5)
    # rusticated concrete first floor, slightly proud of brick second floor
    s.walls(-4.04,10.04,-29.04,3.04,0,4.45,mat='trim')
    for cv in (-24.5,-1.5): s.walls(-5.24,2.04,cv-5.54,cv+5.54,0,4.45,mat='trim',sides='NSW')
def openings(s):
    for cv in (-24.5,-1.5):
     for dv in (-3.4,0,3.4):
      s.win(((-5.2,cv-5.5),(-5.2,cv+5.5)),(dv+5.5)/11,1.25,5.2,7.9)
      s.win(((-5.2,cv-5.5),(-5.2,cv+5.5)),(dv+5.5)/11,1.25,1.2,4.0)
     s.win(((-5.2,cv-5.5),(-5.2,cv+5.5)),0.5,0.9,9.4,10.6,'disc')
    s.win(((-4,-29),(-4,3)),0.5,2.2,0.2,3.6,'rect')
    for dv in (-2.2,0,2.2): s.win(((-4,-29),(-4,3)),(13+dv)/32,1.15,5.2,7.9)
    for u in (0,5,9):
     for seg,t in ((((10,3),(-4,3)),(10-u)/14),(((-4,-29),(10,-29)),(u+4)/14)):
      s.win(seg,t,1.2,5.2,7.9); s.win(seg,t,1.2,1.2,4.0)
    for v in (-16,-13,-10):
     s.win(((16,-18),(16,-8)),(v+18)/10,1.1,4.6,6.8); s.win(((16,-18),(16,-8)),(v+18)/10,1.1,1.2,3.6)
def refine(s):
    s.box(1.0,5.0,-15.4,-10.6,11.0,14.3,mat='trim')
    for u in (1.6,4.4):
     for v in (-14.8,-11.2): s.win(((u,-15.4),(u,-10.6)),0.5,0.8,12.0,13.8,'arch')
    s.pyramid(3,-13,2.9,2.9,14.3,17.3,mat='roof'); s.cyl(3,-13,0.09,17.3,17.9,mat='trim',seg=8); s.cone(3,-13,0.28,17.55,18.0,mat='trim',seg=8)
    s.roof_gable(-5.6,0.5,-17.5,-8.5,8.9,11.5,axis='u',over=0.3,gable='trim')
    s.win(((-5.6,-17.5),(-5.6,-8.5)),0.5,1.0,9.5,10.7)
    for i in range(3): s.box(-5.78,-5.62,-13.55,-12.45,9.7+i*0.35,9.82+i*0.35,mat='trim')
    s.box(-5.75,-5.55,-16.5,-9.5,8.95,9.35,mat='accent')
    for v in (-14.6,-11.4): s.column(-4.55,v,0.2,4.3,0.24)
    s.box(-4.85,-4.05,-15.3,-10.7,4.3,4.65,mat='trim')
    for v in (-20,-6): s.chimney(6,v,10.4,12.4,w=0.8,mat='wall')
    s.band(-4,10,-29,3,4.45,4.85,mat='trim',off=0.1)
    s.band(-4,10,-29,3,8.35,8.8,mat='trim',off=0.1)
    s.brackets(((-5.2,-29),(-5.2,3)),8.35,n=16)
    s.steps(((-4,-29),(-4,3)),0.5,w=3.2,top=0.55,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.8/cupola 15.9 m: 2.5-story school + cupola, Photo 1 proportions.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
