#!/usr/bin/env python3
"""Minto School (91002002), Jct. of Major Ave. and Third St., Minto.
Evidence read/viewed 2026-12-30: Minto School 1895 2.5-story buff brick, 62x70ft, raised basement face brick, American bond, hipped asphalt roof, shed-roofed dormers facing four cardinal directions, original 4/4 wood windows, rear additions/Quonset gymnasium excluded, faces east. Section 7 read; Photos PDF fetched.
Match: reassigned: 409m2 footprint matches 62x70ft school; top 55m2 fragment rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='91002002'; NAME='Minto School'; GERS='661b74a3-fdaa-4de1-ba9f-3d40f40ab4fb'
ANG=89.3; EAVE=8.6; TOTAL=12.0
WALL=[0.74, 0.6, 0.42, 1]; ROOF=[0.38, 0.35, 0.33, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.37374023076924,48.29333032307692)
FOOTPRINTS=[
 {"gersId": '661b74a3-fdaa-4de1-ba9f-3d40f40ab4fb', "version": 1, "outline": [[-97.3738739, 48.2933954], [-97.3738736, 48.2933309], [-97.3738734, 48.2932796], [-97.3738177, 48.2932797], [-97.3738174, 48.2932123], [-97.3736407, 48.2932126], [-97.373641, 48.29328], [-97.3735825, 48.2932802], [-97.373583, 48.293396], [-97.3736415, 48.2933959], [-97.3736416, 48.2934182], [-97.3738184, 48.2934179], [-97.3738183, 48.2933955], [-97.3738739, 48.2933954]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000e000000fe54cb8ced5758c0ffe5fffa8d2548409e35898bed5758c00034efdd8b2548400976b28aed5758c0bf4a992f8a2548409f0a13a1ec5758c0540a70308a2548403febd09fec5758c079a40bfb8725484017bdaebae95758c037e38ffd8725484077dcf0bbe95758c01349f4328a254840e8f692c6e85758c03cc8a1348a254840dcd5abc8e85758c07c6308008e2548406bbb09bee95758c0e7a331ff8d254840351b75bee95758c08d8642ba8e25484028a902a4ec5758c0cf47beb78e2548405d4997a3ec5758c094a5d6fb8d254840fe54cb8ced5758c0ffe5fffa8d254840',-97.37374023076924,48.29333032307692)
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
    s.walls(X(0.06),X(0.94),Y(0.06),Y(0.94),0,8.6)
    s.roof_hip(X(0.06),X(0.94),Y(0.06),Y(0.94),8.6,12.0,3.2)

def identity(s):
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.100,1.15,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.300,1.15,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.700,1.15,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.900,1.15,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.100,1.15,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.100,1.15,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.300,1.15,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.300,1.15,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.500,1.15,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.500,1.15,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.700,1.15,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.700,1.15,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.900,1.15,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.900,1.15,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.100,1.15,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.300,1.15,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.500,1.15,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.700,1.15,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.900,1.15,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.100,1.15,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.100,1.15,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.300,1.15,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.300,1.15,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.500,1.15,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.500,1.15,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.700,1.15,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.700,1.15,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.900,1.15,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.900,1.15,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.5,1.7,0.15,3.2,"door")

def finish(s):
    s.dormer(X(0.5),Y(0.1),"S",8.2,w=1.7,h=1.7,depth=1.7)
    s.dormer(X(0.5),Y(0.8999999999999999),"N",8.2,w=1.7,h=1.7,depth=1.7)
    s.chimney(X(0.75),Y(0.75),10.2,12.4,0.85)
    s.steps(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.5,w=2.8,top=0.75,n=3)

def stage5(s):
# shed dormers E/W, arched central entry, raised-basement articulation
    s.dormer(X(0.92),Y(0.5),"E",8.2,w=2.4,h=1.5,depth=1.7)
    s.dormer(X(0.08),Y(0.5),"W",8.2,w=2.4,h=1.5,depth=1.7)
    s.box(X(0.40),X(0.60),Y(0.06)-0.55,Y(0.06)+0.05,0,4.6,mat="wall")
    s.win(((X(0.40),Y(0.06)-0.55),(X(0.60),Y(0.06)-0.55)),0.5,1.8,0.9,4.3,"arch")
    s.band(X(0.06),X(0.94),Y(0.06),Y(0.94),0,1.75,mat="accent",off=0.07)
    s.band(X(0.06),X(0.94),Y(0.06),Y(0.94),1.75,2.0,mat="trim",off=0.09)
    for t in (0.18,0.38,0.62,0.82):
        s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),t,1.0,0.45,1.55,"rect")
    s.steps(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.5,w=4.2,top=1.5,n=6)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m, total 12.0m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
