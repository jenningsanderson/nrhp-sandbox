#!/usr/bin/env python3
"""Devils Lake Carnegie Library (02000132), 623 4th Ave., Devils Lake.
Evidence read/viewed 2026-12-30: Devils Lake Carnegie Library 1909 Classical Revival 1-story cream brick, cruciform, main block 64.5x47.5ft, faces east, symmetrical facade projecting portico, Roman-arch entrance with keystone, parapet recessed panels stone coping three coquillage acroteria, projecting stone cornice, Ionic pilasters, large double-hung windows stone trim, darker rusticated raised basement. Section 7 read; Photos PDF fetched.
Match: assumptive: nearest footprint 8.6m score 31.4, cruciform library in outline; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='02000132'; NAME='Devils Lake Carnegie Library'; GERS='962763e0-0d4f-466e-8eb0-9beed604e30e'
ANG=-269.7; EAVE=6.4; TOTAL=7.4
WALL=[0.82, 0.72, 0.54, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE='brick'
ANCHOR=(-98.86072166666666,48.11455038333333)
FOOTPRINTS=[
 {"gersId": '962763e0-0d4f-466e-8eb0-9beed604e30e', "version": 2, "outline": [[-98.8608223, 48.1144985], [-98.8607717, 48.1144982], [-98.8607722, 48.1144619], [-98.8606641, 48.1144613], [-98.8606633, 48.114521], [-98.8606406, 48.1145209], [-98.8606399, 48.1145786], [-98.8606626, 48.1145787], [-98.8606619, 48.1146371], [-98.86077, 48.1146377], [-98.8607704, 48.1146052], [-98.860821, 48.1146055], [-98.8608223, 48.1144985]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000b88a6ab617b758c0757808e3a70e4840a1342fe216b758c0b63984e0a70e4840951348e416b758c0ab9102b0a60e4840d795e01e15b758c02e14faaaa60e48408497851b15b758c045dac69fa80e484007a74fbc14b758c0b01af09ea80e48407e0860b914b758c026e9f582aa0e4840fbf8951815b758c0bba8cc83aa0e4840725aa61515b758c043b4b16dac0e484030d80ddb16b758c0c031ba72ac0e48405a57bbdc16b758c0ccf91862ab0e484071adf6b017b758c08b389d64ab0e4840b88a6ab617b758c0757808e3a70e4840',-98.86072166666666,48.11455038333333)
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
    s.walls(X(0.16),X(0.84),Y(0.06),Y(0.94),0,6.4)
    s.box(X(0.16),X(0.84),Y(0.06),Y(0.94),6.4,7.4,mat="roof")
    s.box(X(0.3),X(0.7),Y(0.0),Y(0.06),0,0.7,mat="accent")
    s.box(X(0.3),X(0.7),Y(0.0),Y(0.08),6.0,6.55,mat="trim")

def identity(s):
    s.win(((X(0.16),Y(0.06)),(X(0.84),Y(0.06))),0.167,1.3,2.0,5.2,"arch")
    s.win(((X(0.16),Y(0.06)),(X(0.84),Y(0.06))),0.500,1.3,2.0,5.2,"arch")
    s.win(((X(0.16),Y(0.06)),(X(0.84),Y(0.06))),0.833,1.3,2.0,5.2,"arch")
    s.win(((X(0.84),Y(0.06)),(X(0.84),Y(0.94))),0.100,1.3,2.0,5.2,"arch")
    s.win(((X(0.16),Y(0.94)),(X(0.16),Y(0.06))),0.100,1.3,2.0,5.2,"arch")
    s.win(((X(0.84),Y(0.06)),(X(0.84),Y(0.94))),0.300,1.3,2.0,5.2,"arch")
    s.win(((X(0.16),Y(0.94)),(X(0.16),Y(0.06))),0.300,1.3,2.0,5.2,"arch")
    s.win(((X(0.84),Y(0.06)),(X(0.84),Y(0.94))),0.500,1.3,2.0,5.2,"arch")
    s.win(((X(0.16),Y(0.94)),(X(0.16),Y(0.06))),0.500,1.3,2.0,5.2,"arch")
    s.win(((X(0.84),Y(0.06)),(X(0.84),Y(0.94))),0.700,1.3,2.0,5.2,"arch")
    s.win(((X(0.16),Y(0.94)),(X(0.16),Y(0.06))),0.700,1.3,2.0,5.2,"arch")
    s.win(((X(0.84),Y(0.06)),(X(0.84),Y(0.94))),0.900,1.3,2.0,5.2,"arch")
    s.win(((X(0.16),Y(0.94)),(X(0.16),Y(0.06))),0.900,1.3,2.0,5.2,"arch")

def finish(s):
    s.band(X(0.16),X(0.84),Y(0.06),Y(0.94),5.8500000000000005,6.4,mat="trim",off=0.09)
    s.band(X(0.16),X(0.84),Y(0.06),Y(0.94),0,0.9,mat="accent",off=0.07)
    s.column(X(0.400),Y(0.02),0.7,6.0,0.2)
    s.column(X(0.600),Y(0.02),0.7,6.0,0.2)
    s.roof_gable(X(0.3),X(0.7),Y(0.0),Y(0.08),6.55,7.7,axis="v",over=0.18)
    s.steps(((X(0.16),Y(0.06)),(X(0.84),Y(0.06))),0.5,w=2.8,top=0.75,n=3)
    s.box(X(0.160)-0.28,X(0.160)+0.28,Y(0.06)-0.16,Y(0.06)+0.05,0.4,6.0,mat="trim")
    s.box(X(0.387)-0.28,X(0.387)+0.28,Y(0.06)-0.16,Y(0.06)+0.05,0.4,6.0,mat="trim")
    s.box(X(0.613)-0.28,X(0.613)+0.28,Y(0.06)-0.16,Y(0.06)+0.05,0.4,6.0,mat="trim")
    s.box(X(0.840)-0.28,X(0.840)+0.28,Y(0.06)-0.16,Y(0.06)+0.05,0.4,6.0,mat="trim")

def stage5(s):
# parapet panels/coping, 3 coquillage acroteria, Ionic pilaster capitals, cruciform wings
    for f in (0.24,0.5,0.76):
        s.box(X(f)-0.85,X(f)+0.85,Y(0.06)-0.13,Y(0.06)-0.02,6.55,7.25,mat="trim")
        s.cyl(X(f),Y(0.06)-0.05,0.42,7.4,8.15,mat="trim",seg=10)
    s.band(X(0.16),X(0.84),Y(0.06),Y(0.94),7.25,7.48,mat="trim",off=0.06)
    for f in (0.16,0.387,0.613,0.84):
        s.box(X(f)-0.40,X(f)+0.40,Y(0.06)-0.24,Y(0.06)+0.03,5.55,6.05,mat="trim")
    s.walls(X(0.02),X(0.16),Y(0.34),Y(0.66),0,6.4)
    s.walls(X(0.84),X(0.98),Y(0.34),Y(0.66),0,6.4)
    s.box(X(0.02),X(0.16),Y(0.34),Y(0.66),6.4,7.0,mat="roof")
    s.box(X(0.84),X(0.98),Y(0.34),Y(0.66),6.4,7.0,mat="roof")
    s.win(((X(0.16),Y(0.06)),(X(0.84),Y(0.06))),0.5,1.8,0.7,4.6,"arch")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m, total 7.4m from Section 7/photo proportions; Overture height 6.1317291259765625.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
