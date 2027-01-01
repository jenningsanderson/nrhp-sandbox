#!/usr/bin/env python3
"""Milaca Municipal Hall (85002201), 145 Central Ave, S., Milaca. Evidence: 1936 WPA Milaca Municipal Hall, one story rectangular approx40x60ft, fieldstone foundation/exterior walls, poured concrete entry steps/sill/roof coping/belt course above stone foundation, central entry to auditorium, rear ca.1890 brick fire hall approx30x60ft 2x6 bays incorporated. Photo looking southeast viewed: central projecting arched entry bay, stepped parapet, flat roof, paired windows. MATCH: Choose 50da0a7e score36.9 dist3.1m area244.3m2 24.2x10.0m (front fieldstone hall); margin1.4 over a2bad98d 375.7m2 north polygon interpreted as rear fire-hall/separate footprint, not modelled - identity_held, one-of-several risk. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at 10.4deg, footprint extent 24.2x10.0m, front per body comments. No procedural generator; explicit dimensions from evidence."""
import math,sys
from pathlib import Path
REF="85002201"; NAME='Milaca Municipal Hall'; GERS="50da0a7e-c232-4ff0-b886-f11c8c1c8d3d"
ANG=10.4; EAVE=5.2; TOTAL=6.4; W=24.22; D=10.04; CU=0.00; CV=-0.00
WALL=[0.48, 0.42, 0.36, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-93.65099478,45.75403120)
FOOTPRINTS=[{'gersId':'50da0a7e-c232-4ff0-b886-f11c8c1c8d3d','version':1,'outline':[[-93.6508533, 45.7540955], [-93.6511598, 45.7540561], [-93.6511363, 45.7539669], [-93.6508297, 45.7540063], [-93.6508533, 45.7540955]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor,footprint_from_wkb,uv_transform,ModelSpec,write_model
PTS=footprint_from_wkb("01030000000100000005000000987f9994a76957c0c7478b3386e04640135e279aac6957c0b66c08e984e04640436f9637ac6957c01de2c4fc81e04640fe309d31a76957c02ebd474783e04640987f9994a76957c0c7478b3386e04640",-93.65099478,45.75403120)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # centre model on footprint uv bbox centre
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.2,EAVE+0.15,mat='roof')  # flat roof/coping
    s.walls(-2.3,2.3,D2-0.3,D2+1.15,0,6.15)  # central entry projection (front +v NW)
#S2
    for t in (0.10,0.24,0.76,0.90): s.win(F,t,1.35,1.5,3.9)
    s.win(((-2.3,D2+1.15),(2.3,D2+1.15)),0.5,1.7,0.35,3.5,'door'); s.win(((-2.3,D2+1.15),(2.3,D2+1.15)),0.5,1.7,3.7,5.35,'arch')  # arched transom/mural panel
    for t in (0.16,0.36,0.56,0.76): s.win(Bk,t,1.25,1.5,3.8)
    for t in (0.35,0.65): s.win(Lf,t,1.15,1.5,3.8); s.win(Rt,t,1.15,1.5,3.8)
#S3
    s.band(-W2,W2,-D2,D2,4.85,5.2,mat='trim',off=0.13)  # concrete coping
    s.band(-W2,W2,-D2,D2,0.95,1.3,mat='trim',off=0.1)  # belt above foundation
    s.band(-W2,W2,-D2,D2,0,0.95,mat='accent',off=0.08)
    s.box(-2.55,2.55,D2+0.85,D2+1.3,6.15,6.4,mat='trim')  # stepped parapet cap
    s.box(-1.5,1.5,D2+1.12,D2+1.28,5.45,6.05,mat='accent')  # entry plaque panel, lettering not modelled
    s.chimney(-W2+2.4,-1.5,5.0,6.7,0.8)
    s.steps(((-2.3,D2+1.15),(2.3,D2+1.15)),0.5,w=3.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 6.4m from nomination form, photo proportion and footprint extent; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
