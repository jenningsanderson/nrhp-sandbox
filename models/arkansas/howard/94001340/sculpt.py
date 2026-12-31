#!/usr/bin/env python3
"""Garrett Whiteside Hall (94001340), Jct. of N. Third Ave. and Lockesburg St., SW corner, Nashville.
Evidence: Garrett Whiteside Hall (1940 NYA gymnasium): single-story frame, Plain Traditional/minimal Colonial, weatherboard, concrete foundation, rectangular plan, distinctive rounded (bowstring-truss) roof with roll roofing; east front full-height wall + single-story shed projection almost full facade length (stepped out ~10 ft, ~20 ft extension), upper front 3 windows (central rectangular, flanking 30-60-90 triangular), single + double entrances with flanking windows; central rear (west) rounded-roof projection/stage; N/S sides two rows of six symmetrically placed windows (upper larger), originally 2/2. Section 7 read.
MATCH: score 90.0 point-in-footprint, area 825.1 m2, margin 74.5; 36.4x24.6 m gym footprint. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 36.4m at -0.7deg, v depth 24.6m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001340"; NAME="Garrett Whiteside Hall"; GERS="383b5f0c-29fe-4678-b460-200500c29d3f"
ANG=-0.7; EAVE=5.2; TOTAL=9.2; W=36.4; D=24.6
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.35, 0.32, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-93.84991596,33.95024078)
FOOTPRINTS=[{'gersId': '383b5f0c-29fe-4678-b460-200500c29d3f', 'version': 4, 'outline': [[-93.8500701, 33.9503194], [-93.8501222, 33.9503199], [-93.8501243, 33.9501697], [-93.8500749, 33.9501692], [-93.8500754, 33.9501314], [-93.849752, 33.9501283], [-93.849751, 33.9502062], [-93.8497295, 33.950206], [-93.8497287, 33.9502672], [-93.8497474, 33.9502674], [-93.8497463, 33.9503508], [-93.8500697, 33.9503539], [-93.8500701, 33.9503194]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000adb36b8c677657c08ee0eb10a4f94040a1a6f166687657c0769e1d15a4f940403c82c06f687657c0379325299ff94040a1a98da0677657c04fd5f3249ff940409588a6a2677657c08bf3dce79df940407a6d3656627657c086c0dbcd9df9404092af0452627657c06cba545ba0f94040923cd7f7617657c0433ba759a0f940403f3e7cf4617657c0123b095ba2f940401b37eb42627657c03cbab65ca2f9404069194e3e627657c01ddd5218a5f940408434be8a677657c023105432a5f94040adb36b8c677657c08ee0eb10a4f94040",-93.84991596,33.95024078)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
Nseg=((-W2,D2),(W2,D2)); Sseg=((W2,-D2),(-W2,-D2)); Wseg=((-W2,-D2),(-W2,D2)); Eseg=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    # main gym block west, front shed projection east, rear stage projection
    s.walls(-W2+3,10,-D2,D2,0,EAVE)
    for i in range(8):
     v0=-D2+i*D/8; v1=-D2+(i+1)*D/8
     h0=EAVE+(TOTAL-EAVE)*(1-(v0/D2)**2)**0.5; h1=EAVE+(TOTAL-EAVE)*(1-(v1/D2)**2)**0.5
     s.B.roof_quad('roof',(s.T(-W2+3,v0),h0),(s.T(10,v0),h0),(s.T(10,v1),h1),(s.T(-W2+3,v1),h1))
    s.walls(10,W2,-D2+1.5,D2-1.5,0,3.6); s.roof_shed_u(10,W2,-D2+1.5,D2-1.5,4.1,3.6)
    s.walls(-W2,-W2+3,-5,5,0,4.6); s.roof_gable(-W2,-W2+3,-5,5,4.6,6.4,axis='u',over=0.25)
    # Stage 2
    for seg in (Nseg,Sseg):
     for t in (0.18,0.3,0.42,0.54,0.66,0.78):
      s.win(seg,t,1.3,1.4,3.2); s.win(seg,t,1.5,3.9,5.1)
    s.win(Eseg,0.5,1.6,6.0,7.8); s.win(Eseg,0.3,1.6,5.8,7.4); s.win(Eseg,0.7,1.6,5.8,7.4)
    for t in (0.25,0.75): s.win(((W2,D2-1.5),(W2,-D2+1.5)),t,2.0,0.2,3.0,'door')
    for t in (0.12,0.38,0.62,0.88): s.win(((W2,D2-1.5),(W2,-D2+1.5)),t,1.2,1.3,3.0)
    # Stage 3
    s.band(-W2+3,10,-D2,D2,4.95,5.2,mat='trim',off=0.06)
    s.box(10,W2,-3,3,3.6,4.15,mat='wall')  # stepped-out central front extension
    s.steps(Eseg,0.25,w=2.6,top=0.4,n=2); s.steps(Eseg,0.75,w=2.6,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 9.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text PDF photo pages (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
