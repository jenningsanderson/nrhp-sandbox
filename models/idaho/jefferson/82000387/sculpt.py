#!/usr/bin/env python3
"""Scott, Josiah, House (82000387), SW of Annis, Annis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1908-10 one-and-a-half-story Colonial Revival house of local Menan Butte tuff in two grey shades, lighter stone quoins/sills/lintels/foundation, central cubically-massed section with steep hipped roof, gabled ells projecting front and west, half-story dormers front/east/rear, gables with fully returned eaves forming pediments filled with double-hung sash and shaped shingles, two tall brick chimneys, concrete-masked stone foundation. Photo 1 from north viewed (front gabled ell left, dormer right, stone walls, chimney).
MATCH: Chosen 2eb5742e point-in-footprint (true dist 0.0m recomputed), area 92.1m2; nearest other 26m2 outbuilding 12.5m SE rejected. Front modelled north (+v) per photo caption. Original score/distM not trusted (offset bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82000387"; NAME="Scott, Josiah, House"; GERS="2eb5742e-bb2a-4507-b216-42fe3b4c8fd2"
ANG=0; EAVE=3.9; TOTAL=7.0
WALL=[0.52, 0.5, 0.48, 1]; ROOF=[0.38, 0.33, 0.29, 1]; ACCENT=[0.8, 0.78, 0.72, 1]; TEXTURE="stone"
ANCHOR=(-111.951414217,43.720316967)
FOOTPRINTS=[
 {'gersId': '2eb5742e-bb2a-4507-b216-42fe3b4c8fd2', 'version': 2, 'outline': [[-111.9513634, 43.7203784], [-111.9514772, 43.7203767], [-111.9514745, 43.7202858], [-111.9514424, 43.7202862], [-111.9513671, 43.7202873], [-111.9513607, 43.7202874], [-111.9513634, 43.7203784]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000021675023e3fc5bc0565f025c35dc4540f038a000e5fc5bc074a6bf4d35dc4540971e4df5e4fc5bc0f862395332dc4540c701aa6ee4fc5bc04b61945632dc4540623fd532e3fc5bc0b19cce5f32dc4540c74cfd17e3fc5bc0455ca56032dc454021675023e3fc5bc0565f025c35dc4540",-111.951414217,43.720316967)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
_UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0,U1=min(p[0] for p in _UV),max(p[0] for p in _UV)
V0,V1=min(p[1] for p in _UV),max(p[1] for p in _UV)
W,D=U1-U0,V1-V0
def X(f): return U0+f*W
def Y(f): return V0+f*D
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(X(.18),X(1),Y(0),Y(.78),0,EAVE)
    s.roof_hip(X(.18),X(1),Y(0),Y(.78),EAVE,6.6,2.8,over=0.4)
    s.walls(X(0),X(.52),Y(.55),Y(1),0,3.7)
    s.roof_gable(X(0),X(.52),Y(.55),Y(1),3.7,6.2,axis='v',over=0.4)
    s.walls(X(0),X(.34),Y(.05),Y(.48),0,3.5)
    s.roof_gable(X(0),X(.34),Y(.05),Y(.48),3.5,5.7,axis='u',over=0.35)
    # Stage 2: openings / identity
    s.win(((X(0),Y(1)),(X(.52),Y(1))),.5,1.15,1.0,2.9)
    s.win(((X(0),Y(1)),(X(.52),Y(1))),.5,.95,4.2,5.7)
    s.win(((X(.52),Y(.78)),(X(1),Y(.78))),.45,1.1,0.35,2.7,'door')
    s.win(((X(.52),Y(.78)),(X(1),Y(.78))),.82,.95,1.0,2.9)
    for t in (.3,.65):
        s.win(((X(1),Y(0)),(X(1),Y(.78))),t,.95,1.0,2.9)
        s.win(((X(.18),Y(0)),(X(1),Y(0))),t,.95,1.0,2.9)
    s.win(((X(0),Y(.05)),(X(0),Y(.48))),.5,.95,1.0,2.8)
    s.dormer(X(.72),Y(.74),'N',4.0,w=1.15,h=1.45,depth=1.25)
    s.dormer(X(.96),Y(.40),'E',4.0,w=1.15,h=1.45,depth=1.25)
    s.dormer(X(.60),Y(.04),'S',4.0,w=1.15,h=1.45,depth=1.25)
    # Stage 3: materials refinement / features (candidate)
    s.chimney(X(.62),Y(.42),5.8,7.5,0.75)
    s.chimney(X(.30),Y(.30),5.4,7.0,0.75)
    s.band(X(.18),X(1),Y(0),Y(.78),0,0.55,mat='trim',off=0.07)
    s.band(X(0),X(.52),Y(.55),Y(1),3.55,3.8,mat='trim',off=0.08)
    s.steps(((X(.52),Y(.78)),(X(1),Y(.78))),.45,w=1.9,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 7.0m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
