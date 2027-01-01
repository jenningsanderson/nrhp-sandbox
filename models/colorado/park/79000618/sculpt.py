#!/usr/bin/env python3
"""Park County Courthouse and Jail (79000618), 418 Main St., Fairplay, Colorado.
Evidence: Nomination + Photo 1 viewed (jail foreground, courthouse right): 1874 square two-story full basement red stone courthouse south six bays east/west two north four, gabled south roof lower hips sides boxed cornice consoles; stone jail separate not modelled.
MATCH: score83 dist6m name Old Park County Courthouse margin33; 162m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 52.2deg, W=15.0m D=13.9m centred CU=0.34 CV=0.38 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79000618"; NAME='Park County Courthouse and Jail'; GERS="96713429-9184-4ec2-adaf-bc28337f57ab"
ANG=52.2; EAVE=7.0; TOTAL=10.0; W=15.0; D=13.9; CU=0.34; CV=0.38
WALL=[0.62, 0.44, 0.36, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.84, 0.78, 0.68, 1]; TEXTURE='stone'
ANCHOR=(-106.00222441666666,39.22532773333334)
FOOTPRINTS=[
 {'gersId': '96713429-9184-4ec2-adaf-bc28337f57ab', 'version': 3, 'outline': [[-106.0021991, 39.2254016], [-106.0022254, 39.2253752], [-106.0022627, 39.2253974], [-106.0023255, 39.2253343], [-106.0022833, 39.2253092], [-106.0023006, 39.2252918], [-106.0022474, 39.2252601], [-106.0022261, 39.2252815], [-106.0021934, 39.225262], [-106.0021349, 39.2253208], [-106.0021606, 39.2253361], [-106.002134, 39.2253628], [-106.0021991, 39.2254016]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000D00000029A5B10724805AC0A83BAAF5D99C43401D0E017624805AC02CAA3418D99C43400BA0731225805AC03DCD6ED2D99C4340999CDA1926805AC062951CC1D79C4340EDB4DA6825805AC074BE8EEED69C4340B7706AB125805AC04B87985CD69C4340116047D224805AC0FE4BAD52D59C4340A6ACF07824805AC069723106D69C43401751C9EF23805AC00A849D62D59C4340896B6BFA22805AC0E58DDD4FD79C4340BE95366623805AC0D90D36D0D79C43406B0DA5F622805AC014DE2FB0D89C434029A5B10724805AC0A83BAAF5D99C4340",-106.00222441666666,39.22532773333334)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=6; SB=2
    for i,(h0,h1) in enumerate([(0.9, 2.95), (4.5, 6.45)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story stone form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
