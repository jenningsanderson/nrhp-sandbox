#!/usr/bin/env python3
"""Beaumont Hotel (73000483), US 550, Ouray.
Evidence: Imposing three-story brick-and-wood painted hotel; west front + south side corner facades, stone string course between first/second floors; plain entablature, mansard roof tiled/slated; double-hung windows, main floor colored-glass transoms, entrances with porches supporting balconies above; third-story segmental dormers; main corner tower + two minor towers (north end west facade, east end south facade) hipped roofs, pilasters, main tower vane; photo 1 viewed confirms corner tower/mansard/balconies.
MATCH: score56.6 dist5.2m area1001m2 name-sim0.88 Beaumont Hotel & Spa, margin39.9; footprint 45.4x24.2m includes later/rear mass, model main block inside it. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 42.0m at 0deg, v depth 22.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000483"; NAME="Beaumont Hotel"; GERS="61aa4f16-5735-4364-80f3-c40f0e846499"
ANG=0; EAVE=10.5; TOTAL=13.2; W=42.0; D=22.0; CX=0; CY=0
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.28, 0.27, 0.3, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-107.67116465833334,38.02187876666667)
FOOTPRINTS=[
 {'gersId': '61aa4f16-5735-4364-80f3-c40f0e846499', 'version': 2, 'outline': [[-107.6709321, 38.0218529], [-107.6708176, 38.0218519], [-107.6708153, 38.02201], [-107.6713326, 38.0220147], [-107.6713335, 38.0219472], [-107.6713199, 38.0219471], [-107.6713211, 38.0218638], [-107.6713341, 38.0218639], [-107.6713351, 38.0217959], [-107.6712509, 38.0217951], [-107.6712508, 38.0218028], [-107.6709329, 38.0217999], [-107.6709321, 38.0218529]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000008bd5308df0ea5ac050696913cc0243403365f1aceeea5ac080ed050bcc02434003ca4ba3eeea5ac0ad174339d1024340466f021df7ea5ac00044b060d102434064cdc820f7ea5ac0901e752acf024340dbe9bde7f6ea5ac0fb5e9e29cf0243405867c6ecf6ea5ac0affbd86ecc024340220c4d23f7ea5ac044bbaf6fcc0243400aca7e27f7ea5ac0ecd74235ca02434047ba55c6f5ea5ac045db8c2eca0243407c5aeac5f5ea5ac00a7b246fca024340ded38b90f0ea5ac02dc7d056ca0243408bd5308df0ea5ac050696913cc024340",-107.67116465833334,38.02187876666667)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,10.5)
    s.roof_hip(X0,X1,Y0,Y1,10.5,13.2,7.04,over=0.35)
    # Stage 2: openings/features
    for seg,n in ((F,9),(Bk,9)):
        for i in range(n):
            t=(i+0.5)/n; s.win(seg,t,1.1,1.0,3.6,'arch'); s.win(seg,t,1.1,4.6,7.6,'arch'); s.win(seg,t,1.0,8.2,10.0,'arch')
    for seg in (Lf,Rt):
        for t in (0.2,0.4,0.6,0.8):
            s.win(seg,t,1.1,1.0,3.6,'arch'); s.win(seg,t,1.1,4.6,7.6,'arch'); s.win(seg,t,1.0,8.2,10.0,'arch')
    s.win(F,0.5,1.8,0.2,3.6,'door'); s.win(Lf,0.5,1.6,0.2,3.6,'door')
    # Stage 3: materials/refinement
    # corner main tower (SW in frame) + two minor towers
    for (tx,ty,th,tw) in ((X0+2.6,Y0+2.6,17.5,5.2),(X0+2.4,Y1-2.4,14.5,4.8),(X1-2.4,Y0+2.4,14.5,4.8)):
        s.walls(tx-tw/2,tx+tw/2,ty-tw/2,ty+tw/2,0,th-3.2)
        s.pyramid(tx,ty,tw/2+0.3,tw/2+0.3,th-3.2,th)
        s.box(tx-0.12,tx+0.12,ty-0.12,ty+0.12,th,th+0.9,mat='trim')
    for t in (0.15,0.3,0.45,0.6,0.75,0.9):
        s.dormer(X0+W*t,Y1-0.4,'N',10.7,w=1.2,h=1.6,depth=1.4)
        s.dormer(X0+W*t,Y0+0.4,'S',10.7,w=1.2,h=1.6,depth=1.4)
    s.band(X0,X1,Y0,Y1,3.9,4.25,mat='trim',off=0.1)
    s.band(X0,X1,Y0,Y1,10.1,10.5,mat='trim',off=0.12)
    s.box(X0+W*0.38,X0+W*0.62,Y1,Y1+1.8,3.9,4.1,mat='trim')
    for u in (X0+W*0.4,X0+W*0.5,X0+W*0.6): s.column(u,Y1+1.6,0.2,3.9,0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 13.2m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
