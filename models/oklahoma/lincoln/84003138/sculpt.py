#!/usr/bin/env python3
"""ZCBJ Lodge No. 46 (84003138), S. Barta Ave., Prague.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 1917 two-story red brick ZCBJ Lodge, hip roof straight stack chimney, parapet front/east with arched central crest, east six 1/1 sash semi-elliptical arches, round-arch double door five header rows, five concrete steps, south paired windows fanlights (photo).
MATCH: score 38.5 dist 1.5m; GERS d854cc98-41dc-4c70-9abc-88db7fe5076a v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -16.63..16.63 v -7.01..7.0, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003138"; NAME="ZCBJ Lodge No. 46"; GERS="d854cc98-41dc-4c70-9abc-88db7fe5076a"
ANG=0.00; EAVE=6.8; TOTAL=9.4
U0=-16.63; U1=16.63; V0=-7.01; V1=7.0
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.84, 0.79, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-96.68363925,35.47751737)
FOOTPRINTS=[{'gersId': 'd854cc98-41dc-4c70-9abc-88db7fe5076a', 'version': 4, 'outline': [[-96.6838227, 35.4775741], [-96.6838194, 35.477454], [-96.6834558, 35.4774607], [-96.6834591, 35.4775807], [-96.6838227, 35.4775741]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cb3049c0c32b58c05475ea2521bd4140b4d771b2c32b58c015ac71361dbd4140bd5065bdbd2b58c009d0a56e1dbd4140d4a93ccbbd2b58c0b3d9475d21bd4140cb3049c0c32b58c05475ea2521bd4140",-96.68363925,35.47751737)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,min(U1-U0,V1-V0)*0.34,over=0.45)
    s.win(Lf,0.083,1.0,1.05,2.95); s.win(Lf,0.083,1.0,4.15,6.25)
    s.win(Lf,0.250,1.0,1.05,2.95); s.win(Lf,0.250,1.0,4.15,6.25)
    s.win(Lf,0.417,1.0,1.05,2.95); s.win(Lf,0.417,1.0,4.15,6.25)
    s.win(Lf,0.583,1.0,1.05,2.95); s.win(Lf,0.583,1.0,4.15,6.25)
    s.win(Lf,0.750,1.0,1.05,2.95); s.win(Lf,0.750,1.0,4.15,6.25)
    s.win(Lf,0.917,1.0,1.05,2.95); s.win(Lf,0.917,1.0,4.15,6.25)
    s.win(Rt,0.083,1.0,1.05,2.95); s.win(Rt,0.083,1.0,4.15,6.25)
    s.win(Rt,0.250,1.0,1.05,2.95); s.win(Rt,0.250,1.0,4.15,6.25)
    s.win(Rt,0.417,1.0,1.05,2.95); s.win(Rt,0.417,1.0,4.15,6.25)
    s.win(Rt,0.583,1.0,1.05,2.95); s.win(Rt,0.583,1.0,4.15,6.25)
    s.win(Rt,0.750,1.0,1.05,2.95); s.win(Rt,0.750,1.0,4.15,6.25)
    s.win(Rt,0.917,1.0,1.05,2.95); s.win(Rt,0.917,1.0,4.15,6.25)
    s.win(Bk,0.083,1.0,1.05,2.95); s.win(Bk,0.083,1.0,4.15,6.25)
    s.win(Bk,0.250,1.0,1.05,2.95); s.win(Bk,0.250,1.0,4.15,6.25)
    s.win(Bk,0.417,1.0,1.05,2.95); s.win(Bk,0.417,1.0,4.15,6.25)
    s.win(Bk,0.583,1.0,1.05,2.95); s.win(Bk,0.583,1.0,4.15,6.25)
    s.win(Bk,0.750,1.0,1.05,2.95); s.win(Bk,0.750,1.0,4.15,6.25)
    s.win(Bk,0.917,1.0,1.05,2.95); s.win(Bk,0.917,1.0,4.15,6.25)
    s.box(U1-0.25,U1+0.35,V0,V1,6.6,8.15,mat='wall')
    s.win(((U1+0.35,V0),(U1+0.35,V1)),0.5,3.6,8.0,9.15,'arch')
    s.win(F,0.5,1.7,0.55,3.35,'door'); s.steps(F,0.5,w=2.6,top=0.55,n=5)
    for t in (0.18,0.82): s.win(F,t,1.05,1.2,3.2,'arch')
    for t in (0.22,0.5,0.78): s.win(F,t,1.05,4.15,6.25,'arch')
    s.chimney(-6.0,0,8.0,10.2,0.75,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.4m from nomination form, photo proportion and footprint height 3.8784019947052.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
