#!/usr/bin/env python3
"""Great Northern Railway Depot (77001033), Front St., Mayville.
Evidence read/viewed 2026-12-30: 1-story brick depot 28x137ft, stone foundation, steep wood-shingled hipped roof over main north block, gabled freight wing south, segmental-arch openings, 9/9 sash, rectangular window bay + entrances east (track) side, freight doors S/E/W of wing, two brick chimneys. Photo viewed (facade east+south). Footprint wider than building (platform/merged); modelled narrow long volume centred in footprint.
Match: confident: score 34.7, dist 5.3m; footprint oversize flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='77001033'; NAME='Great Northern Railway Depot'; GERS='4d972ea6-5626-4ad2-86f8-a8ac70c81d65'
ANG=0; EAVE=3.8; TOTAL=6.6
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE='brick'
ANCHOR=(-97.3239815, 47.4999779)
FOOTPRINTS=[
 {"gersId": '4d972ea6-5626-4ad2-86f8-a8ac70c81d65', "version": 1, "outline": [[-97.3241525, 47.5000394], [-97.3240512, 47.500064], [-97.3240892, 47.5000407], [-97.3240929, 47.4999885], [-97.3240408, 47.4999499], [-97.3240139, 47.499949], [-97.3240008, 47.4999244], [-97.3240207, 47.4999122], [-97.3240244, 47.49986], [-97.3239724, 47.4998213], [-97.3238951, 47.4998189], [-97.3238379, 47.499854], [-97.3238343, 47.4999062], [-97.3238863, 47.4999448], [-97.32391, 47.4999456], [-97.3239239, 47.4999718], [-97.3239064, 47.4999825], [-97.3239027, 47.5000347], [-97.3239547, 47.5000734], [-97.324006, 47.500075], [-97.3239246, 47.5000948], [-97.3239527, 47.5001476], [-97.3241806, 47.5000922], [-97.3241525, 47.5000394]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000018000000aa9a20eabe5458c011db824a01c04740b18e3e41bd5458c017f4de1802c0474028bfa0e0bd5458c0a0956a5501c04740699725f0bd5458c024f0879fffbf474076a49f15bd5458c0b911bb5bfebf4740c3fccba4bc5458c07e552e54febf47402ef8d96dbc5458c0783cd285fdbf4740886e51c1bc5458c08aef7a1ffdbf4740c946d6d0bc5458c00e4a9869fbbf4740a0b3bbf6bb5458c00facf424fabf47406b7583b2ba5458c01bb6d210fabf4740246d99c2b95458c02c634337fbbf4740adf47fb3b95458c0a80826edfcbf4740d6879a8dba5458c013e7f230febf47403b3602f1ba5458c0b9e3a837febf474023394f2bbb5458c00cf67013ffbf4740c4bde8e1ba5458c04209336dffbf474083e563d2ba5458c0beae152301c04740ac787eacbb5458c0bd4cb96702c047404c6da983bc5458c00b46257502c04740acd73e2ebb5458c028733d1b03c04740dcfc1aa4bb5458c0219628d604c04740dabffc5fbf5458c00afe6d0503c04740aa9a20eabe5458c011db824a01c04740',-97.3239815,47.4999779)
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
    s.walls(X(0.34),X(0.66),Y(0.56),Y(0.97),0,3.8)
    s.roof_hip(X(0.34),X(0.66),Y(0.56),Y(0.97),3.8,6.6,inset=min(WD,DP)*0.22)
    s.walls(X(0.34),X(0.66),Y(0.03),Y(0.56),0,3.5)
    s.roof_gable(X(0.34),X(0.66),Y(0.03),Y(0.56),3.5,5.9,axis='v')

def identity(s):
    s.win(((X(0.66),Y(0.56)),(X(0.66),Y(0.97))),0.125,1.1,1.1,3.1,"arch")
    s.win(((X(0.66),Y(0.56)),(X(0.66),Y(0.97))),0.300,1.15,0.15,3.10,"door")
    s.win(((X(0.66),Y(0.56)),(X(0.66),Y(0.97))),0.625,1.1,1.1,3.1,"arch")
    s.win(((X(0.66),Y(0.56)),(X(0.66),Y(0.97))),0.875,1.1,1.1,3.1,"arch")
    s.win(((X(0.34),Y(0.97)),(X(0.34),Y(0.56))),0.125,1.1,1.1,3.1,"arch")
    s.win(((X(0.34),Y(0.97)),(X(0.34),Y(0.56))),0.500,1.15,0.15,3.10,"door")
    s.win(((X(0.34),Y(0.97)),(X(0.34),Y(0.56))),0.500,1.15,0.15,3.10,"door")
    s.win(((X(0.34),Y(0.97)),(X(0.34),Y(0.56))),0.875,1.1,1.1,3.1,"arch")
    s.win(((X(0.66),Y(0.03)),(X(0.66),Y(0.56))),0.167,1.8,0.2,3.0,"door")
    s.win(((X(0.66),Y(0.03)),(X(0.66),Y(0.56))),0.500,1.8,0.2,3.0,"door")
    s.win(((X(0.66),Y(0.03)),(X(0.66),Y(0.56))),0.833,1.8,0.2,3.0,"door")
    s.win(((X(0.34),Y(0.56)),(X(0.34),Y(0.03))),0.167,1.8,0.2,3.0,"door")
    s.win(((X(0.34),Y(0.56)),(X(0.34),Y(0.03))),0.500,1.8,0.2,3.0,"door")
    s.win(((X(0.34),Y(0.56)),(X(0.34),Y(0.03))),0.833,1.8,0.2,3.0,"door")
    s.win(((X(0.66),Y(0.03)),(X(0.34),Y(0.03))),0.500,1.9,0.2,3.0,"door")
    s.win(((X(0.34),Y(0.97)),(X(0.66),Y(0.97))),0.250,1.0,1.1,3.1,"arch")
    s.win(((X(0.34),Y(0.97)),(X(0.66),Y(0.97))),0.750,1.0,1.1,3.1,"arch")
    s.box(X(0.66),X(0.72),Y(0.70),Y(0.84),0,3.4,mat='wall')

def finish(s):
    s.band(X(0.34),X(0.66),Y(0.03),Y(0.97),0,0.5,mat='trim',off=0.06)
    s.chimney(X(0.50),Y(0.90),5.6,7.6,0.8)
    s.chimney(X(0.50),Y(0.14),5.0,6.8,0.8)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.14,0.36,0.58,0.80):
        s.win(((X(0.66),Y(0.03)),(X(0.66),Y(0.97))),f,1.25,0.9,3.3,'arch'); s.win(((X(0.34),Y(0.97)),(X(0.34),Y(0.03))),f,1.25,0.9,3.3,'arch')  # segmental-arch openings both sides
    for f in (0.22,0.50,0.78): s.win(((X(0.66),Y(0.03)),(X(0.66),Y(0.56))),f,1.9,0.15,3.1,'door')  # freight doors, east wing
    s.box(X(0.64),X(0.74),Y(0.68),Y(0.86),0,3.6,mat='wall'); s.roof_shed_u(X(0.64),X(0.74),Y(0.68),Y(0.86),4.0,3.6)  # track-side window bay enlarged
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8m, total 6.6m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
