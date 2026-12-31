#!/usr/bin/env python3
"""Wheelock Church (72001464), 2 mi. NE of Millerton, Millerton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1846 stone Wheelock Mission Church, approx 40x50 ft, 20-inch hand-chiseled stone walls, deeply recessed tall windows, plain west front entrance, wooden steeple approx 35 ft over front, vaulted ceiling/balcony inside. Photo viewed: gable roof, 4 tall side windows, louvered gable vent.
MATCH: nearest 20.9m score19.1, 224m2 16.9x13.3m fits 40x50ft church; assumptive <=25m, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.2m at -12deg, v depth 15.2m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72001464"; NAME="Wheelock Church"; GERS="ba9e5bf1-27ef-46dc-b38d-a8d41c5f8b7d"
ANG=-12; EAVE=4.6; TOTAL=10.7; W=12.2; D=15.2; OU=0; OV=0
WALL=[0.60, 0.53, 0.43, 1]; ROOF=[0.55, 0.53, 0.5, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="stone"
ANCHOR=(-94.99041113,33.99039337)
FOOTPRINTS=[{'gersId': 'ba9e5bf1-27ef-46dc-b38d-a8d41c5f8b7d', 'version': 4, 'outline': [[-94.990486, 33.9904674], [-94.9905153, 33.99035], [-94.9903362, 33.9903194], [-94.990307, 33.9904367], [-94.990486, 33.9904674]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005649641f64bf57c08860c1a2c7fe404002ec489a64bf57c0fbcbeec9c3fe4040e0c215ab61bf57c013cc3dc9c2fe4040fe7f9c3061bf57c00ba139a1c6fe40405649641f64bf57c08860c1a2c7fe4040",-94.99041113,33.99039337)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,7.0,axis='v',over=0.45)
    # Stage 2: openings/features
    s.win(F,.5,1.3,0.2,2.8,'door'); s.win(F,.18,0.9,1.4,3.6); s.win(F,.82,0.9,1.4,3.6)
    for t in (.18,.42,.66,.88):
     s.win(Lf,t,1.2,0.95,4.05,'arch'); s.win(Rt,t,1.2,0.95,4.05,'arch')
    s.win(F,.5,0.8,5.2,6.2)
    # Stage 3: materials/refinement
    s.box(OU-1.85,OU+1.85,V1-3.0,V1+0.45,4.2,7.7,mat='trim'); s.win(F,.5,1.25,5.55,7.35,'arch')
    s.pyramid(OU,V1-1.25,2.35,2.35,7.7,10.35); s.column(OU,V1-1.25,10.35,TOTAL,0.07,mat='accent')
    s.steps(F,.5,w=2.2,top=0.45,n=3)
    # Stage 5 fix: broader/taller wooden steeple (above), tall arched side
    # windows, darker hand-chiseled stone; louvered gable vent + steeple louvres.
    s.win(F,.5,1.05,5.0,6.35,'arch')
    for du in (-1.05,1.05): s.win(((OU+du-0.45,V1+0.46),(OU+du+0.45,V1+0.46)),.5,0.72,6.15,7.35,'arch')
    s.band(U0,U1,V0,V1,0.0,0.55,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 10.7m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
