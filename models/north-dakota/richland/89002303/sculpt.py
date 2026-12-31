#!/usr/bin/env python3
"""Leach Public Library, 417 Second Ave. N., Wahpeton.
Evidence: Leach Public Library, 417 Second Ave N, Wahpeton. Section 7 + Photos 1-3: Neo-Classical, one tall story + raised basement, hipped roof, buff brick variegated, large arched windows rhythmic with soldier coursing/limestone sills, basement windows, limestone cornice/frieze tablets, flush central entrance with engaged Ionic columns/Classical cornice, terraced lawn. Main facade east (photo looking SW), footprint named exact 21.6x13.7m.
Match: certain: score 50.9, Overture name Leach Public Library. GERS 435fdaef-3990-41e7-85fd-c61eb0d4346a v2, score 50.9, 14.1m from NRHP point, 294.9m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-96.60620645, 46.264641499999996), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='89002303'; NAME='Leach Public Library'; GERS='435fdaef-3990-41e7-85fd-c61eb0d4346a'
ANG=0; EAVE=7.8; TOTAL=9.6
WALL=[0.78, 0.66, 0.52, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.2, 0.28, 0.36, 1]; TEXTURE='brick'
ANCHOR=(-96.60620645,46.264641499999996)
FOOTPRINTS=[
 {"gersId": '435fdaef-3990-41e7-85fd-c61eb0d4346a', "version": 2, "outline": [[-96.6060662, 46.2647025], [-96.6063457, 46.2647036], [-96.6063467, 46.2645805], [-96.6060672, 46.2645794], [-96.6060662, 46.2647025]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000810de3c9c92658c0b05582c5e12147407fe4315ece2658c01591bccee121474067a26362ce2658c0655419c6dd21474069cb14cec92658c00019dfbcdd214740810de3c9c92658c0b05582c5e1214740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-10.8,10.8,-6.9,6.9,0,7.8)
    s.roof_hip(-10.8,10.8,-6.9,6.9,7.8,9.6,5)

def identity(s):
    row(s,((10.8,-6.9),(10.8,6.9)),[0.16,0.84],1.9,2.6,6.8,"arch")
    s.win(((10.8,-6.9),(10.8,6.9)),0.5,2.2,0.5,4.4,"door")
    s.win(((10.8,-6.9),(10.8,6.9)),0.5,1.9,4.8,6.9,"arch")
    for seg in [((-10.8,-6.9),(10.8,-6.9)),((10.8,6.9),(-10.8,6.9))]:
        row(s,seg,[0.16,0.38,0.62,0.84],1.9,2.6,6.8,"arch")
        row(s,seg,[0.16,0.38,0.62,0.84],1.4,0.5,1.7)
    row(s,((-10.8,6.9),(-10.8,-6.9)),[0.25,0.5,0.75],1.9,2.6,6.8,"arch")

def finish(s):
    s.band(-10.8,10.8,-6.9,6.9,7.35,7.85,mat="trim",off=0.14)
    s.band(-10.8,10.8,-6.9,6.9,2.05,2.35,mat="trim",off=0.08)
    for v in (-1.7,1.7): s.column(11.25,v,0.5,6.9,0.26)
    s.box(10.8,11.6,-2.2,2.2,6.9,7.5,mat="trim")
    s.steps(((10.8,-6.9),(10.8,6.9)),0.5,w=3.2,top=0.7,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m tall story + basement, hip ridge 9.6m; Overture height 7.12m corroborates.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
