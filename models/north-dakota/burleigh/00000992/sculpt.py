#!/usr/bin/env python3
"""Brandt, Dr. Albert M. and Evelyn M., House (00000992), 323 E. Ave. B, Bismarck.
Evidence read/viewed 2026-12-30: 2-story English Tudor Revival, comb-finished yellow-beige Hebron brick with dark red-brown trim, steep cedar-shake (waved/thatch) roofs, long axial clipped gable + dominant front (north) gable projecting 4ft, Tudor-arch doorway in cast stone, balcony/French doors above, leaded casements, massive side chimney, hipped/arched dormers, detached garage excluded. Photo viewed (camera SE). GIS point + nomination UTM northing ~1.2km south of Ave B; reassigned by address/SE-corner-of-Ave-B-and-4th + facing mansion across street to footprint south of Ave B east of 4th.
Match: reassigned by address/corner convergence; GIS point rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='00000992'; NAME='Brandt, Dr. Albert M. and Evelyn M., House'; GERS='e29998c2-2104-44e1-bb3d-4aeb4451c52e'
ANG=0; EAVE=5.4; TOTAL=9.4
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.42, 0.34, 0.26, 1]; ACCENT=[0.38, 0.22, 0.18, 1]; TEXTURE='brick'
ANCHOR=(-100.785682, 46.810457)
FOOTPRINTS=[
 {"gersId": 'e29998c2-2104-44e1-bb3d-4aeb4451c52e', "version": 2, "outline": [[-100.785817, 46.810396], [-100.785645, 46.810396], [-100.785645, 46.810434], [-100.785584, 46.810434], [-100.785584, 46.810541], [-100.785817, 46.810541], [-100.785817, 46.810396]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000700000003e962d34a3259c094675e0ebb6747400551f701483259c094675e0ebb6747400551f701483259c082c8224dbc674740b2101d02473259c082c8224dbc674740b2101d02473259c09888b7cebf67474003e962d34a3259c09888b7cebf67474003e962d34a3259c094675e0ebb674740',-100.785682,46.810457)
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
    s.walls(X(0.05),X(0.95),Y(0.18),Y(0.82),0,5.4)
    s.roof_gable(X(0.05),X(0.95),Y(0.18),Y(0.82),5.4,9.4,axis='u')
    s.walls(X(0.38),X(0.62),Y(0.82),Y(0.97),0,5.8)
    s.roof_gable(X(0.38),X(0.62),Y(0.82),Y(0.97),5.8,8.8,axis='v')

def identity(s):
    s.win(((X(0.05),Y(0.82)),(X(0.95),Y(0.82))),0.100,1.0,0.9,2.8,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.95),Y(0.82))),0.300,1.0,0.9,2.8,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.95),Y(0.82))),0.500,1.0,0.9,2.8,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.95),Y(0.82))),0.700,1.0,0.9,2.8,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.95),Y(0.82))),0.900,1.0,0.9,2.8,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.95),Y(0.82))),0.100,1.0,3.5,5.1,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.95),Y(0.82))),0.300,1.0,3.5,5.1,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.95),Y(0.82))),0.500,1.0,3.5,5.1,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.95),Y(0.82))),0.700,1.0,3.5,5.1,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.95),Y(0.82))),0.900,1.0,3.5,5.1,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.05),Y(0.18))),0.100,1.0,0.9,2.8,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.05),Y(0.18))),0.300,1.0,0.9,2.8,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.05),Y(0.18))),0.500,1.15,0.15,2.80,"door")
    s.win(((X(0.95),Y(0.18)),(X(0.05),Y(0.18))),0.700,1.0,0.9,2.8,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.05),Y(0.18))),0.900,1.0,0.9,2.8,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.05),Y(0.18))),0.100,1.0,3.5,5.1,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.05),Y(0.18))),0.300,1.0,3.5,5.1,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.05),Y(0.18))),0.500,1.0,3.5,5.1,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.05),Y(0.18))),0.700,1.0,3.5,5.1,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.05),Y(0.18))),0.900,1.0,3.5,5.1,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.95),Y(0.82))),0.250,0.9,0.9,2.8,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.95),Y(0.82))),0.750,0.9,0.9,2.8,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.95),Y(0.82))),0.250,0.9,3.5,5.1,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.95),Y(0.82))),0.750,0.9,3.5,5.1,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.05),Y(0.18))),0.250,0.9,0.9,2.8,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.05),Y(0.18))),0.750,0.9,0.9,2.8,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.05),Y(0.18))),0.250,0.9,3.5,5.1,"rect")
    s.win(((X(0.05),Y(0.82)),(X(0.05),Y(0.18))),0.750,0.9,3.5,5.1,"rect")
    s.win(((X(0.38),Y(0.97)),(X(0.62),Y(0.97))),0.5,1.2,0.2,2.7,'arch')
    s.win(((X(0.38),Y(0.97)),(X(0.62),Y(0.97))),0.5,1.4,3.4,5.2,'rect')
    s.dormer(X(0.20),Y(0.68),'N',5.2,w=1.1,h=1.3)
    s.dormer(X(0.80),Y(0.68),'N',5.2,w=1.1,h=1.3)

def finish(s):
    s.chimney(X(0.90),Y(0.50),6.5,10.2,1.1)
    s.steps(((X(0.38),Y(0.97)),(X(0.62),Y(0.97))),0.5,w=1.8,top=0.5,n=3)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.box(X(0.40),X(0.60),Y(0.94),Y(1.0),0.4,3.4,mat='trim')  # cast-stone Tudor-arch entry surround
    s.win(((X(0.40),Y(1.0)),(X(0.60),Y(1.0))),0.5,1.5,0.2,3.1,'arch')
    s.box(X(0.36),X(0.64),Y(0.90),Y(1.0),3.4,3.65,mat='accent'); s.rail(((X(0.37),Y(0.99)),(X(0.63),Y(0.99))),3.65,4.5,n=9)  # balcony over entry
    s.win(((X(0.38),Y(0.97)),(X(0.62),Y(0.97))),0.5,1.7,3.8,5.6)  # French doors to balcony
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m, total 9.4m from Section 7/photo proportions; Overture height 5.267374038696289.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
