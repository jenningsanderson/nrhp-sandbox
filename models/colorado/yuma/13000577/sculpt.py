#!/usr/bin/env python3
"""Cliff Theater (13000577), 420 Main St., Wray.
Evidence (text-only (photos not digitized)): 1949-50 rectangular theater 2-story west facade Permastone/stucco sand/terra-cotta, 1-story auditorium east shed metal roof, neon canopied marquee, recessed glass doors poster cases, inset 2nd casements. Photos not digitized.
MATCH: candidate#0 score115.0 dist0.0m area722m2 name=Cliff Theater evidence=['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Cliff Theater'"]; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 42.4m at 0.1deg, v depth 17.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='13000577'; NAME='Cliff Theater'; GERS='6952abfa-605a-4282-9975-45ee939ebf65'
ANG=0.1; EAVE=7.8; TOTAL=9.2; W=42.4; D=17.1
WALL=[0.82, 0.7, 0.55, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco/Permastone'
ANCHOR=(-102.22164832000001, 40.07739452)
FOOTPRINTS=[{"gersId":'6952abfa-605a-4282-9975-45ee939ebf65',"version":1,"outline":[[-102.2214491, 40.0774563], [-102.2219467, 40.0774554], [-102.2219455, 40.0773026], [-102.2214512, 40.077302], [-102.2214491, 40.0774563]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000a28ed8382c8e59c041af8916ea094440217dee5f348e59c005f3fc0eea094440a4ffe55a348e59c0a972350de50944403d6aa7412c8e59c02cf52c08e5094440a28ed8382c8e59c041af8916ea094440',-102.22164832000001,40.07739452)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_shed_v(-W2,W2,-D2,D2,TOTAL,EAVE,over=0.3)
    # Stage 2: openings/features
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,5.36,'rect')
        s.win(Bk,t,1.05,0.9,5.36,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,0.9,5.36,'rect'); s.win(Rt,t,1.0,0.9,5.36,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.box(-3.6,3.6,D2,D2+2.6,3.1,4.15,mat='accent')  # marquee (lettering not modelled)
    s.column(-3.2,D2+2.3,0,3.1,0.11); s.column(3.2,D2+2.3,0,3.1,0.11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 9.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
