#!/usr/bin/env python3
"""Featherville School (100004709), 4348 N. Pine-Featherville Rd., Featherville, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
Ca.1912 one-room school, 26x32 ft, white clapboard, steep corrugated-metal front gable (peak 26 ft 4 in), bell cupola at front peak (31 ft), central north porch 12x8 ft with open-timbered gable on two posts, double entry doors, six banked 3x6 ft 1/1 sash on west, small square entry-hall window west, symmetrical fixed window east, rear door no windows, inset brick chimney at rear. Photos 1-3 viewed: exterior SE, primary north elevation, west elevation with banked windows.
MATCH: Top candidate score 90 point-in-footprint, 101 m2, 11.3x9.0 m vs documented 9.8x7.9 m plus porch; margin decisive. Rejected Featherville Saloon/cafe name-similar blocks 360 m away.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -161deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100004709"; NAME='Featherville School'; GERS="893cbcd9-394b-43a5-8825-f89aece2f45e"
ANG=-161; EAVE=3.6; TOTAL=9.5; W=8.9; D=11.3
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.62, 0.66, 0.68, 1]; ACCENT=[0.35, 0.33, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-115.2595114,43.6090250)
FOOTPRINTS=[
 {'gersId': '893cbcd9-394b-43a5-8825-f89aece2f45e', 'version': 3, 'outline': [[-115.259535, 43.608976], [-115.25943, 43.609002], [-115.259476, 43.609099], [-115.259581, 43.609072], [-115.259535, 43.608976]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b64ab0389cd05cc04206f2ecf2cd45407b6649809ad05cc06b990cc7f3cd4540348639419bd05cc05e83bef4f6cd45406e6aa0f99cd05cc064744012f6cd4540b64ab0389cd05cc04206f2ecf2cd4540",-115.2595114,43.6090250)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,8.0,axis='v',over=0.45)
    # openings/features
    F=((-W2,-D2),(W2,-D2)); s.win(F,0.5,1.85,0.35,2.5,'door')
    s.win(F,0.5,0.7,4.6,5.6,'rect')
    for i in range(6): s.win(((-W2,D2),(-W2,-D2)),0.30+i*0.11,0.92,1.15,2.95,'rect')
    s.win(((-W2,D2),(-W2,-D2)),0.13,0.72,1.5,2.3,'rect')
    s.win(((W2,-D2),(W2,D2)),0.16,0.72,1.5,2.3,'rect')
    s.win((( -W2,D2),(W2,D2)),0.62,0.95,0.3,2.4,'door')
    # refinement
    s.roof_gable(-1.85,1.85,-D2-2.45,-D2+0.1,3.15,4.75,axis='v',over=0.25)
    for u in (-1.65,1.65): s.column(u,-D2-2.25,0.3,3.15,0.09)
    s.box(-1.95,1.95,-D2-2.5,-D2,0,0.32,mat='accent')
    s.walls(-0.55,0.55,-D2+0.55,-D2+1.65,7.55,8.75)
    s.roof_gable(-0.55,0.55,-D2+0.55,-D2+1.65,8.75,9.45,axis='v',over=0.18)
    s.chimney(0.9,D2-0.7,6.8,8.6,0.55)
    s.brackets(((-W2,-D2-0.1),(W2,-D2-0.1)),3.55,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 9.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
