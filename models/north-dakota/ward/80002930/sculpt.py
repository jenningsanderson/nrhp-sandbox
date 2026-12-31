#!/usr/bin/env python3
"""U.S. Post Office (80002930), 100 1st St., SW, Minot.
Evidence read/viewed 2026-12-30: US Post Office/Federal Building 1915 Italian Renaissance Revival, U-shaped 3-storey, original 100x67ft plus 1940 rear addition lengthening width 39ft6in, basement 11ft first 17ft second 13ft third 12ft, principal facade east central projection 33ft steps, north entrance steps, round-arch first-storey/fanlight openings, tall round-arch rear windows, built-up composition roof asphalt-shingle sides, brick stack. Section 7 read; Photos PDF fetched.
Match: reassigned: 880m2 footprint at 100 1st St SW federal building; top named M by EPIC is different building, rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='80002930'; NAME='U.S. Post Office'; GERS='9c462e9c-0a15-4267-b9bc-3707c42e10e1'
ANG=69.6; EAVE=13.5; TOTAL=15.0
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.86, 0.82, 0.72, 1]; TEXTURE='brick'
ANCHOR=(-101.29505395454545,48.235155872727276)
FOOTPRINTS=[
 {"gersId": '9c462e9c-0a15-4267-b9bc-3707c42e10e1', "version": 2, "outline": [[-101.2947929, 48.2350214], [-101.2947947, 48.2351163], [-101.2947983, 48.2353025], [-101.2950745, 48.2353001], [-101.2952319, 48.2352988], [-101.2952301, 48.2352055], [-101.2950727, 48.2352068], [-101.2950709, 48.2351139], [-101.2952301, 48.2351125], [-101.2952283, 48.2350177], [-101.2950691, 48.2350191], [-101.2947929, 48.2350214]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000c000000f4250ae3dd5259c0196e652e151e48402fe296eadd5259c0d6a0794a181e4840a65ab0f9dd5259c062156f641e1e48408cd82780e25259c06e1f4d501e1e48401acf5614e55259c0df6465451e1e4840de12ca0ce55259c06f2bbd361b1e4840511c9b78e25259c0fee5a4411b1e484015600e71e25259c0e2aa5736181e4840de12ca0ce55259c0be30992a181e4840a3563d05e55259c096bd5b0f151e4840daa38169e25259c0ba371a1b151e4840f4250ae3dd5259c0196e652e151e4840',-101.29505395454545,48.235155872727276)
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
    s.walls(X(0.08),X(0.92),Y(0.08),Y(0.92),0,13.5)
    s.roof_hip(X(0.08),X(0.92),Y(0.08),Y(0.92),13.5,14.3,3.6)
    s.box(X(0.22000000000000003),X(0.78),Y(0.22000000000000003),Y(0.78),14.3,15.0,mat="roof")

def identity(s):
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.071,1.25,1.6,5.6,"arch")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.214,1.25,1.6,5.6,"arch")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.357,1.25,1.6,5.6,"arch")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.643,1.25,1.6,5.6,"arch")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.786,1.25,1.6,5.6,"arch")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.929,1.25,1.6,5.6,"arch")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.100,1.25,1.6,5.6,"arch")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.100,1.25,1.6,5.6,"arch")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.300,1.25,1.6,5.6,"arch")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.300,1.25,1.6,5.6,"arch")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.500,1.25,1.6,5.6,"arch")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.500,1.25,1.6,5.6,"arch")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.700,1.25,1.6,5.6,"arch")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.700,1.25,1.6,5.6,"arch")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.900,1.25,1.6,5.6,"arch")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.900,1.25,1.6,5.6,"arch")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.071,1.2,7.0,10.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.214,1.2,7.0,10.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.357,1.2,7.0,10.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.500,1.2,7.0,10.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.643,1.2,7.0,10.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.786,1.2,7.0,10.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.929,1.2,7.0,10.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.100,1.2,7.0,10.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.100,1.2,7.0,10.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.300,1.2,7.0,10.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.300,1.2,7.0,10.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.500,1.2,7.0,10.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.500,1.2,7.0,10.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.700,1.2,7.0,10.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.700,1.2,7.0,10.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.900,1.2,7.0,10.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.900,1.2,7.0,10.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.071,1.1,11.2,13.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.214,1.1,11.2,13.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.357,1.1,11.2,13.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.500,1.1,11.2,13.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.643,1.1,11.2,13.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.786,1.1,11.2,13.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.929,1.1,11.2,13.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.100,1.1,11.2,13.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.100,1.1,11.2,13.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.300,1.1,11.2,13.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.300,1.1,11.2,13.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.500,1.1,11.2,13.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.500,1.1,11.2,13.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.700,1.1,11.2,13.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.700,1.1,11.2,13.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.900,1.1,11.2,13.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.900,1.1,11.2,13.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.5,2.0,0.15,4.2,"door")

def finish(s):
    s.band(X(0.08),X(0.92),Y(0.08),Y(0.92),12.95,13.5,mat="trim",off=0.09)
    s.band(X(0.08),X(0.92),Y(0.08),Y(0.92),0,0.9,mat="accent",off=0.07)
    s.steps(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.5,w=2.8,top=0.75,n=3)
    s.box(X(0.080)-0.28,X(0.080)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,13.1,mat="trim")
    s.box(X(0.220)-0.28,X(0.220)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,13.1,mat="trim")
    s.box(X(0.360)-0.28,X(0.360)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,13.1,mat="trim")
    s.box(X(0.500)-0.28,X(0.500)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,13.1,mat="trim")
    s.box(X(0.640)-0.28,X(0.640)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,13.1,mat="trim")
    s.box(X(0.780)-0.28,X(0.780)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,13.1,mat="trim")
    s.box(X(0.920)-0.28,X(0.920)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,13.1,mat="trim")
    s.chimney(X(0.8),Y(0.8),13.600000000000001,15.8,0.85)

def stage5(s):
# central east projection + steps, U-plan rear court walls, round-arch emphasis
    s.walls(X(0.34),X(0.66),Y(0.08)-1.15,Y(0.08),0,13.5)
    s.box(X(0.34),X(0.66),Y(0.08)-1.15,Y(0.08),13.5,14.15,mat="roof")
    for t in (0.25,0.5,0.75):
        s.win(((X(0.34),Y(0.08)-1.15),(X(0.66),Y(0.08)-1.15)),t,1.45,1.4,5.8,"arch")
        s.win(((X(0.34),Y(0.08)-1.15),(X(0.66),Y(0.08)-1.15)),t,1.25,7.0,10.2,"rect")
    s.steps(((X(0.34),Y(0.08)-1.15),(X(0.66),Y(0.08)-1.15)),0.5,w=7.0,top=1.7,n=7)
    s.walls(X(0.08),X(0.34),Y(0.92),Y(1.0),0,13.5)
    s.walls(X(0.66),X(0.92),Y(0.92),Y(1.0),0,13.5)
    for h in (6.15,10.55):
        s.band(X(0.08),X(0.92),Y(0.08),Y(0.92),h,h+0.34,mat="trim",off=0.07)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.5m, total 15.0m from Section 7/photo proportions; Overture height 11.01512622833252.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
