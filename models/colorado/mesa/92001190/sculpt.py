#!/usr/bin/env python3
"""Denver and Rio Grande Western Railroad Depot (92001190), 119 Pitkin Ave., Grand Junction, Colorado.
Evidence: Section 7 + Photo 1 viewed: white brick terra cotta depot two-story rectangle symmetrical bays pilasters, single-story SE wing, central entry oak doors transom round window stepped parapet two-story columns, three windows each side round-headed second.
MATCH: score90 point-in margin58; 328m2 main, wing separate footprint rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -51.0deg, W=29.2m D=11.6m centred CU=-0.11 CV=-0.16 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="92001190"; NAME='Denver and Rio Grande Western Railroad Depot'; GERS="d9d3a42b-9da9-4d71-bf9e-ff2f5e9cf7fb"
ANG=-51.0; EAVE=7.2; TOTAL=10.0; W=29.2; D=11.6; CU=-0.11; CV=-0.16
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.5, 0.44, 0.4, 1]; ACCENT=[0.76, 0.62, 0.5, 1]; TEXTURE='brick'
ANCHOR=(-108.569880875,39.06408045)
FOOTPRINTS=[
 {'gersId': 'd9d3a42b-9da9-4d71-bf9e-ff2f5e9cf7fb', 'version': 1, 'outline': [[-108.5700379, 39.0641465], [-108.569823, 39.0639485], [-108.5697251, 39.064011], [-108.5699375, 39.0642158], [-108.5700379, 39.0641465]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000C17E3E807B245BC091D3D7F3358843408D60E3FA77245BC06B10E6762F884340760D446076245BC0C9CA2F8331884340E5D022DB79245BC078712C3938884340C17E3E807B245BC091D3D7F335884340",-108.569880875,39.06408045)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,4,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=7; SB=3
    for i,(h0,h1) in enumerate([(0.9, 3.05), (4.6, 6.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'arch')
            s.win(Bk,t,1.05,h0,h1,'arch')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'arch')
            s.win(Rt,t,1.05,h0,h1,'arch')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-2.4,CU+2.4,CV+D2-0.3,CV+D2+0.5,7.2,9.0,mat='wall')
    for u in (CU-3.2,CU+3.2): s.column(u,CV+D2+0.5,0.6,7.0,0.3)
    s.box(CU+W2,CU+W2+7,CV-3.4,CV+3.4,0,3.8,mat='wall')
    s.roof_hip(CU+W2,CU+W2+7,CV-3.4,CV+3.4,3.8,5.6,2.4,over=0.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story depot form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
