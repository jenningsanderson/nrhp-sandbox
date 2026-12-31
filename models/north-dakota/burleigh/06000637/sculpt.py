#!/usr/bin/env python3
"""Lundquist, Oliver and Gertrude, House (06000637), 622 W. Thayer St., Bismarck.
Evidence read/viewed 2026-12-30: Craftsman bungalow 1.5-story, stucco ground + front dormer, wood-shingle gable ends/rear dormer, side-facing gable, gabled dormers south+north, recessed entry porch SE corner under roof, exterior brick chimney west, attached garage north excluded from principal volume. Nomination photos interior only; exterior from Section 7.
Match: assumptive: nearest footprint 6.9m, score 33.1 (<34), flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='06000637'; NAME='Lundquist, Oliver and Gertrude, House'; GERS='493565b1-acff-4e3a-8cf3-178a3c389625'
ANG=0; EAVE=4.7; TOTAL=7.5
WALL=[0.84, 0.79, 0.7, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.52, 0.34, 0.26, 1]; TEXTURE='stucco'
ANCHOR=(-100.8001935, 46.8079918)
FOOTPRINTS=[
 {"gersId": '493565b1-acff-4e3a-8cf3-178a3c389625', "version": 2, "outline": [[-100.800258, 46.807899], [-100.800124, 46.807898], [-100.800121, 46.808056], [-100.800201, 46.808057], [-100.800202, 46.80802], [-100.800255, 46.808021], [-100.800258, 46.807899]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000003197546d373359c04dbc033c69674740a92f4b3b353359c07d40a03369674740f1f5b52e353359c015ab06616e6747407f4e417e363359c0e5266a696e674740670c7382363359c0c84109336d674740795dbf60373359c098bd6c3b6d6747403197546d373359c04dbc033c69674740',-100.8001935,46.8079918)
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
    s.walls(X(0.10),X(0.90),Y(0.18),Y(0.82),0,4.7)
    s.roof_gable(X(0.10),X(0.90),Y(0.18),Y(0.82),4.7,7.5,axis='u')

def identity(s):
    s.win(((X(0.90),Y(0.18)),(X(0.10),Y(0.18))),0.167,1.1,1.0,2.9,"rect")
    s.win(((X(0.90),Y(0.18)),(X(0.10),Y(0.18))),0.500,1.1,1.0,2.9,"rect")
    s.win(((X(0.90),Y(0.18)),(X(0.10),Y(0.18))),0.820,1.15,0.15,2.90,"door")
    s.win(((X(0.90),Y(0.18)),(X(0.90),Y(0.82))),0.300,1.15,0.15,2.90,"door")
    s.win(((X(0.90),Y(0.18)),(X(0.90),Y(0.82))),0.750,1.0,1.0,2.9,"rect")
    s.win(((X(0.10),Y(0.82)),(X(0.10),Y(0.18))),0.250,1.0,1.0,2.9,"rect")
    s.win(((X(0.10),Y(0.82)),(X(0.10),Y(0.18))),0.750,1.0,1.0,2.9,"rect")
    s.win(((X(0.10),Y(0.82)),(X(0.90),Y(0.82))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.10),Y(0.82)),(X(0.90),Y(0.82))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.10),Y(0.82)),(X(0.90),Y(0.82))),0.833,1.0,1.0,2.9,"rect")
    s.dormer(X(0.45),Y(0.32),'S',4.5,w=1.9,h=1.7)
    s.dormer(X(0.45),Y(0.68),'N',4.5,w=1.7,h=1.6)
    s.box(X(0.72),X(0.94),Y(0.04),Y(0.20),3.0,3.3,mat='roof')
    s.column(X(0.90),Y(0.08),0,3.0,r=0.18)

def finish(s):
    s.chimney(X(0.08),Y(0.50),0,8.2,0.8)
    s.steps(((X(0.10),Y(0.18)),(X(0.90),Y(0.18))),0.82,w=1.6,top=0.7,n=4)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.box(X(0.70),X(0.96),Y(0.02),Y(0.22),0,0.3,mat='trim'); s.column(X(0.93),Y(0.06),0.3,3.0,r=0.20); s.column(X(0.74),Y(0.06),0.3,3.0,r=0.20)  # recessed porch, defined
    s.band(X(0.10),X(0.90),Y(0.18),Y(0.82),3.15,4.7,mat='accent',off=0.06)  # wood-shingle upper storey over stucco ground
    s.band(X(0.10),X(0.90),Y(0.18),Y(0.82),3.0,3.2,mat='trim',off=0.09)
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.7m, total 7.5m from Section 7/photo proportions; Overture height 5.932695388793945.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
