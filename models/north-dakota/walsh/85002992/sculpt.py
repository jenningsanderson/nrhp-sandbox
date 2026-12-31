#!/usr/bin/env python3
"""Walsh County Courthouse (85002992), 638 Cooper Ave., Grafton.
Evidence read/viewed 2026-12-30: Walsh County Courthouse 1940 Art Deco, 3-story rectangular 73x114ft, Indiana limestone over brick/steel, five bays with central three set back and elevated, flat roof with metal deck, 1-story 1980 rear addition excluded, metal-frame 1/1 windows, recessed fluted pilasters with medallions flanking front door, ornamental spandrels, frieze name (sign board only), marble front-door frame. Section 7 read; Photos PDF fetched.
Match: certain: point-in footprint score 90; 73x114ft plan matches 809m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='85002992'; NAME='Walsh County Courthouse'; GERS='45190c2c-27cb-4f98-b80a-cf72a236b1c3'
ANG=-240.7; EAVE=11.5; TOTAL=12.4
WALL=[0.82, 0.77, 0.66, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.6, 0.55, 0.46, 1]; TEXTURE='ashlar'
ANCHOR=(-97.40459913333332,48.418476516666665)
FOOTPRINTS=[
 {"gersId": '45190c2c-27cb-4f98-b80a-cf72a236b1c3', "version": 2, "outline": [[-97.4048298, 48.4186624], [-97.4048321, 48.4183526], [-97.4044314, 48.4183513], [-97.4044309, 48.4184155], [-97.4045362, 48.4184158], [-97.4045344, 48.4186615], [-97.4048298, 48.4186624]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000008fdc3fbbe85958c04e08c2ba96354840be77e5c4e85958c02999f7938c3548406f1e3d34e25958c09ade0f898c3548407a3f2432e25958c0db519ca38e3548401443cdebe35958c0999020a68e354840d98640e4e35958c0124c35b3963548408fdc3fbbe85958c04e08c2ba96354840',-97.40459913333332,48.418476516666665)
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
    s.walls(X(0.04),X(0.96),Y(0.05),Y(0.95),0,11.5)
    s.box(X(0.04),X(0.96),Y(0.05),Y(0.95),11.5,12.4,mat="roof")

def identity(s):
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.100,1.25,1.4,3.8,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.300,1.25,1.4,3.8,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.700,1.25,1.4,3.8,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.900,1.25,1.4,3.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.071,1.25,1.4,3.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.071,1.25,1.4,3.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.214,1.25,1.4,3.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.214,1.25,1.4,3.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.357,1.25,1.4,3.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.357,1.25,1.4,3.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.500,1.25,1.4,3.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.500,1.25,1.4,3.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.643,1.25,1.4,3.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.643,1.25,1.4,3.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.786,1.25,1.4,3.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.786,1.25,1.4,3.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.929,1.25,1.4,3.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.929,1.25,1.4,3.8,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.100,1.25,5.0,7.4,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.300,1.25,5.0,7.4,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.500,1.25,5.0,7.4,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.700,1.25,5.0,7.4,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.900,1.25,5.0,7.4,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.071,1.25,5.0,7.4,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.071,1.25,5.0,7.4,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.214,1.25,5.0,7.4,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.214,1.25,5.0,7.4,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.357,1.25,5.0,7.4,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.357,1.25,5.0,7.4,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.500,1.25,5.0,7.4,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.500,1.25,5.0,7.4,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.643,1.25,5.0,7.4,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.643,1.25,5.0,7.4,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.786,1.25,5.0,7.4,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.786,1.25,5.0,7.4,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.929,1.25,5.0,7.4,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.929,1.25,5.0,7.4,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.100,1.25,8.4,10.8,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.300,1.25,8.4,10.8,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.500,1.25,8.4,10.8,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.700,1.25,8.4,10.8,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.900,1.25,8.4,10.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.071,1.25,8.4,10.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.071,1.25,8.4,10.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.214,1.25,8.4,10.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.214,1.25,8.4,10.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.357,1.25,8.4,10.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.357,1.25,8.4,10.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.500,1.25,8.4,10.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.500,1.25,8.4,10.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.643,1.25,8.4,10.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.643,1.25,8.4,10.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.786,1.25,8.4,10.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.786,1.25,8.4,10.8,"rect")
    s.win(((X(0.96),Y(0.05)),(X(0.96),Y(0.95))),0.929,1.25,8.4,10.8,"rect")
    s.win(((X(0.04),Y(0.95)),(X(0.04),Y(0.05))),0.929,1.25,8.4,10.8,"rect")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.5,2.0,0.15,3.6,"door")

def finish(s):
    s.band(X(0.04),X(0.96),Y(0.05),Y(0.95),10.95,11.5,mat="trim",off=0.09)
    s.band(X(0.04),X(0.96),Y(0.05),Y(0.95),0,0.9,mat="accent",off=0.07)
    s.box(X(0.33999999999999997),X(0.66),Y(0.05)-0.14,Y(0.05)+0.02,10.65,11.35,mat="trim")
    s.steps(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.5,w=2.8,top=0.75,n=3)
    s.box(X(0.040)-0.28,X(0.040)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,11.1,mat="trim")
    s.box(X(0.270)-0.28,X(0.270)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,11.1,mat="trim")
    s.box(X(0.500)-0.28,X(0.500)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,11.1,mat="trim")
    s.box(X(0.730)-0.28,X(0.730)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,11.1,mat="trim")
    s.box(X(0.960)-0.28,X(0.960)+0.28,Y(0.05)-0.16,Y(0.05)+0.05,0.4,11.1,mat="trim")

def stage5(s):
# central 3-bay setback read: raised centre parapet, spandrels, medallions, marble entry
    s.box(X(0.27),X(0.73),Y(0.05)-0.10,Y(0.05)+0.55,11.5,12.55,mat="wall")
    s.box(X(0.25),X(0.75),Y(0.05)-0.18,Y(0.05)+0.60,12.55,12.85,mat="trim")
    for f in (0.20,0.40,0.60,0.80):
        for h in (4.15,7.55):
            s.box(X(f)-0.85,X(f)+0.85,Y(0.05)-0.14,Y(0.05)-0.02,h,h+0.62,mat="accent")
    for f in (0.27,0.73):
        s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),f,0.72,9.55,10.3,"disc")
    s.box(X(0.44),X(0.56),Y(0.05)-0.30,Y(0.05)-0.04,0,4.35,mat="trim")
    s.win(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.5,1.9,0.1,3.7,"door")
    s.steps(((X(0.04),Y(0.05)),(X(0.96),Y(0.05))),0.5,w=5.0,top=1.05,n=5)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.5m, total 12.4m from Section 7/photo proportions; Overture height 7.489630222320557.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
