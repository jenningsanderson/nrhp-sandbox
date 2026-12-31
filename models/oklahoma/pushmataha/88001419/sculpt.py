#!/usr/bin/env python3
"""Fewell School (88001419), Off OK 144, Nashoba.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok2-4. 1936-37 Fewell School: single story L-shaped 28x42 ft with 15x13 ft extension, undressed/uncoursed native sandstone, beaded mortar, sheet-metal intersecting gables, front entry at southeast corner behind double arches, wood sash windows on concrete sills rising to eaves. Photos 151-A/151-B viewed.
MATCH: only candidate, dist 19.3 m, area 135.4 m2, 9.3x14.5 m vs nomination L plan approx 135 m2 -- size convergence, identity_held (score 20.7, no road evidence). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 14.5m at 88.6deg, v 9.3m, front facade at +v (inferred where noted).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001419"; NAME='Fewell School'; GERS="3dc73cad-16ce-4c3d-bb93-07b1dde07608"
ANG=88.62; EAVE=3.4; TOTAL=5.3
U0=-7.25; U1=7.25; V0=-4.67; V1=4.67; CU=-0.000; CV=0.000
WALL=[0.5, 0.42, 0.34, 1]; ROOF=[0.68, 0.69, 0.68, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-95.04295920,34.52157875)
FOOTPRINTS=[{'gersId': '3dc73cad-16ce-4c3d-bb93-07b1dde07608', 'version': 4, 'outline': [[-95.043012, 34.5215142], [-95.0429102, 34.5215122], [-95.0429064, 34.5216433], [-95.0430082, 34.5216453], [-95.043012, 34.5215142]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007a5567b5c0c257c026b330fac04241408c6a6c0abfc257c085bb69e9c042414081327cfabec257c0b9d62835c54241406e1d77a5c0c257c05aceef45c54241407a5567b5c0c257c026b330fac0424140",-95.04295920,34.52157875)
T,_th=uv_transform(ANG)
_ca,_sa=math.cos(math.radians(-ANG)),math.sin(math.radians(-ANG))
UVPTS=[(x*_ca-y*_sa-CU,x*_sa+y*_ca-CV) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1-3.5,V0,V1,EAVE,TOTAL,axis='u',over=0.4)  # main sheet-metal gable
    s.roof_gable(U1-4.6,U1,V0,V1-1.5,EAVE,TOTAL-0.7,axis='v',over=0.35)  # intersecting extension gable
    # Stage 2: openings/features
    s.win(F,0.14,1.35,0.15,2.9,'arch')  # double-arch entry, outer arch
    for t in (0.42,0.62,0.85): s.win(F,t,1.05,0.95,3.25)
    for t in (0.25,0.55,0.82): s.win(Bk,t,1.05,0.95,3.25)
    s.win(Rt,0.45,1.05,0.95,3.25); s.win(Lf,0.5,0.8,2.2,3.2)
    # Stage 3: materials/refinement
    s.box(U0+0.4,U0+2.6,V1,V1+0.55,0,3.15,mat='wall')  # arched entry porch block
    s.win(((U0+0.4,V1+0.55),(U0+2.6,V1+0.55)),0.5,1.25,0.15,2.85,'arch')
    s.chimney(U0+1.2,0,TOTAL-0.8,TOTAL+0.55,0.6,mat='wall')
    s.column(0.5,0,EAVE+0.8,TOTAL+0.35,0.06,mat='accent')  # stovepipe seen in photo
    s.steps(F,0.14,w=1.8,top=0.3,n=2)
    # Stage 5 fix (judge largest discrepancy)
    # L-plan legibility: notch block removed visually by roof/wall emphasis on extension + double-arch entry
    s.box(U1-4.6,U1,V1-1.5,V1,0,EAVE,mat='wall')  # extension leg of L (front-right)
    s.roof_gable(U1-4.6,U1,V1-1.5,V1,EAVE,TOTAL-0.55,axis='v',over=0.3)
    s.win(((U0+0.3,V1+0.62),(U0+2.7,V1+0.62)),0.38,1.05,0.12,2.95,'arch'); s.win(((U0+0.3,V1+0.62),(U0+2.7,V1+0.62)),0.68,0.75,0.12,2.6,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.3m from nomination dims/photo proportion; Overture height None noted, not sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
