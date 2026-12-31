#!/usr/bin/env python3
"""Union National Bank and Annex (83001941), 2 N. Main and 7-11 E. Central Ave., Minot.
Evidence read/viewed 2026-12-30: Union National Bank and Annex, 2- and 3-story concrete faced Hebron brick Indiana sandstone, main west facade symmetrical 3 bays center deeply recessed entry large Doric columns crowning entablature sandstone architrave frieze brick/sandstone pilasters balustrade cornice, copper/glass doors sidelights transom clerestory, north/south bays pilasters sandstone caps/bases, south facade 7 bays, annex 3-story east 60ft. Section 7 read; Photos PDF fetched.
Match: certain: point-in footprint score 90; bank+annex both in outline. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='83001941'; NAME='Union National Bank and Annex'; GERS='e27ffb6e-c2b7-4007-95d7-c6786319e10b'
ANG=-85.5; EAVE=9.5; TOTAL=10.6
WALL=[0.66, 0.44, 0.32, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.86, 0.82, 0.72, 1]; TEXTURE='brick'
ANCHOR=(-101.29254143333333,48.23672071666667)
FOOTPRINTS=[
 {"gersId": 'e27ffb6e-c2b7-4007-95d7-c6786319e10b', "version": 1, "outline": [[-101.2923094, 48.2367908], [-101.292328, 48.2367908], [-101.2928718, 48.2367904], [-101.2928716, 48.2366505], [-101.2925587, 48.2366508], [-101.2923091, 48.236651], [-101.2923094, 48.2367908]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000000e547c32b55259c031ff32294f1e484020ed7f80b55259c031ff32294f1e4840ecba5c69be5259c0dd00d8254f1e484057fb8568be5259c0810a47904a1e4840422a2048b95259c03f49cb924a1e4840af343a31b55259c069c878944a1e48400e547c32b55259c031ff32294f1e4840',-101.29254143333333,48.23672071666667)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.05),X(0.95),Y(0.08),Y(0.55),0,9.5)
    s.box(X(0.05),X(0.95),Y(0.08),Y(0.55),9.5,10.6,mat="roof")
    s.box(X(0.3),X(0.7),Y(0.0),Y(0.08),0,0.7,mat="accent")
    s.box(X(0.3),X(0.7),Y(0.0),Y(0.1),9.0,9.55,mat="trim")
    s.walls(X(0.05),X(0.95),Y(0.55),Y(0.97),0,11.5)
    s.box(X(0.05),X(0.95),Y(0.55),Y(0.97),11.5,12.2,mat="roof")

def identity(s):
    s.win(((X(0.05),Y(0.08)),(X(0.95),Y(0.08))),0.167,1.4,1.2,4.6,"rect")
    s.win(((X(0.05),Y(0.08)),(X(0.95),Y(0.08))),0.833,1.4,1.2,4.6,"rect")
    s.win(((X(0.95),Y(0.08)),(X(0.95),Y(0.55))),0.083,1.4,1.2,4.6,"rect")
    s.win(((X(0.05),Y(0.55)),(X(0.05),Y(0.08))),0.083,1.4,1.2,4.6,"rect")
    s.win(((X(0.95),Y(0.08)),(X(0.95),Y(0.55))),0.250,1.4,1.2,4.6,"rect")
    s.win(((X(0.05),Y(0.55)),(X(0.05),Y(0.08))),0.250,1.4,1.2,4.6,"rect")
    s.win(((X(0.95),Y(0.08)),(X(0.95),Y(0.55))),0.417,1.4,1.2,4.6,"rect")
    s.win(((X(0.05),Y(0.55)),(X(0.05),Y(0.08))),0.417,1.4,1.2,4.6,"rect")
    s.win(((X(0.95),Y(0.08)),(X(0.95),Y(0.55))),0.583,1.4,1.2,4.6,"rect")
    s.win(((X(0.05),Y(0.55)),(X(0.05),Y(0.08))),0.583,1.4,1.2,4.6,"rect")
    s.win(((X(0.95),Y(0.08)),(X(0.95),Y(0.55))),0.750,1.4,1.2,4.6,"rect")
    s.win(((X(0.05),Y(0.55)),(X(0.05),Y(0.08))),0.750,1.4,1.2,4.6,"rect")
    s.win(((X(0.95),Y(0.08)),(X(0.95),Y(0.55))),0.917,1.4,1.2,4.6,"rect")
    s.win(((X(0.05),Y(0.55)),(X(0.05),Y(0.08))),0.917,1.4,1.2,4.6,"rect")
    s.win(((X(0.05),Y(0.08)),(X(0.95),Y(0.08))),0.167,1.2,6.2,8.8,"rect")
    s.win(((X(0.05),Y(0.08)),(X(0.95),Y(0.08))),0.500,1.2,6.2,8.8,"rect")
    s.win(((X(0.05),Y(0.08)),(X(0.95),Y(0.08))),0.833,1.2,6.2,8.8,"rect")
    s.win(((X(0.95),Y(0.08)),(X(0.95),Y(0.55))),0.083,1.2,6.2,8.8,"rect")
    s.win(((X(0.05),Y(0.55)),(X(0.05),Y(0.08))),0.083,1.2,6.2,8.8,"rect")
    s.win(((X(0.95),Y(0.08)),(X(0.95),Y(0.55))),0.250,1.2,6.2,8.8,"rect")
    s.win(((X(0.05),Y(0.55)),(X(0.05),Y(0.08))),0.250,1.2,6.2,8.8,"rect")
    s.win(((X(0.95),Y(0.08)),(X(0.95),Y(0.55))),0.417,1.2,6.2,8.8,"rect")
    s.win(((X(0.05),Y(0.55)),(X(0.05),Y(0.08))),0.417,1.2,6.2,8.8,"rect")
    s.win(((X(0.95),Y(0.08)),(X(0.95),Y(0.55))),0.583,1.2,6.2,8.8,"rect")
    s.win(((X(0.05),Y(0.55)),(X(0.05),Y(0.08))),0.583,1.2,6.2,8.8,"rect")
    s.win(((X(0.95),Y(0.08)),(X(0.95),Y(0.55))),0.750,1.2,6.2,8.8,"rect")
    s.win(((X(0.05),Y(0.55)),(X(0.05),Y(0.08))),0.750,1.2,6.2,8.8,"rect")
    s.win(((X(0.95),Y(0.08)),(X(0.95),Y(0.55))),0.917,1.2,6.2,8.8,"rect")
    s.win(((X(0.05),Y(0.55)),(X(0.05),Y(0.08))),0.917,1.2,6.2,8.8,"rect")
    s.win(((X(0.05),Y(0.08)),(X(0.95),Y(0.08))),0.5,1.9,0.15,3.8,"door")

def finish(s):
    s.band(X(0.05),X(0.95),Y(0.08),Y(0.55),8.95,9.5,mat="trim",off=0.09)
    s.band(X(0.05),X(0.95),Y(0.08),Y(0.55),0,0.9,mat="accent",off=0.07)
    s.column(X(0.400),Y(0.02),0.7,9.0,0.2)
    s.column(X(0.600),Y(0.02),0.7,9.0,0.2)
    s.roof_gable(X(0.3),X(0.7),Y(0.0),Y(0.1),9.55,10.7,axis="v",over=0.18)
    s.steps(((X(0.05),Y(0.08)),(X(0.95),Y(0.08))),0.5,w=2.8,top=0.75,n=3)

def stage5(s):
# recessed entry depth, entablature/balustrade, sandstone contrast, annex pilasters
    s.box(X(0.38),X(0.62),Y(0.08)-0.12,Y(0.08)+0.75,0,9.0,mat="accent")
    s.box(X(0.28),X(0.72),Y(0.0)-0.25,Y(0.10),9.0,9.65,mat="trim")
    s.rail(((X(0.08),Y(0.07)),(X(0.92),Y(0.07))),9.65,10.55,n=23)
    for f in (0.10,0.24,0.76,0.90):
        s.box(X(f)-0.28,X(f)+0.28,Y(0.08)-0.20,Y(0.08)+0.02,0.5,8.9,mat="trim")
    for f in (0.14,0.32,0.5,0.68,0.86):
        s.box(X(f)-0.26,X(f)+0.26,Y(0.97)-0.02,Y(0.97)+0.20,0.5,11.2,mat="trim")
    s.band(X(0.05),X(0.95),Y(0.55),Y(0.97),11.05,11.52,mat="trim",off=0.07)
    s.win(((X(0.05),Y(0.08)),(X(0.95),Y(0.08))),0.5,2.3,4.1,6.1,"rect",mat="accent")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.5m, total 10.6m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
