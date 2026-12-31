#!/usr/bin/env python3
"""Vail Post Office, Old (11000044), 13105 E Colossal Cave Rd, Vail.
Evidence: 1908 single-story adobe (west) + stone-rubble (east) post office, 50x21 ft, corrugated tin roof, 1070 sq ft. Section 7 read; photos in text PDF.
MATCH: score39.7 dist0.3m area135m2; documented 15.2x6.4m fits footprint diagonal. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 15.2m at -23.9deg, v depth 6.4m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000044"; NAME="Vail Post Office, Old"; GERS="3a0f5561-e1cd-4360-b0a3-05657478860a"
ANG=-23.9; EAVE=3.1; TOTAL=4.3; W=15.2; D=6.4
WALL=[0.86, 0.74, 0.56, 1]; ROOF=[0.52, 0.52, 0.5, 1]; ACCENT=[0.12, 0.15, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-110.71253396,32.04772676)
FOOTPRINTS=[{'gersId': '3a0f5561-e1cd-4360-b0a3-05657478860a', 'version': 1, 'outline': [[-110.7124579, 32.047724], [-110.712603, 32.0477969], [-110.7126486, 32.0477316], [-110.7125024, 32.0476573], [-110.7124579, 32.047724]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b81105e998ad5bc0fe9dedd11b06404004029d499bad5bc0d32c75351e06404092a2df089cad5bc02d7eae111c0640409494aaa399ad5bc0347568a219064040b81105e998ad5bc0fe9dedd11b064040",-110.71253396,32.04772676)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # west adobe (lime-plastered) / east stone-rubble (roof mat = grey stone, panelized rubble blocks)
    s.walls(-7.6,1.5,-3.2,3.2,0,3.1)
    s.walls(1.5,7.6,-3.2,3.2,0,3.1,mat='roof')
    s.roof_gable(-7.6,7.6,-3.2,3.2,3.1,4.3,axis='u',over=0.35)
    for row in range(6):
        h0=0.25+row*0.48
        for i in range(6):
            u=1.9+i*0.95+(0.45 if row%2 else 0)
            if u>7.3: continue
            m='trim' if (i+row)%3==0 else 'roof'
            s.box(u,u+0.82,3.2,3.30,h0,h0+0.40,mat=m); s.box(u,u+0.82,-3.30,-3.2,h0,h0+0.40,mat=m)
        for i in range(6):
            v=-2.9+i*0.95+(0.45 if row%2 else 0)
            if v>2.8: continue
            s.box(7.6,7.70,v,v+0.82,h0,h0+0.40,mat='trim' if (i+row)%3==1 else 'roof')
    # documented rhythm: centre doorway, paired windows each side, small east stone window
    s.win(F,0.5,1.15,0.15,2.5,'door')
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,0.95,1.1,2.5)
    for t in (0.20,0.50,0.80): s.win(Bk,t,0.9,1.1,2.5)
    s.win(Lf,0.5,0.9,1.1,2.5); s.win(Rt,0.5,0.8,1.25,2.35)
    s.band(-7.6,7.6,-3.2,3.2,0,0.45,mat='trim',off=0.06)
    s.box(1.35,1.65,-3.35,3.35,0,3.15,mat='trim')
    s.steps(F,0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 4.3m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
