#!/usr/bin/env python3
"""Sheyenne Bar (100012548), 114 Main St., Sheyenne.
Evidence read/viewed 2026-12-30: Text and Photos PDFs not digitized (labelled); Mapillary 300m none. Web 2026-12-30: listed Jan 2026; also Rindy's Sheyenne Bar / Nugg's Place / Pool Hall; gathering place >120 years; front redecorated Western look during 1970s urban renewal; interior original tin ceiling/bar/layout. Modelled as one-story false-front Western storefront bar rooted in point-in footprint; front orientation SE approx.
Match: held: point-in-footprint but duplicate-footprint ambiguity + not-digitized nomination. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='100012548'; NAME='Sheyenne Bar'; GERS='5c84739d-8b29-49c6-b45b-2494f0f18017'
ANG=23; EAVE=4.4; TOTAL=6.3
WALL=[0.66, 0.55, 0.42, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.2, 0.16, 0.13, 1]; TEXTURE='clapboard'
ANCHOR=(-99.11942823333334,47.82708328333334)
FOOTPRINTS=[
 {"gersId": '5c84739d-8b29-49c6-b45b-2494f0f18017', "version": 1, "outline": [[-99.1193751, 47.8271056], [-99.1193893, 47.8271275], [-99.1196152, 47.8270618], [-99.1195757, 47.8270006], [-99.1192944, 47.8270825], [-99.1193197, 47.8271217], [-99.1193751, 47.8271056]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000003b9d75d7a3c758c0532ba798dee9474082bf0413a4c758c0a60f5d50dfe94740b00683c6a7c758c0ad623b29dde947405d39d620a7c758c0dd62d927dbe9474024a6fa84a2c758c0064ce0d6dde94740305118efa2c758c0eda7b51fdfe947403b9d75d7a3c758c0532ba798dee94740',-99.11942823333334,47.82708328333334)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_shed_v(U0,U1,V0,V1,EAVE-0.5,EAVE+0.25)
    s.box(U0,U1,V0-0.42,V0+0.15,3.35,5.75,mat="wall")  # tall Western false front, SE
    s.box(CU-3.4,CU+3.4,V0-0.48,V0+0.1,5.75,TOTAL,mat="wall")  # stepped raised centre
    s.box(U0-0.12,U1+0.12,V0-0.55,V0+0.2,5.62,5.9,mat="trim")  # parapet cap
    s.box(CU-3.55,CU+3.55,V0-0.6,V0+0.16,TOTAL-0.14,TOTAL+0.1,mat="trim")

def identity(s):
    s.win(SEG_S,0.5,1.8,0.1,3.05,"door")  # recessed centre entry
    for t in (0.16,0.34,0.66,0.84): s.win(SEG_S,t,2.05,0.65,3.2)  # storefront display bays
    for t in (0.25,0.5,0.75): s.win(SEG_N,t,0.95,1.5,3.2)
    s.win(SEG_E,0.5,0.95,1.5,3.2); s.win(SEG_W,0.5,1.1,0.1,2.6,"door")

def finish(s):
    for i in range(4):  # sign board in segments (painter-sort safe, no lettering)
        s.box(CU-4.4+2.2*i,CU-2.25+2.2*i,V0-0.68,V0-0.42,4.35,5.45,mat="accent")
    s.box(CU-4.55,CU+4.55,V0-0.66,V0-0.38,5.45,5.62,mat="trim")
    s.roof_shed_v(U0+0.3,U1-0.3,V0-1.55,V0-0.25,3.28,3.62,over=0.08)  # storefront awning
    for t in (0.03,0.25,0.5,0.75,0.97):  # pilasters at bay divisions only
        u=U0+WD*t; s.box(u-0.2,u+0.2,V0-0.5,V0-0.18,0,4.35,mat="trim")
        s.box(u-0.28,u+0.28,V0-0.55,V0-0.14,4.05,4.35,mat="accent")  # corbel capitals
    s.box(U0,U1,V0-0.42,V0-0.2,0.35,0.68,mat="trim")  # storefront bulkhead
    s.box(U0,U1,V0-1.35,V0-0.3,0,0.22,mat="trim")  # boardwalk deck

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'False-front top 5.6m, eave behind 4.4m, estimated one-story storefront scale; no digitized dims.',photo_credit='Web summary 2026-12-30 (NPS Text/Photos not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
