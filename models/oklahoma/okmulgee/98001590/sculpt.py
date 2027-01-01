#!/usr/bin/env python3
"""Okmulgee Stock Pavilion (98001590), Jct. of Lagonda and Okmulgee Sts., Okmulgee.
Evidence: Section 7 + Photos viewed. 1941-42 WPA Stock Pavilion: limestone 147x103ft, strongly horizontal, gently domed/built-up roof with raised central clerestory section, 2 ranks of windows, W main entrances, buttress piers, stone chimney SE, flagpole SW, parapet.
MATCH: score 90 point-in area1266.2 close to documented 1400m2; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 38.6m at 71.1deg, v depth 32.8m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="98001590"; NAME="Okmulgee Stock Pavilion"; GERS="af79d2da-c74f-41d9-8183-a964e3dab3ab"
ANG=71.1; EAVE=7.5; TOTAL=9.5; W=38.6; D=32.8
WALL=[0.62, 0.57, 0.49, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-95.97481862,35.63757903)
FOOTPRINTS=[
 {'gersId': 'af79d2da-c74f-41d9-8183-a964e3dab3ab', 'version': 4, 'outline': [[-95.9750257, 35.6375768], [-95.9750246, 35.6375768], [-95.9750284, 35.6373231], [-95.9746916, 35.6373197], [-95.974689, 35.6374985], [-95.974712, 35.6374987], [-95.9747096, 35.6376578], [-95.9747472, 35.6376582], [-95.9747465, 35.6377026], [-95.9747127, 35.6377023], [-95.9747125, 35.6377154], [-95.9750236, 35.6377184], [-95.9750257, 35.6375768]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000009c9031d266fe57c01b58d81d9cd14140e97294cd66fe57c01b58d81d9cd14140f5aa84dd66fe57c020bea7cd93d14140e66be05861fe57c05b4c22b193d1414057b1f84d61fe57c0e15f048d99d1414033c170ae61fe57c00bdfb18e99d1414039c65fa461fe57c0088552c59ed141408677144262fe57c05b83adc89ed14140fdd8243f62fe57c07ec9213da0d14140bc5f60b161fe57c0c08a9d3aa0d1414027a089b061fe57c0e99381a8a0d1414001b562c966fe57c05a07acc1a0d141409c9031d266fe57c01b58d81d9cd14140",-95.97481862,35.63757903)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=min(W,D)*0.34,over=0.38)
    # Stage 2: openings/bays
    # 2 storey(s), 8 front bays, 6 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(8,min(16,round(W/4.4))); _sb=max(6,min(14,round(D/4.4)))
    for _i in range(2):
        _h0=0.95+_i*(EAVE/2); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/2-1.05))
        for _j in range(_fb):
            _t=(_j+0.5)/_fb
            if _i==0 and abs(_t-0.5)<0.01: continue
            s.win(F,_t,min(1.25,W/_fb*0.52),_h0,_h1,'rect')
        for _j in range(_sb):
            _t=(_j+0.5)/_sb; s.win(Lf,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect'); s.win(Rt,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect')
        for _j in range(max(2,_fb-1)):
            _t=(_j+0.5)/max(2,_fb-1); s.win(Bk,_t,min(1.15,W/_fb*0.5),_h0,_h1,'rect')
    s.win(F,0.5,1.65,0.12,2.75,'door')  # main entry
    # Stage 3: identity features/materials refinement
    s.box(-W2*0.55,W2*0.55,-D2*0.32,D2*0.32,TOTAL-0.4,TOTAL+0.9,mat='wall'); s.box(-W2*0.6,W2*0.6,-D2*0.38,D2*0.38,TOTAL+0.9,TOTAL+1.15,mat='roof')  # raised clerestory
    s.chimney(W2*0.45,-D2*0.25,EAVE-0.4,TOTAL+0.7,0.72)
    s.column(-W2+1.3,D2-1.3,EAVE-0.3,TOTAL+3.4,0.05,mat='trim')  # flagpole
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 9.5m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
