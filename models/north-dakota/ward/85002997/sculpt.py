#!/usr/bin/env python3
"""Ward County Courthouse (85002997), 315 Third St. SE, Minot.
Evidence read/viewed 2026-12-30: Ward County Courthouse 1929-30 Art Deco, 3 stories+basement+attic, 93x149ft essentially rectangular flat roof, Bedford limestone clay tile/steel, cut-stone spandrels medallions main-second, bronze chevron spandrels second-third, stylized vertical piers corner pier summit designs, frieze inscriptions (sign board only), terraced entrance steps. 1983 jail/skywalk excluded. Section 7 read; Photos PDF fetched.
Match: certain: point-in named Ward County Courthouse score 115; 93x149ft matches 1234m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='85002997'; NAME='Ward County Courthouse'; GERS='1c18b9bb-9ef5-4a5b-a2f8-d3318ee8847b'
ANG=-264.9; EAVE=14.5; TOTAL=15.8
WALL=[0.82, 0.77, 0.66, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.55, 0.48, 0.38, 1]; TEXTURE='ashlar'
ANCHOR=(-101.2879115875,48.233061075)
FOOTPRINTS=[
 {"gersId": '1c18b9bb-9ef5-4a5b-a2f8-d3318ee8847b', "version": 2, "outline": [[-101.288142, 48.2332125], [-101.288143, 48.2328088], [-101.287773, 48.2328084], [-101.2877725, 48.2330003], [-101.2877725, 48.2330219], [-101.287772, 48.2332121], [-101.2879359, 48.2332123], [-101.2879818, 48.2332123], [-101.288142, 48.2332125]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000a8a624eb705259c05b423ee8d91d4840916456ef705259c04a1cc3adcc1d4840ffea71df6a5259c0f71d68aacc1d48400b0c59dd6a5259c0a63a2ef4d21d48400b0c59dd6a5259c03ae05fa9d31d4840172d40db6a5259c00844e3e4d91d48400976b28a6d5259c031c390e6d91d4840f735374b6e5259c031c390e6d91d4840a8a624eb705259c05b423ee8d91d4840',-101.2879115875,48.233061075)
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
    s.walls(X(0.05),X(0.95),Y(0.05),Y(0.95),0,14.5)
    s.box(X(0.05),X(0.95),Y(0.05),Y(0.95),14.5,15.8,mat="roof")

def identity(s):
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.071,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.214,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.357,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.643,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.786,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.929,1.2,1.6,4.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.056,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.056,1.2,1.6,4.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.167,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.167,1.2,1.6,4.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.278,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.278,1.2,1.6,4.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.389,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.389,1.2,1.6,4.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.500,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.500,1.2,1.6,4.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.611,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.611,1.2,1.6,4.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.722,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.722,1.2,1.6,4.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.833,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.833,1.2,1.6,4.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.944,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.944,1.2,1.6,4.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.071,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.214,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.357,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.500,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.643,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.786,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.929,1.2,6.2,9.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.056,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.056,1.2,6.2,9.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.167,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.167,1.2,6.2,9.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.278,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.278,1.2,6.2,9.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.389,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.389,1.2,6.2,9.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.500,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.500,1.2,6.2,9.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.611,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.611,1.2,6.2,9.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.722,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.722,1.2,6.2,9.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.833,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.833,1.2,6.2,9.2,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.944,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.944,1.2,6.2,9.2,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.071,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.214,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.357,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.500,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.643,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.786,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.929,1.2,10.6,13.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.056,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.056,1.2,10.6,13.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.167,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.167,1.2,10.6,13.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.278,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.278,1.2,10.6,13.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.389,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.389,1.2,10.6,13.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.500,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.500,1.2,10.6,13.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.611,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.611,1.2,10.6,13.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.722,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.722,1.2,10.6,13.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.833,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.833,1.2,10.6,13.6,"rect")
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.944,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.95)),(X(0.05),Y(0.05))),0.944,1.2,10.6,13.6,"rect")
    s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.5,2.2,0.15,4.0,"door")

def finish(s):
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),13.95,14.5,mat="trim",off=0.09)
    s.band(X(0.05),X(0.95),Y(0.05),Y(0.95),0,0.9,mat="accent",off=0.07)
    s.box(X(0.33999999999999997),X(0.66),Y(0.05)-0.14,Y(0.05)+0.02,13.65,14.35,mat="trim")
    s.steps(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.5,w=2.8,top=0.75,n=3)
    s.box(X(0.050)-0.28,X(0.050)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,14.1,mat="trim")
    s.box(X(0.200)-0.28,X(0.200)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,14.1,mat="trim")
    s.box(X(0.350)-0.28,X(0.350)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,14.1,mat="trim")
    s.box(X(0.500)-0.28,X(0.500)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,14.1,mat="trim")
    s.box(X(0.650)-0.28,X(0.650)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,14.1,mat="trim")
    s.box(X(0.800)-0.28,X(0.800)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,14.1,mat="trim")
    s.box(X(0.950)-0.28,X(0.950)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,14.1,mat="trim")

def stage5(s):
# vertical/corner piers with summit caps, spandrels, medallions, terraced entrance
    for f in (0.05,0.95):
        s.box(X(f)-0.55,X(f)+0.55,Y(0.05)-0.35,Y(0.05)+0.55,0,15.4,mat="wall")
        s.box(X(f)-0.68,X(f)+0.68,Y(0.05)-0.45,Y(0.05)+0.62,15.4,15.95,mat="trim")
    for f in (0.275,0.425,0.575,0.725):
        for h in (5.05,9.35):
            s.box(X(f)-0.80,X(f)+0.80,Y(0.05)-0.15,Y(0.05)-0.02,h,h+0.70,mat="accent")
        s.win(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),f,0.72,12.15,12.9,"disc")
    s.box(X(0.38),X(0.62),Y(0.05)-1.6,Y(0.05),0,1.15,mat="trim")
    s.box(X(0.42),X(0.58),Y(0.05)-2.5,Y(0.05)-1.6,0,0.62,mat="trim")
    s.steps(((X(0.05),Y(0.05)),(X(0.95),Y(0.05))),0.5,w=8.0,top=1.7,n=7)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 14.5m, total 15.8m from Section 7/photo proportions; Overture height 11.747525215148926.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
