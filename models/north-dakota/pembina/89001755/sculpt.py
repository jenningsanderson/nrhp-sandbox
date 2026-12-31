#!/usr/bin/env python3
"""US Customs House and Post Office--Pembina, 125 S. Cavalier St., Pembina.
Evidence: US Customs House and Post Office, Pembina (Photos PDF HTTP 500, Text only): Colonial Revival deep red wire-faced brick, gambrel slate roof, main 2-story block flanked east/west by gambrel wings, flat 1-story wings south, front porch north, 12/12 double-hung white windows, limestone sills/keystones, front dormers gabled with returned eaves/pilasters/round-arch windows, post office entrance SE on Cavalier St. Overture footprint split into pieces; chosen piece is main front block strip (17.6x6.2m in uv, u NW-SE, front NE -v), wings excluded/flagged.
Match: score 37.5 but footprint split; main block piece chosen, wings in adjacent pieces. GERS 2deb3442-8b53-4933-be0c-d5b5401cee23 v1, score 37.5, 2.5m from NRHP point, 106.1m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-97.2444007, 48.966505025000004), never the NRHP point. Frame u at 150deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='89001755'; NAME='US Customs House and Post Office--Pembina'; GERS='2deb3442-8b53-4933-be0c-d5b5401cee23'
ANG=150; EAVE=6.8; TOTAL=10.8
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.2, 0.26, 0.34, 1]; TEXTURE='brick'
ANCHOR=(-97.2444007,48.966505025000004)
FOOTPRINTS=[
 {"gersId": '2deb3442-8b53-4933-be0c-d5b5401cee23', "version": 1, "outline": [[-97.244276, 48.9664895], [-97.2444843, 48.9665677], [-97.2445254, 48.9665206], [-97.2443171, 48.9664423], [-97.244276, 48.9664895]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000a7cccd37a24f58c0b5368dedb57b4840ab387aa1a54f58c05a6f8a7db87b4840a502dd4da64f58c085f46ff2b67b4840a19630e4a24f58c04afc9b61b47b4840a7cccd37a24f58c0b5368dedb57b4840',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-8.8,8.8,-3.1,3.1,0,6.8)
    s.roof_gable(-8.8,8.8,-3.1,3.1,6.8,10.4,axis="u",over=0.35)
    s.walls(-8.8,-5.5,-3.1,3.1,0,6.2)
    s.walls(5.5,8.8,-3.1,3.1,0,6.2)

def identity(s):
    row(s,((-8.8,-3.1),(8.8,-3.1)),[0.12,0.28,0.72,0.88],1.2,1.4,3.8)
    row(s,((-8.8,-3.1),(8.8,-3.1)),[0.12,0.28,0.5,0.72,0.88],1.2,4.4,6.4)
    s.win(((-8.8,-3.1),(8.8,-3.1)),0.5,1.9,0.3,3.5,"door")
    row(s,((8.8,3.1),(-8.8,3.1)),[0.15,0.35,0.55,0.75,0.92],1.2,1.4,3.8)
    row(s,((8.8,3.1),(-8.8,3.1)),[0.15,0.35,0.55,0.75,0.92],1.2,4.4,6.4)

def finish(s):
    for u in (-5.5,0,5.5): s.dormer(u,-2.7,face="S",h_base=7.2,w=1.3,h=1.7,depth=1.8)
    s.box(-2.6,2.6,-5.0,-3.1,3.7,3.95,mat="roof")
    for u in (-2.3,-0.8,0.8,2.3): s.column(u,-4.7,0.3,3.7,0.13)
    s.band(-8.8,8.8,-3.1,3.1,6.45,6.85,mat="trim",off=0.1)
    s.chimney(0,0,10.0,11.6,0.8,mat="wall")
    s.steps(((-8.8,-3.1),(8.8,-3.1)),0.5,w=2.4,top=0.45,n=3)

def refine(s):
    # Flanking gambrel wings + flat south wings + explicit gambrel profile of main block
    for u0,u1 in ((-13.4,-8.55),(8.55,13.4)):
        s.walls(u0,u1,-3.0,3.0,0,5.7)
        s.roof_shed_v(u0,u1,-3.0,-1.15,5.7,8.15,over=0.28)
        s.roof_shed_v(u0,u1,1.15,3.0,8.15,5.7,over=0.28)
        s.roof_gable(u0,u1,-1.2,1.2,8.15,9.35,axis="u",over=0.22)
        s.walls(u0,u1,3.0,6.1,0,3.25)
        s.box(u0-0.15,u1+0.15,2.9,6.25,3.25,3.52,mat="roof")
        row(s,((u0,-3.0),(u1,-3.0)),[0.3,0.7],1.1,1.4,3.8)
        row(s,((u0,-3.0),(u1,-3.0)),[0.3,0.7],1.1,4.3,5.5)
        row(s,((u1,6.1),(u0,6.1)),[0.3,0.7],1.1,1.2,2.8)
        s.band(u0,u1,-3.0,3.0,5.4,5.75,mat="trim",off=0.1)
    s.roof_shed_v(-8.8,8.8,-3.15,-1.25,6.75,9.25,over=0.3)
    s.roof_shed_v(-8.8,8.8,1.25,3.15,9.25,6.75,over=0.3)
    for u in (-5.5,0,5.5):
        s.box(u-0.85,u+0.85,-3.55,-3.25,6.95,8.75,mat="trim")
        s.win(((u-0.62,-3.58),(u+0.62,-3.58)),0.5,0.85,7.25,8.45,"arch")
    s.band(-8.8,8.8,-3.1,3.1,0.12,0.85,mat="trim",off=0.1)
    for u in (-8.55,-5.5,5.5,8.55):
        s.box(u-0.3,u+0.3,-3.38,-3.05,0.8,6.7,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m 2 stories, gambrel top 10.8m inferred from Section 7 dormers; no Overture height.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
