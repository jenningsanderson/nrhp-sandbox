#!/usr/bin/env python3
"""House at 809 Grand View (86001144), 809 Grand View, Kingman.
Evidence: Post-1923 Spanish Colonial Revival, 1 story 37x25ft, frame/stucco, gable+hip+flat Spanish-tile roof, flat parapet/boxed eaves, multi-lite and 1/1 windows, recessed porch entry offset in facade, square corner tower and recessed central entry (inventory form pp.1-2, photo NW). Text PDF not digitized (placeholder).
MATCH: score37.0 d3.0m area205.4, margin 9.9; footprint larger than 37x25ft inventory dims (additions/merged), model uses inventory width, identity_held footprint-too-big. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.3m at 179.6deg, v depth 11.0m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001144"; NAME='House at 809 Grand View'; GERS="33c7c3df-cf2e-47b8-b15c-aadfb24ff302"
ANG=179.60; EAVE=3.4; TOTAL=6.0; W=11.3; D=7.6; CU=0.0; CV=0.0
WALL=[0.92, 0.87, 0.74, 1]; ROOF=[0.62, 0.32, 0.2, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stucco"
ANCHOR=(-114.06159562,35.19602608)
FOOTPRINTS=[
 {'gersId': '33c7c3df-cf2e-47b8-b15c-aadfb24ff302', 'version': 4, 'outline': [[-114.0615238, 35.1960182], [-114.0615229, 35.1961247], [-114.0616851, 35.1961256], [-114.0616858, 35.1960445], [-114.0616469, 35.1960443], [-114.0616477, 35.1959501], [-114.0616021, 35.1959498], [-114.0616017, 35.1959967], [-114.0615561, 35.1959964], [-114.0615559, 35.1960184], [-114.0615238, 35.1960182]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000003e3b8501f0835cc0dc35d71f1799414020ddbefdef835cc00a383a9d1a994140a2c90fa6f2835cc046f4c6a41a9941402b68ffa8f2835cc0c40776fc1799414096d9d605f2835cc09a88c8fa17994140e9d73109f2835cc0ef9293e4149941405b37ef49f1835cc031540fe21499414031b84148f1835cc0dd4f7c6b16994140a317ff88f0835cc01e11f868169941400e582888f0835cc006b58421179941403e3b8501f0835cc0dc35d71f17994140",-114.06159562,35.19602608)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hip roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.2,U1+0.2,V0-0.2,V1+0.2,EAVE-0.15,EAVE+0.35,mat='wall')  # mostly flat roof behind parapet (stage-5)
    s.band(U0,U1,V0,V1,EAVE+0.35,EAVE+0.75,mat='trim',off=0.12)  # parapet coping
    # Stage 2: openings/features on modelled walls (front bays [0.18, 0.82], door t=0.5, 3 side bays/floor)
    s.win(F,0.18,0.95,1.00,2.70,'arch')
    s.win(F,0.82,0.95,1.00,2.70,'arch')
    s.win(Lf,0.25,0.9,1.00,2.70,'arch')
    s.win(Lf,0.50,0.9,1.00,2.70,'arch')
    s.win(Lf,0.75,0.9,1.00,2.70,'arch')
    s.win(Rt,0.25,0.9,1.00,2.70,'arch')
    s.win(Rt,0.50,0.9,1.00,2.70,'arch')
    s.win(Rt,0.75,0.9,1.00,2.70,'arch')
    s.win(Bk,0.3,0.9,1.00,2.70,'arch'); s.win(Bk,0.7,0.9,1.00,2.70,'arch')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-3.50,3.50,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-3.25,V1+1.75,0.28,3.15,0.13)
    s.column(-1.08,V1+1.75,0.28,3.15,0.13)
    s.column(1.08,V1+1.75,0.28,3.15,0.13)
    s.column(3.25,V1+1.75,0.28,3.15,0.13)
    s.box(-3.75,3.75,V1-0.2,V1+2.25,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.box(U0,U0+2.6,V1-2.6,V1,0,4.6,mat='wall')  # square corner tower
    s.pyramid(U0+1.3,V1-1.3,1.55,1.55,4.6,5.6)
    s.win(F,0.18,0.9,1.0,2.6,'arch')
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): flat/parapet main roof (tile only tower/gable), depth cut to 37x25ft plan, bolder corner tower and offset arched recessed entry
    s.box(U0,U0+2.8,V1-2.8,V1+0.05,0,4.9,mat='wall')  # square corner tower, tile cap only here
    s.pyramid(U0+1.4,V1-1.4,1.75,1.75,4.9,6.0)
    s.win(((U0,V1+0.06),(U0+2.8,V1+0.06)),0.5,1.0,1.1,2.8,'arch')
    s.roof_gable(1.2,5.2,V1-2.6,V1+0.1,3.55,4.7,axis='v',over=0.2)  # tile gable portion
    s.win(F,0.62,1.5,0.25,2.9,'arch')  # recessed porch entry, offset
    s.band(U0,U1,V0,V1,3.15,3.4,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.2m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
