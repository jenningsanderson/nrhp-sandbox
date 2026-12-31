#!/usr/bin/env python3
"""Kingman Grammar School (86001154), Pine St., Kingman.
Evidence: 1928 Kingman Grammar School, Period Revival/Palo Christi, concrete/stucco, dims c.250x60ft, hip roof flush eaves, 6/6 awning steel-frame windows with hoods, flush double-door entry with tablet/scroll over entry, portico with neo-classical columns, column-flanking entry and band course beneath 2nd-story windows, auditorium on east end (inventory pp.1-2, photo NW). Text not digitized.
MATCH: score39.2 d0.8m area1084.7; footprint includes auditorium/additions, model main long block within footprint width, identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 55.7m at -5.4deg, v depth 20.0m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001154"; NAME='Kingman Grammar School'; GERS="65b8bd2f-c06c-4cc2-b4bb-afdebc003410"
ANG=-5.37; EAVE=7.2; TOTAL=8.7; W=55.7; D=20.0; CU=0.0; CV=0.0
WALL=[0.92, 0.87, 0.74, 1]; ROOF=[0.45, 0.36, 0.30, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stucco"
ANCHOR=(-114.05091552,35.19300667)
FOOTPRINTS=[
 {'gersId': '65b8bd2f-c06c-4cc2-b4bb-afdebc003410', 'version': 1, 'outline': [[-114.0512014, 35.1929832], [-114.0512116, 35.1928952], [-114.0506025, 35.1928481], [-114.0505913, 35.1929445], [-114.0506807, 35.1929515], [-114.0506732, 35.1930158], [-114.0508167, 35.193027], [-114.050797, 35.1931967], [-114.0509313, 35.1932071], [-114.0509528, 35.1930222], [-114.0511176, 35.193035], [-114.0511243, 35.1929772], [-114.0512014, 35.1929832]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000009aa03ce246835cc0b6566aacb398414041cb040d47835cc017c737cab098414022a644123d835cc0414c1d3faf98414093bd4ae33c835cc0b7b8c667b29841407542435a3e835cc0691b7fa2b29841402832ce3a3e835cc03e4ee2bdb4984140cd25b09440835cc05c1fd61bb5984140096f0f4240835cc0fa1862abba984140f0f55a7542835cc071ed9f02bb984140f06888cf42835cc0743392f3b49841400010c18245835cc0dffdf15eb5984140fa21db9e45835cc0d46f157ab39841409aa03ce246835cc0b6566aacb3984140",-114.05091552,35.19300667)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hip roof, 2 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=min(W,D)*0.32,over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.08, 0.18, 0.28, 0.38, 0.62, 0.72, 0.82, 0.92], door t=0.5, 3 side bays/floor)
    s.win(F,0.08,0.95,0.95,2.60,'rect')
    s.win(F,0.18,0.95,0.95,2.60,'rect')
    s.win(F,0.28,0.95,0.95,2.60,'rect')
    s.win(F,0.38,0.95,0.95,2.60,'rect')
    s.win(F,0.62,0.95,0.95,2.60,'rect')
    s.win(F,0.72,0.95,0.95,2.60,'rect')
    s.win(F,0.82,0.95,0.95,2.60,'rect')
    s.win(F,0.92,0.95,0.95,2.60,'rect')
    s.win(Lf,0.25,0.9,0.95,2.60,'rect')
    s.win(Lf,0.50,0.9,0.95,2.60,'rect')
    s.win(Lf,0.75,0.9,0.95,2.60,'rect')
    s.win(Rt,0.25,0.9,0.95,2.60,'rect')
    s.win(Rt,0.50,0.9,0.95,2.60,'rect')
    s.win(Rt,0.75,0.9,0.95,2.60,'rect')
    s.win(Bk,0.3,0.9,0.95,2.60,'rect'); s.win(Bk,0.7,0.9,0.95,2.60,'rect')
    s.win(F,0.08,0.95,4.55,6.20,'rect')
    s.win(F,0.18,0.95,4.55,6.20,'rect')
    s.win(F,0.28,0.95,4.55,6.20,'rect')
    s.win(F,0.38,0.95,4.55,6.20,'rect')
    s.win(F,0.62,0.95,4.55,6.20,'rect')
    s.win(F,0.72,0.95,4.55,6.20,'rect')
    s.win(F,0.82,0.95,4.55,6.20,'rect')
    s.win(F,0.92,0.95,4.55,6.20,'rect')
    s.win(Lf,0.25,0.9,4.55,6.20,'rect')
    s.win(Lf,0.50,0.9,4.55,6.20,'rect')
    s.win(Lf,0.75,0.9,4.55,6.20,'rect')
    s.win(Rt,0.25,0.9,4.55,6.20,'rect')
    s.win(Rt,0.50,0.9,4.55,6.20,'rect')
    s.win(Rt,0.75,0.9,4.55,6.20,'rect')
    s.win(Bk,0.3,0.9,4.55,6.20,'rect'); s.win(Bk,0.7,0.9,4.55,6.20,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-3.00,3.00,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-2.75,V1+1.75,0.28,3.4,0.13)
    s.column(0.00,V1+1.75,0.28,3.4,0.13)
    s.column(2.75,V1+1.75,0.28,3.4,0.13)
    s.box(-3.25,3.25,V1-0.2,V1+2.25,3.4,3.6799999999999997,mat='roof')  # porch roof
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.band(U0,U1,V0,V1,3.9,4.15,mat='trim',off=0.08)
    s.box(CU-2.2,CU+2.2,V1,V1+0.3,5.6,6.4,mat='trim')  # entry tablet
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): roof muted/lowered, large hooded 6/6 windows both floors, tall columned portico with pediment and double doors, lower east auditorium volume
    for _t in (0.08,0.18,0.28,0.38,0.62,0.72,0.82,0.92):  # large 6/6 awning steel windows + hoods, front wall
        s.win(F,_t,2.3,0.95,3.05,'rect'); s.win(F,_t,2.3,4.35,6.45,'rect')
        _u=U0+_t*W; s.box(_u-1.35,_u+1.35,V1-0.05,V1+0.55,3.08,3.32,mat='trim'); s.box(_u-1.35,_u+1.35,V1-0.05,V1+0.55,6.48,6.72,mat='trim')
    for _u in (-3.4,-1.7,1.7,3.4): s.column(_u,V1+2.15,0.28,5.6,0.24)  # neo-classical portico columns
    s.box(-4.4,4.4,V1,V1+2.7,0,0.35,mat='trim'); s.box(-4.4,4.4,V1-0.1,V1+2.8,5.6,5.95,mat='trim')
    s.pyramid(CU,V1+1.35,4.4,1.45,5.95,7.0,mat='wall')  # portico pediment
    s.win(F,0.5,2.2,0.25,3.3,'door')  # flush double-door entry
    s.box(U1-11,U1-0.3,V0+1.5,V1-1.5,0,5.6,mat='wall')  # east auditorium volume, lower than main block
    s.box(U1-11.3,U1,V0+1.2,V1-1.2,5.6,6.0,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.0m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
