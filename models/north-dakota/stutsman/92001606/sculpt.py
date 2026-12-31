#!/usr/bin/env python3
"""Grace Episcopal Church, Jct. of 2nd Ave. NE. and 4th St. NE., NW corner, Jamestown.
Evidence: Grace Episcopal Church, 2nd Ave NE & 4th St NE NW corner, Jamestown. Section 7 + Photos 1-3: one-story fieldstone Gothic Revival, 1884 gabled nave offset chancel east, south entry porch, vestry north, 1890 flat-roofed parish hall rear (+35ft), 1913 chancel extension + organ bay south, steep gable, pointed-arch stained glass with stone tracery, stepped buttress caps, concrete raking ending in cross, no tower. Overture footprint is merged Jamestown Business Center (9065m2, point-in); church modelled at NW corner near NRHP point, business centre excluded.
Match: point-in merged Business Center footprint (score 90); church at NW corner, principal only. GERS 3112c4eb-deb2-421b-b918-19cd5e3c4dbc v2, score 90.0, 0.0m from NRHP point, 9064.9m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.70645068333333, 46.91129940833333), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='92001606'; NAME='Grace Episcopal Church'; GERS='3112c4eb-deb2-421b-b918-19cd5e3c4dbc'
ANG=0; EAVE=5.5; TOTAL=11.0
WALL=[0.52, 0.46, 0.4, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.22, 0.3, 0.36, 1]; TEXTURE='stone'
ANCHOR=(-98.70645068333333,46.91129940833333)
FOOTPRINTS=[
 {"gersId": '3112c4eb-deb2-421b-b918-19cd5e3c4dbc', "version": 2, "outline": [[-98.705599, 46.9107662], [-98.7056278, 46.9115893], [-98.7062636, 46.9115789], [-98.7062577, 46.9114099], [-98.7064109, 46.9114074], [-98.7064121, 46.9114418], [-98.7065114, 46.9114544], [-98.7065156, 46.9115748], [-98.7069889, 46.9115671], [-98.7069701, 46.9110289], [-98.7069305, 46.9110296], [-98.7069206, 46.9107446], [-98.705599, 46.9107662]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000c845b58828ad58c0aea6a1fc937447408009810129ad58c018714bf5ae744740bc163e6c33ad58c0a19c0d9eae74474015037f5333ad58c015e06014a97447406d4210d635ad58c08c2a68ffa8744740eabf18db35ad58c08b9af91faa7447401350977b37ad58c0cce5ab89aa7447404907358d37ad58c0caeda87bae744740a4085f4e3fad58c0064e113bae744740feaf84ff3ead58c0fd9a51989c744740e0826c593ead58c00fd8309e9c7447409977e62f3ead58c01a01704793744740c845b58828ad58c0aea6a1fc93744740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-36,-12,14,24,0,5.5)
    s.roof_gable(-36,-12,14,24,5.5,9.5,axis="u",over=0.35)
    s.walls(-12,-6,16,22,0,5.0)
    s.roof_gable(-12,-6,16,22,5.0,8.2,axis="u",over=0.3)
    s.walls(-36,-20,4,14,0,4.6)
    s.box(-36,-20,4,14,4.6,4.85,mat="roof")
    s.walls(-18,-13,10,14,0,4.8)
    s.roof_gable(-18,-13,10,14,4.8,7.2,axis="v",over=0.25)

def identity(s):
    row(s,((-36,14),(-12,14)),[0.18,0.42,0.66,0.88],1.5,1.8,4.9,"gothic")
    row(s,((-12,24),(-36,24)),[0.2,0.45,0.7],1.5,1.8,4.9,"gothic")
    s.win(((-6,16),(-6,22)),0.5,2.4,1.6,6.8,"gothic")
    s.win(((-36,24),(-36,14)),0.5,2.0,1.8,6.2,"gothic")
    s.win(((-18,10),(-13,10)),0.5,1.5,0.3,3.0,"door")
    row(s,((-36,4),(-20,4)),[0.25,0.5,0.75],1.4,1.6,3.8,"gothic")

def finish(s):
    for u in (-32,-26,-20,-14):
        s.box(u-0.4,u+0.4,13.4,14.1,0,4.2,mat="wall")
    s.box(-6.3,-5.9,18.7,19.3,8.2,9.6,mat="trim")
    s.chimney(-28,9,4.6,6.8,0.7,mat="wall")
    s.steps(((-18,10),(-13,10)),0.5,w=2.0,top=0.45,n=3)

def refine(s):
    # Blank elevations opened, organ bay, buttresses, tracery (merged trap unchanged)
    row(s,((-12,24),(-36,24)),[0.88],1.5,1.8,4.9,"gothic")
    row(s,((-36,14),(-36,24)),[0.25,0.75],1.3,1.8,4.9,"gothic")
    row(s,((-20,4),(-36,4)),[0.12,0.88],1.35,1.6,3.8,"gothic")
    row(s,((-36,9),(-20,9)),[0.2,0.5,0.8],1.3,1.6,3.8)
    s.walls(-16.5,-12.5,11.2,14.2,0,4.9)
    s.roof_gable(-16.5,-12.5,11.2,14.2,4.9,7.0,axis="v",over=0.25)
    s.win(((-16.5,11.2),(-12.5,11.2)),0.5,1.6,1.7,4.5,"gothic")
    for u in (-32,-26,-20,-14):
        s.box(u-0.52,u+0.52,13.3,14.15,3.85,4.5,mat="trim")
        s.box(u-0.4,u+0.4,23.85,24.65,0,4.2,mat="wall")
        s.box(u-0.52,u+0.52,23.8,24.75,3.85,4.5,mat="trim")
    s.band(-36,-12,14,24,0.1,0.8,mat="trim",off=0.11)
    s.box(-36.28,-35.72,18.72,19.28,8.9,10.55,mat="trim")
    s.box(-36.18,-35.82,18.25,19.75,9.85,10.12,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 5.5m, ridge 9.5m, gable cross 11m from Photos; Overture height is complex mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
