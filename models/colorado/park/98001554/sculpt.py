#!/usr/bin/env python3
"""Jefferson Denver South Park and Pacific Railroad Depot (98001554), Jct. of US 285 and Cty. Rd. 35, Jefferson, Colorado.
Evidence: Section 7 + Photo 1 viewed: c.1880 Late Victorian Stick combination depot one-story frame horizontal siding, broad gable roof wide eaves brackets, end door transom sign, platform doors/windows, wainscot band.
MATCH: score39 dist1m margin15; 213m2 oversize incl platform flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 45.4deg, W=18.4m D=11.5m centred CU=0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="98001554"; NAME='Jefferson Denver South Park and Pacific Railroad Depot'; GERS="f590156f-9585-4382-b814-d62a363f9499"
ANG=45.4; EAVE=3.8; TOTAL=6.4; W=18.4; D=11.5; CU=0.0; CV=0.0
WALL=[0.72, 0.66, 0.56, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-105.80105879999999,39.377178375)
FOOTPRINTS=[
 {'gersId': 'f590156f-9585-4382-b814-d62a363f9499', 'version': 2, 'outline': [[-105.801032, 39.3772739], [-105.8011818, 39.3771556], [-105.8010856, 39.3770828], [-105.8009358, 39.3772012], [-105.801032, 39.3772739]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002BC3B81B44735AC03311DB824AB04340A049079046735AC06BC07BA246B04340FA5289FC44735AC02AF1CA3F44B0434085CC3A8842735AC08801012148B043402BC3B81B44735AC03311DB824AB04340",-105.80105879999999,39.377178375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.8)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=5; SB=2
    for i,(h0,h1) in enumerate([(0.9, 3.25)]):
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
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.9,1.15,mat='trim',off=0.08)
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+1.8,0.25,0.5,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.06m ~eave; ridge form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
