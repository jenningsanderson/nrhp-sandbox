#!/usr/bin/env python3
"""US Post Office--Preston Main (89000135), 55 E. Oneida St., Preston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
1940 Classical Revival one-story post office on raised basement, red brick American bond incl. basement, cast stone/limestone/wood detailing, south front flat symmetrical five flat-arched bays (centered entry, two 8/12 double-hung window bays each side, recessed brick panels below sills, cast-stone belt course and parapet coping, fluted pilasters + entablature at entry, seven-light transom, bronze lanterns, nine concrete steps with landing and iron railings, raised brass lettering not modelled), front roof hipped copper-clad, rear flat tar, east/west four window bays each (west niches filled), rear loading platform with marquee, square brick chimney at platform/main juncture east. Photo 1 (south-east) viewed.
MATCH: Chosen 35ae8aad named 'Preston Main Post Office', corrected score 44.0, dist 8.8 m, area 401.7 m2, 19.6x21.2 m; margin over next candidate (7.8). REJECTED supplied-file top candidate dbe296d8 (bogus shifted distance; true dist 133.8 m).
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000135"; NAME="US Post Office--Preston Main"; GERS="35ae8aad-c298-43c6-afe9-a46a513b7dba"
ANG=0.0; EAVE=5.6; TOTAL=8.0
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.36, 0.5, 0.44, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-111.875281875, 42.09653615)
FOOTPRINTS=[
 {'gersId': "35ae8aad-c298-43c6-afe9-a46a513b7dba", 'version': 1, 'outline': [[-111.8753962, 42.0964404], [-111.8751632, 42.096443], [-111.8751677, 42.0966323], [-111.8754004, 42.0966289], [-111.8753962, 42.0964404]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bb82c87d06f85bc0af01b628580c45406aaa82ac02f85bc0cd76853e580c4540ff8062bf02f85bc05f1e7c725e0c4540f139668f06f85bc09aacf6555e0c4540bb82c87d06f85bc0af01b628580c4540",-111.875281875,42.09653615)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-9.79,9.8,-10.58,10.63
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1)); SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,1.5,EAVE,TOTAL,4.2,over=0.35)
    s.box(U0,U1,1.5,V1,EAVE-0.15,EAVE+0.12,mat="roof")
    s.walls(-3.6,3.6,V1,V1+0.0,0,3.4,sides="EW")
    s.win(SEG_S,0.5,2.0,1.5,4.35,"door")
    for t in (0.14,0.32,0.68,0.86): s.win(SEG_S,t,1.35,2.15,4.75,"arch")
    for seg in (SEG_E,SEG_W):
        for t in (0.16,0.38,0.62,0.84): s.win(seg,t,1.25,2.15,4.75,"arch")
    for t in (0.16,0.84): s.win(SEG_N,t,1.25,2.15,4.75,"arch")
    s.win(SEG_N,0.5,2.6,1.2,3.4,"door")
    s.band(U0,U1,V0,V1,0,1.5,mat="wall",off=0.08)
    s.band(U0,U1,V0,V1,5.05,5.35,mat="trim",off=0.09)
    s.band(U0,U1,V0,1.5,EAVE-0.35,EAVE,mat="trim",off=0.1)
    for u in (-1.55,1.55): s.box(u-0.24,u+0.24,V0-0.2,V0+0.02,1.5,5.05,mat="trim")
    s.box(-1.85,1.85,V0-0.28,V0+0.02,4.85,5.2,mat="trim")
    s.steps(SEG_S,0.5,w=3.4,top=1.5,n=7)
    s.chimney(4.6,V1-1.2,4.6,7.6,0.95)
    s.box(-3.8,3.8,V1-0.1,V1+0.0,3.35,3.55,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.0m from nomination form, story count and photo proportion; Overture height not available.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
