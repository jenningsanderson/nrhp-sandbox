#!/usr/bin/env python3
"""Kauffman, William, House (82001014), Silver St., Rico.
Evidence: Two-story brick residence 1891-92, 25x35ft long axis nearly east-west; flat roof pitched ~2in/12 front-to-back; wood cornice east(front)/south, surviving east; recessed brick panels containing bays; east facade arched entrance with transom + large window first level, two segmentally arched bays second; south central entrance + large window, three arched bays above; north two bays one per floor; porch west/south originally, now gone (not modelled).
MATCH: score39.2 dist0.8m area97m2, 11.4x8.5m vs text 10.7x7.6m; margin14.2 over named hotel 188m away. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.7m at 0deg, v depth 7.6m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001014"; NAME="Kauffman, William, House"; GERS="b6f7eb82-8e25-49bd-b452-b6bbf2753c92"
ANG=0; EAVE=6.8; TOTAL=7.3; W=10.7; D=7.6; CX=0; CY=0
WALL=[0.58, 0.28, 0.2, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-108.0297285,37.6931085)
FOOTPRINTS=[
 {'gersId': 'b6f7eb82-8e25-49bd-b452-b6bbf2753c92', 'version': 1, 'outline': [[-108.029664, 37.693147], [-108.029793, 37.693147], [-108.029793, 37.69307], [-108.029664, 37.69307], [-108.029664, 37.693147]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009677d503e6015bc00729780ab9d842409529e620e8015bc00729780ab9d842409529e620e8015bc05beb8b84b6d842409677d503e6015bc05beb8b84b6d842409677d503e6015bc00729780ab9d84240",-108.0297285,37.6931085)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,6.8)
    s.box(X0-0.12,X1+0.12,Y0-0.12,Y1+0.12,6.8,7.08,mat='roof')
    s.band(X0,X1,Y0,Y1,6.45,7.05,mat='wall',off=0.07)
    # Stage 2: openings/features
    s.win(Rt,0.35,1.4,0.3,2.9,'door'); s.win(Rt,0.72,1.5,1.0,3.0,'arch')
    s.win(Rt,0.3,1.1,4.0,6.2,'arch'); s.win(Rt,0.7,1.1,4.0,6.2,'arch')
    for t in (0.25,0.5,0.75): s.win(F,t,1.1,4.0,6.2,'arch')
    s.win(F,0.5,1.3,0.3,2.9,'door'); s.win(F,0.22,1.4,1.0,3.0,'arch'); s.win(F,0.78,1.4,1.0,3.0,'arch')
    s.win(Bk,0.5,1.1,1.0,3.0,'arch'); s.win(Bk,0.5,1.1,4.0,6.2,'arch')
    s.win(Lf,0.5,1.1,1.0,3.0,'arch'); s.win(Lf,0.5,1.1,4.0,6.2,'arch')
    # Stage 3: materials/refinement
    s.band(X0,X1,Y0,Y1,6.35,6.8,mat='trim',off=0.12)
    s.band(X0,X1,Y0,Y1,3.35,3.6,mat='trim',off=0.06)
    s.steps(Rt,0.35,w=2.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.3m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
