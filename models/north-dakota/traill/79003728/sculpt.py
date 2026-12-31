#!/usr/bin/env python3
"""Stomner House (79003728), 32 3rd St., NE, Mayville.
Evidence read/viewed 2026-12-30: 2.5-story wood-frame hip-roofed house, full-height gabled facade projection west with round-arch shingled bay, paired windows, sunburst tympanum, 1-story screened porch across facade + north side with turned posts, 2.5-story gabled bay north, stained-glass stair windows south. Photo viewed (facade gable from west).
Match: assumptive: nearest footprint 10.4m, score 29.6 (<34), flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='79003728'; NAME='Stomner House'; GERS='5e41ab24-8f9f-4281-92be-39473267a288'
ANG=0; EAVE=6.8; TOTAL=10.4
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE='clapboard'
ANCHOR=(-97.3228631, 47.5018488)
FOOTPRINTS=[
 {"gersId": '5e41ab24-8f9f-4281-92be-39473267a288', "version": 2, "outline": [[-97.322773, 47.5019065], [-97.3228296, 47.5018928], [-97.322834, 47.501901], [-97.3228955, 47.5018861], [-97.3228911, 47.5018779], [-97.3229526, 47.5018629], [-97.3229291, 47.5018188], [-97.3229162, 47.5018219], [-97.3229014, 47.501794], [-97.3228555, 47.5018051], [-97.3228498, 47.5017944], [-97.3227289, 47.5018237], [-97.322773, 47.5019065]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d00000009c21550a85458c02d93e1783ec04740928b7b3da95458c0870cf5053ec047405c02f04fa95458c0336abe4a3ec04740a321e351aa5458c093e8c0cd3dc04740d9aa6e3faa5458c0e68af7883dc047401fca6141ab5458c0b149230b3dc047404fdbd0deaa5458c04d4233993bc047404f96b5a8aa5458c0537534b33bc047404a35a26aaa5458c01daa29c93ac047405c751daaa95458c0a6bb46263bc047404a213592a95458c071a884cc3ac0474057be1d97a75458c0caed4dc23bc0474009c21550a85458c02d93e1783ec04740',-97.3228631,47.5018488)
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
    s.walls(X(0.22),X(0.92),Y(0.15),Y(0.85),0,6.8)
    s.roof_hip(X(0.22),X(0.92),Y(0.15),Y(0.85),6.8,9.8,inset=min(WD,DP)*0.22)
    s.walls(X(0.04),X(0.22),Y(0.30),Y(0.70),0,7.4)
    s.roof_gable(X(0.04),X(0.22),Y(0.30),Y(0.70),7.4,10.4,axis='u')
    s.walls(X(0.04),X(0.30),Y(0.08),Y(0.92),0,3.1,sides='NS')
    s.roof_shed_u(X(0.04),X(0.30),Y(0.08),Y(0.92),3.1,3.7)
    s.walls(X(0.30),X(0.75),Y(0.85),Y(0.97),0,3.1)
    s.roof_shed_v(X(0.30),X(0.75),Y(0.85),Y(0.97),3.7,3.1)
    s.walls(X(0.40),X(0.65),Y(0.85),Y(0.97),0,6.8)
    s.roof_gable(X(0.40),X(0.65),Y(0.85),Y(0.97),6.8,9.6,axis='v')

def identity(s):
    s.win(((X(0.04),Y(0.70)),(X(0.04),Y(0.30))),0.250,1.15,0.15,2.90,"door")
    s.win(((X(0.04),Y(0.70)),(X(0.04),Y(0.30))),0.750,1.0,1.0,2.9,"rect")
    s.win(((X(0.04),Y(0.70)),(X(0.04),Y(0.30))),0.250,1.0,4.0,6.5,"arch")
    s.win(((X(0.04),Y(0.70)),(X(0.04),Y(0.30))),0.750,1.0,4.0,6.5,"arch")
    s.win(((X(0.22),Y(0.85)),(X(0.92),Y(0.85))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.22),Y(0.85)),(X(0.92),Y(0.85))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.22),Y(0.85)),(X(0.92),Y(0.85))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.22),Y(0.85)),(X(0.92),Y(0.85))),0.167,1.0,4.0,6.5,"rect")
    s.win(((X(0.22),Y(0.85)),(X(0.92),Y(0.85))),0.500,1.0,4.0,6.5,"rect")
    s.win(((X(0.22),Y(0.85)),(X(0.92),Y(0.85))),0.833,1.0,4.0,6.5,"rect")
    s.win(((X(0.92),Y(0.15)),(X(0.22),Y(0.15))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.92),Y(0.15)),(X(0.22),Y(0.15))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.92),Y(0.15)),(X(0.22),Y(0.15))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.92),Y(0.15)),(X(0.22),Y(0.15))),0.167,1.0,4.0,6.5,"rect")
    s.win(((X(0.92),Y(0.15)),(X(0.22),Y(0.15))),0.500,1.0,4.0,6.5,"rect")
    s.win(((X(0.92),Y(0.15)),(X(0.22),Y(0.15))),0.833,1.0,4.0,6.5,"rect")
    s.win(((X(0.92),Y(0.15)),(X(0.92),Y(0.85))),0.250,1.0,1.0,2.9,"rect")
    s.win(((X(0.92),Y(0.15)),(X(0.92),Y(0.85))),0.750,1.0,1.0,2.9,"rect")
    s.win(((X(0.92),Y(0.15)),(X(0.92),Y(0.85))),0.250,1.0,4.0,6.5,"rect")
    s.win(((X(0.92),Y(0.15)),(X(0.92),Y(0.85))),0.750,1.0,4.0,6.5,"rect")
    s.win(((X(0.04),Y(0.70)),(X(0.04),Y(0.30))),0.5,0.9,7.8,9.3,'arch')

def finish(s):
    s.chimney(X(0.70),Y(0.50),8.8,10.6,0.7)
    s.rail(((X(0.04),Y(0.08)),(X(0.04),Y(0.92))),3.7,4.4,n=12)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.win(((X(0.04),Y(0.70)),(X(0.04),Y(0.30))),0.5,2.0,4.6,7.2,'arch')  # round-arch shingled facade bay window
    s.win(((X(0.04),Y(0.70)),(X(0.04),Y(0.30))),0.5,1.5,7.6,9.6,'disc')  # sunburst tympanum
    s.band(X(0.04),X(0.22),Y(0.30),Y(0.70),4.35,4.7,mat='accent',off=0.09)  # shingled bay band
    for f in (0.16,0.34,0.52,0.70,0.88): s.column(X(0.05),Y(f),0.25,3.2,r=0.13)  # screened-porch turned posts, west
    for f in (0.38,0.56,0.70): s.column(X(f),Y(0.955),0.25,3.2,r=0.13)  # porch posts, north
    s.box(X(0.03),X(0.31),Y(0.07),Y(0.93),0,0.25,mat='trim')
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m, total 10.4m from Section 7/photo proportions; Overture height 5.603571891784668.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
