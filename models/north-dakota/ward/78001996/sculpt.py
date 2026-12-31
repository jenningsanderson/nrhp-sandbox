#!/usr/bin/env python3
"""Soo Line Passenger Depot (78001996), 11 N. Main St., Minot.
Evidence read/viewed 2026-12-30: Soo Line Passenger Depot 1912 1.5-story masonry 56ft9in x 92ft10in, brick patternwork banding dentiling paneling herringbone, sandstone cornices coping stepped gable ends battlements abbreviated SE tower, Minot name blocks, brick portico arched stone-trimmed pediment east entrance, steeply pitched standing-seam copper gable roof pair shed dormers transverse gable trackside entrance projecting eaves brackets, arched double windows, freight/baggage annex west hipped roof canopy excluded. Section 7 read; Photos PDF fetched.
Match: assumptive: nearest footprint 11.9m score 28.1, outline includes freight annex/platform canopy; principal depot modeled, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='78001996'; NAME='Soo Line Passenger Depot'; GERS='cf5c8043-e134-4be4-b25d-6ee00158e270'
ANG=-171.9; EAVE=5.6; TOTAL=10.5
WALL=[0.62, 0.36, 0.27, 1]; ROOF=[0.38, 0.55, 0.48, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-101.29376013636364,48.237058272727275)
FOOTPRINTS=[
 {"gersId": 'cf5c8043-e134-4be4-b25d-6ee00158e270', "version": 2, "outline": [[-101.2939601, 48.2370928], [-101.2942981, 48.2370528], [-101.2942681, 48.2369543], [-101.2939161, 48.2369902], [-101.2939241, 48.2370049], [-101.2936362, 48.2370235], [-101.2932703, 48.2370182], [-101.2932683, 48.2371261], [-101.2935518, 48.2371313], [-101.2936322, 48.2371328], [-101.2936362, 48.2371141], [-101.2939601, 48.2370928]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000c0000000df5053ed05259c0fc0e8f0e591e484099b1b2c7d55259c06eb603bf571e48406370de49d55259c0c392bc84541e484025517985cf5259c07b3ce3b1551e4840664007a7cf5259c0f23e332d561e4840fdfa7cefca5259c015713ac9561e4840d7d8caf0c45259c045c7c49c561e4840065d67e8c45259c09643e6255a1e4840a52b7d8dc95259c0d22d85515a1e48405d03b6deca5259c08a671a5e5a1e4840fdfa7cefca5259c0d2753cc1591e48400df5053ed05259c0fc0e8f0e591e4840',-101.29376013636364,48.237058272727275)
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
    s.walls(X(0.03),X(0.7),Y(0.18),Y(0.82),0,5.6)
    s.roof_gable(X(0.03),X(0.7),Y(0.18),Y(0.82),5.6,10.5,axis="u")
    s.box(X(0.06)-1.5,X(0.06)+1.5,Y(0.8)-1.5,Y(0.8)+1.5,0,7.5,mat="wall")
    s.walls(X(0.3),X(0.45),Y(0.0),Y(0.2),0,5.6)
    s.roof_gable(X(0.3),X(0.45),Y(0.0),Y(0.2),5.6,9.0,axis="v")

def identity(s):
    s.win(((X(0.03),Y(0.18)),(X(0.7),Y(0.18))),0.357,1.15,1.2,3.8,"arch")
    s.win(((X(0.03),Y(0.18)),(X(0.7),Y(0.18))),0.500,1.15,1.2,3.8,"arch")
    s.win(((X(0.03),Y(0.18)),(X(0.7),Y(0.18))),0.643,1.15,1.2,3.8,"arch")
    s.win(((X(0.03),Y(0.18)),(X(0.7),Y(0.18))),0.786,1.15,1.2,3.8,"arch")
    s.win(((X(0.03),Y(0.18)),(X(0.7),Y(0.18))),0.929,1.15,1.2,3.8,"arch")
    s.win(((X(0.7),Y(0.18)),(X(0.7),Y(0.82))),0.167,1.15,1.2,3.8,"arch")
    s.win(((X(0.03),Y(0.82)),(X(0.03),Y(0.18))),0.167,1.15,1.2,3.8,"arch")
    s.win(((X(0.7),Y(0.18)),(X(0.7),Y(0.82))),0.500,1.15,1.2,3.8,"arch")
    s.win(((X(0.03),Y(0.82)),(X(0.03),Y(0.18))),0.500,1.15,1.2,3.8,"arch")
    s.win(((X(0.7),Y(0.18)),(X(0.7),Y(0.82))),0.833,1.15,1.2,3.8,"arch")
    s.win(((X(0.03),Y(0.82)),(X(0.03),Y(0.18))),0.833,1.15,1.2,3.8,"arch")
    s.win(((X(0.03),Y(0.18)),(X(0.7),Y(0.18))),0.15,1.6,0.15,3.4,"door")

def finish(s):
    s.box(X(0.06)-1.7,X(0.06)+1.7,Y(0.8)-1.7,Y(0.8)+1.7,7.5,8.3,mat="trim")
    s.win(((X(0.06)-1.5,Y(0.8)-1.5),(X(0.06)+1.5,Y(0.8)-1.5)),0.5,0.95,4.3,6.8,"gothic")
    s.dormer(X(0.3),Y(0.22),"S",5.199999999999999,w=1.7,h=1.7,depth=1.7)
    s.dormer(X(0.55),Y(0.22),"S",5.199999999999999,w=1.7,h=1.7,depth=1.7)
    s.box(X(0.24000000000000002),X(0.56),Y(0.18)-0.14,Y(0.18)+0.02,4.25,4.949999999999999,mat="trim")

def stage5(s):
# stepped gable ends + battlements, SE tower cap, arched portico, dormers, pattern bands
    for fx in (0.03,0.70):
        for i,h in enumerate((6.4,7.6,8.8,10.0)):
            s.box(X(fx)-0.30,X(fx)+0.30,Y(0.30+i*0.13)-0.55,Y(0.30+i*0.13)+0.55,5.6,h,mat="wall")
            s.box(X(fx)-0.38,X(fx)+0.38,Y(0.30+i*0.13)-0.62,Y(0.30+i*0.13)+0.62,h,h+0.28,mat="trim")
    s.pyramid(X(0.06),Y(0.8),1.85,1.85,8.3,10.6)
    s.walls(X(0.30),X(0.45),Y(0.0)-0.9,Y(0.02),0,4.6)
    s.win(((X(0.30),Y(0.0)-0.9),(X(0.45),Y(0.0)-0.9)),0.5,2.0,0.2,4.2,"arch")
    s.roof_gable(X(0.30),X(0.45),Y(0.0)-1.0,Y(0.20),4.6,6.2,axis="v",over=0.15)
    s.dormer(X(0.30),Y(0.78),"N",5.2,w=1.9,h=1.5,depth=1.6)
    s.dormer(X(0.55),Y(0.78),"N",5.2,w=1.9,h=1.5,depth=1.6)
    for h in (2.0,4.15,5.25):
        s.band(X(0.03),X(0.70),Y(0.18),Y(0.82),h,h+0.28,mat="trim",off=0.06)
    s.brackets(((X(0.05),Y(0.17)),(X(0.68),Y(0.17))),5.65,n=18)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m, total 10.5m from Section 7/photo proportions; Overture height 4.4003520011901855.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
