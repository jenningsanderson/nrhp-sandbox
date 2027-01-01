#!/usr/bin/env python3
"""Chandler High School (96000372), 515 Steele Ave., Chandler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). WPA Chandler High School T-shaped one/two-story, center two-story wings one-story, polychromatic native limestone, ribbon windows, two white cast belt courses, primary entrance center, side entry porches (photo).
MATCH: score 90.0 dist 0.0m; GERS c902ea3b-5d10-497c-9e21-cdb2b2ad93df v2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u 2.3..20.4 v -38.3..44.8, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000372"; NAME="Chandler High School"; GERS="c902ea3b-5d10-497c-9e21-cdb2b2ad93df"
ANG=0.00; EAVE=4.6; TOTAL=9.2
U0=2.3; U1=20.4; V0=-38.3; V1=44.8
WALL=[0.68, 0.58, 0.46, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-96.88251575,35.70517950)
FOOTPRINTS=[{'gersId': 'c902ea3b-5d10-497c-9e21-cdb2b2ad93df', 'version': 2, 'outline': [[-96.882797, 35.70525], [-96.882797, 35.70505], [-96.882487, 35.70505], [-96.882487, 35.704833], [-96.882289, 35.704833], [-96.882289, 35.705585], [-96.88249, 35.705585], [-96.88249, 35.70525], [-96.882797, 35.70525]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007100fdbe7f3858c083c0caa145da41407100fdbe7f3858c0bc0512143fda41404a09c1aa7a3858c0bc0512143fda41404a09c1aa7a3858c01f12bef737da4140b727486c773858c01f12bef737da4140b727486c773858c02ac6f99b50da4140034356b77a3858c02ac6f99b50da4140034356b77a3858c083c0caa145da41407100fdbe7f3858c083c0caa145da4140",-96.88251575,35.70517950)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.55,mat='wall',off=0.09)
    s.win(Lf,0.100,1.05,1.15,3.45)
    s.win(Lf,0.300,1.05,1.15,3.45)
    s.win(Lf,0.500,1.05,1.15,3.45)
    s.win(Lf,0.700,1.05,1.15,3.45)
    s.win(Lf,0.900,1.05,1.15,3.45)
    s.win(Rt,0.100,1.05,1.15,3.45)
    s.win(Rt,0.300,1.05,1.15,3.45)
    s.win(Rt,0.500,1.05,1.15,3.45)
    s.win(Rt,0.700,1.05,1.15,3.45)
    s.win(Rt,0.900,1.05,1.15,3.45)
    s.win(Bk,0.100,1.05,1.15,3.45)
    s.win(Bk,0.300,1.05,1.15,3.45)
    s.win(Bk,0.500,1.05,1.15,3.45)
    s.win(Bk,0.700,1.05,1.15,3.45)
    s.win(Bk,0.900,1.05,1.15,3.45)
    s.walls(-25.3,2.6,-14.3,7.8,0,4.6); s.box(-25.3,2.6,-14.3,7.8,4.6,5.05,mat='roof')
    s.box(U0,U1,-9.0,9.0,4.6,9.0,mat='wall'); s.box(U0-0.3,U1+0.3,-9.3,9.3,9.0,9.45,mat='roof')
    for i in range(12):
     v=-34.0+i*6.2; s.win(F,(v-V0)/(V1-V0),2.3,1.35,3.75)
    for v in (-5.5,0,5.5): s.win(((U1,-9.0),(U1,9.0)),(v+9)/18,1.5,5.7,8.15)
    s.win(F,0.5,2.2,0.25,3.5,'door')
    s.band(U0,U1,V0,V1,3.95,4.3,mat='trim',off=0.1)
    for v in (-24.0,24.0):
     s.box(U1,U1+2.2,v-2.6,v+2.6,3.35,3.6,mat='roof'); s.win(F,(v-V0)/(V1-V0),1.9,0.25,3.3,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 9.2m from nomination form, photo proportion and footprint height 4.1252899169921875.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
