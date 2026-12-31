#!/usr/bin/env python3
"""Lura Building (85002794), 29 W. Main St., Mayville.
Evidence read/viewed 2026-12-30: 1-story brick commercial block, symmetrically spaced round arches/pilasters/dentils on front (north), rounded-arch crowning cornice feature with 1900 date, altered storefront with awning, rear cinder-block extension. Photo viewed (from north).
Match: confident: point-in-footprint, score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='85002794'; NAME='Lura Building'; GERS='73d0892f-4980-476c-b83d-2a634158851d'
ANG=0; EAVE=4.8; TOTAL=6.2
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.38, 0.44, 1]; TEXTURE='brick'
ANCHOR=(-97.3265844, 47.4998308)
FOOTPRINTS=[
 {"gersId": '73d0892f-4980-476c-b83d-2a634158851d', "version": 1, "outline": [[-97.3264591, 47.4996809], [-97.3265439, 47.4998401], [-97.3266292, 47.5000006], [-97.3267299, 47.4999761], [-97.3265598, 47.4996564], [-97.3264591, 47.4996809]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000d27eb5b4e45458c0caf7318bf5bf474055cd6218e65458c05c5da9c2fabf4740cbfa287ee75458c07d7d080500c0474006c88624e95458c00c248337ffbf47400d4c135be65458c0599eacbdf4bf4740d27eb5b4e45458c0caf7318bf5bf4740',-97.3265844,47.4998308)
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
    s.walls(X(0.05),X(0.95),Y(0.18),Y(0.92),0,4.8)
    s.box(X(0.05),X(0.95),Y(0.18),Y(0.92),4.8,5.5,mat='roof')
    s.walls(X(0.20),X(0.80),Y(0.02),Y(0.18),0,3.6)
    s.box(X(0.20),X(0.80),Y(0.02),Y(0.18),3.6,4.1,mat='roof')

def identity(s):
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.125,1.6,0.6,3.7,"arch")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.500,1.6,0.15,3.10,"door")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.500,1.6,0.15,3.10,"door")
    s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),0.875,1.6,0.6,3.7,"arch")
    s.win(((X(0.95),Y(0.18)),(X(0.95),Y(0.92))),0.250,1.0,1.2,3.4,"rect")
    s.win(((X(0.95),Y(0.18)),(X(0.95),Y(0.92))),0.750,1.0,1.2,3.4,"rect")
    s.box(X(0.38),X(0.62),Y(0.88),Y(0.97),4.8,5.9,mat='wall')
    s.win(((X(0.38),Y(0.97)),(X(0.62),Y(0.97))),0.5,1.2,5.0,5.8,'arch')

def finish(s):
    s.band(X(0.05),X(0.95),Y(0.18),Y(0.92),4.45,4.9,mat='trim',off=0.10)
    s.box(X(0.30),X(0.70),Y(0.92),Y(0.98),3.55,3.72,mat='accent')

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.06,0.31,0.69,0.94): s.box(X(f)-0.28,X(f)+0.28,Y(0.905),Y(0.93),0.4,4.5,mat='trim')  # front pilasters
    for f in (0.19,0.50,0.81): s.win(((X(0.05),Y(0.92)),(X(0.95),Y(0.92))),f,1.9,0.7,4.1,'arch')  # round-arch bays enlarged
    s.brackets(((X(0.05),Y(0.96)),(X(0.95),Y(0.96))),4.55,n=16)  # dentils
    s.box(X(0.34),X(0.66),Y(0.90),Y(0.96),4.8,6.15,mat='wall'); s.win(((X(0.34),Y(0.96)),(X(0.66),Y(0.96))),0.5,1.5,5.0,6.0,'arch')  # dated crowning cornice
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m, total 6.2m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
