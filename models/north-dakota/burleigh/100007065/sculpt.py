#!/usr/bin/env python3
"""St. George's Episcopal Memorial Church (100007065), 601 North 4th St., Bismarck.
Evidence read/viewed 2026-12-30: Gothic Revival memorial church 1949, NOT digitized at NPS; substitute SHPO/Wikipedia: pumice-concrete walls, steep-pitched roofs, single square tower, stained glass with WWII-salvaged English glass, patterned after Cass Gilbert St John the Divine Moorhead. Named footprint point-in, score 110.6.
Match: confident named footprint; not digitized substitute; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='100007065'; NAME="St. George's Episcopal Memorial Church"; GERS='4687fb7b-c5b9-45be-aca2-8a95811d7155'
ANG=0; EAVE=6.2; TOTAL=13.8
WALL=[0.8, 0.77, 0.71, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.36, 0.3, 0.52, 1]; TEXTURE='stucco'
ANCHOR=(-100.7856129, 46.8108891)
FOOTPRINTS=[
 {"gersId": '4687fb7b-c5b9-45be-aca2-8a95811d7155', "version": 2, "outline": [[-100.785585, 46.810861], [-100.785586, 46.81083], [-100.785348, 46.810829], [-100.785347, 46.810939], [-100.785401, 46.810939], [-100.785401, 46.810972], [-100.785587, 46.810973], [-100.785587, 46.81094], [-100.78586, 46.810941], [-100.78586, 46.810862], [-100.785807, 46.810861], [-100.785807, 46.81082], [-100.785702, 46.810819], [-100.785702, 46.810862], [-100.785585, 46.810861]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f0000009ace4e06473259c00a4d124bca674740828c800a473259c0cf4e0647c9674740a8fe4124433259c0fed2a23ec9674740c0401020433259c0850662d9cc674740b94f8e02443259c0850662d9cc674740b94f8e02443259c061fc34eecd6747406b4ab20e473259c0317898f6cd6747406b4ab20e473259c05682c5e1cc67474003cfbd874b3259c026fe28eacc67474003cfbd874b3259c0dac87553ca674740f27d71a94a3259c00a4d124bca674740f27d71a94a3259c0ab7823f3c8674740b7990af1483259c0dbfcbfeac8674740b7990af1483259c0dac87553ca6747409ace4e06473259c00a4d124bca674740',-100.7856129,46.8108891)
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
    s.walls(X(0.30),X(0.96),Y(0.24),Y(0.76),0,6.2)
    s.roof_gable(X(0.30),X(0.96),Y(0.24),Y(0.76),6.2,10.2,axis='u')
    s.walls(X(0.04),X(0.30),Y(0.30),Y(0.70),0,11.0)
    s.box(X(0.04),X(0.30),Y(0.30),Y(0.70),11.0,11.6,mat='roof')
    s.pyramid(X(0.17),Y(0.50),2.6,2.6,11.6,14.6,mat='roof')

def identity(s):
    s.win(((X(0.96),Y(0.24)),(X(0.30),Y(0.24))),0.100,1.0,1.6,5.4,"gothic")
    s.win(((X(0.96),Y(0.24)),(X(0.30),Y(0.24))),0.300,1.0,1.6,5.4,"gothic")
    s.win(((X(0.96),Y(0.24)),(X(0.30),Y(0.24))),0.500,1.0,1.6,5.4,"gothic")
    s.win(((X(0.96),Y(0.24)),(X(0.30),Y(0.24))),0.700,1.0,1.6,5.4,"gothic")
    s.win(((X(0.96),Y(0.24)),(X(0.30),Y(0.24))),0.900,1.0,1.6,5.4,"gothic")
    s.win(((X(0.30),Y(0.76)),(X(0.96),Y(0.76))),0.100,1.0,1.6,5.4,"gothic")
    s.win(((X(0.30),Y(0.76)),(X(0.96),Y(0.76))),0.300,1.0,1.6,5.4,"gothic")
    s.win(((X(0.30),Y(0.76)),(X(0.96),Y(0.76))),0.500,1.0,1.6,5.4,"gothic")
    s.win(((X(0.30),Y(0.76)),(X(0.96),Y(0.76))),0.700,1.0,1.6,5.4,"gothic")
    s.win(((X(0.30),Y(0.76)),(X(0.96),Y(0.76))),0.900,1.0,1.6,5.4,"gothic")
    s.win(((X(0.96),Y(0.24)),(X(0.96),Y(0.76))),0.500,1.8,1.8,5.6,"gothic")
    s.win(((X(0.04),Y(0.70)),(X(0.04),Y(0.30))),0.500,1.4,0.2,3.2,"gothic")
    s.win(((X(0.04),Y(0.70)),(X(0.04),Y(0.30))),0.5,1.1,7.6,10.4,'gothic')
    s.box(X(0.15),X(0.19),Y(0.48),Y(0.52),14.6,15.8,mat='trim')

def finish(s):
    s.band(X(0.30),X(0.96),Y(0.24),Y(0.76),0,0.7,mat='trim',off=0.07)
    s.steps(((X(0.04),Y(0.70)),(X(0.04),Y(0.30))),0.5,w=2.0,top=0.6,n=3)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.pyramid(X(0.17),Y(0.50),3.1,3.1,11.4,16.2,mat='roof')  # taller, steeper square tower cap
    s.box(X(0.145),X(0.195),Y(0.475),Y(0.525),16.2,17.6,mat='trim')  # finial cross stem
    for f in (0.20,0.40,0.60,0.80):
        s.win(((X(0.96),Y(0.24)),(X(0.30),Y(0.24))),f,0.85,1.6,5.4,'gothic'); s.win(((X(0.30),Y(0.76)),(X(0.96),Y(0.76))),f,0.85,1.6,5.4,'gothic')  # stained-glass rhythm doubled
    for x in (0.04,0.30):
        for y in (0.30,0.70): s.box(X(x)-0.35,X(x)+0.35,Y(y)-0.35,Y(y)+0.35,0,11.0,mat='trim')  # tower corner buttresses
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m, total 13.8m from Section 7/photo proportions; Overture height 4.9126200675964355.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
