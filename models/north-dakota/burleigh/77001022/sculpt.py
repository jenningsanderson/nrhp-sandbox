#!/usr/bin/env python3
"""Northern Pacific Railway Depot (77001022), 410 E. Main Ave., Bismarck.
Evidence read/viewed 2026-12-30: NP depot 3-part: 2-story central block 44x36ft, 1-story wings 51.5/61.5x33ft, twin 13ft-square towers flanking north facade (domes/cupolas removed 1954, peaked tile roofs, Tuscan campanile effect), terracotta Monad plaques, recessed entrance portico 6 concrete Tuscan columns, shaped gables, arch-system wing walls, marble-chip concrete walls, red tile roof originally. Photo viewed (facade north). Footprint includes shelters/platform; 3-part volume modelled within.
Match: confident point-in-footprint score 90; footprint oversize flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='77001022'; NAME='Northern Pacific Railway Depot'; GERS='02d82595-580d-4991-b367-6ddd4598088b'
ANG=0; EAVE=7.2; TOTAL=12.4
WALL=[0.8, 0.76, 0.7, 1]; ROOF=[0.56, 0.32, 0.26, 1]; ACCENT=[0.62, 0.42, 0.32, 1]; TEXTURE='stucco'
ANCHOR=(-100.7855656, 46.8050233)
FOOTPRINTS=[
 {"gersId": '02d82595-580d-4991-b367-6ddd4598088b', "version": 4, "outline": [[-100.7856825, 46.8050531], [-100.7859779, 46.805056], [-100.7859806, 46.8049261], [-100.7851712, 46.8049182], [-100.7851686, 46.8050454], [-100.7854312, 46.805048], [-100.7854308, 46.8050684], [-100.7856821, 46.8050709], [-100.7856825, 46.8050531]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000087a2409f483259c08f05e0fa0b6747403ef83f764d3259c06bb933130c674740971293814d3259c0329985d107674740b570b43e403259c0447a408f0767474027b6cc33403259c0ca6548ba0b67474084503981443259c0e8da17d00b6747405ad18b7f443259c08385387b0c6747405e23939d483259c00b3b31900c67474087a2409f483259c08f05e0fa0b674740',-100.7855656,46.8050233)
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
    s.walls(X(0.38),X(0.62),Y(0.24),Y(0.78),0,7.2)
    s.roof_gable(X(0.38),X(0.62),Y(0.24),Y(0.78),7.2,9.8,axis='v')
    s.walls(X(0.03),X(0.38),Y(0.30),Y(0.72),0,4.4)
    s.roof_gable(X(0.03),X(0.38),Y(0.30),Y(0.72),4.4,6.8,axis='u')
    s.walls(X(0.62),X(0.97),Y(0.30),Y(0.72),0,4.4)
    s.roof_gable(X(0.62),X(0.97),Y(0.30),Y(0.72),4.4,6.8,axis='u')
    s.box(X(0.32),X(0.42),Y(0.72),Y(0.88),0,10.4,mat='wall')
    s.box(X(0.58),X(0.68),Y(0.72),Y(0.88),0,10.4,mat='wall')
    s.pyramid(X(0.37),Y(0.80),2.4,2.4,10.4,12.6,mat='roof')
    s.pyramid(X(0.63),Y(0.80),2.4,2.4,10.4,12.6,mat='roof')
    s.box(X(0.42),X(0.58),Y(0.78),Y(0.90),3.8,4.2,mat='trim')

def identity(s):
    s.win(((X(0.03),Y(0.72)),(X(0.38),Y(0.72))),0.125,1.3,0.8,3.6,"arch")
    s.win(((X(0.03),Y(0.72)),(X(0.38),Y(0.72))),0.375,1.3,0.8,3.6,"arch")
    s.win(((X(0.03),Y(0.72)),(X(0.38),Y(0.72))),0.625,1.3,0.8,3.6,"arch")
    s.win(((X(0.03),Y(0.72)),(X(0.38),Y(0.72))),0.875,1.3,0.8,3.6,"arch")
    s.win(((X(0.62),Y(0.72)),(X(0.97),Y(0.72))),0.125,1.3,0.8,3.6,"arch")
    s.win(((X(0.62),Y(0.72)),(X(0.97),Y(0.72))),0.375,1.3,0.8,3.6,"arch")
    s.win(((X(0.62),Y(0.72)),(X(0.97),Y(0.72))),0.625,1.3,0.8,3.6,"arch")
    s.win(((X(0.62),Y(0.72)),(X(0.97),Y(0.72))),0.875,1.3,0.8,3.6,"arch")
    s.win(((X(0.38),Y(0.78)),(X(0.62),Y(0.78))),0.250,1.1,4.6,6.6,"arch")
    s.win(((X(0.38),Y(0.78)),(X(0.62),Y(0.78))),0.750,1.1,4.6,6.6,"arch")
    s.win(((X(0.97),Y(0.24)),(X(0.03),Y(0.24))),0.062,1.3,0.8,3.6,"arch")
    s.win(((X(0.97),Y(0.24)),(X(0.03),Y(0.24))),0.188,1.3,0.8,3.6,"arch")
    s.win(((X(0.97),Y(0.24)),(X(0.03),Y(0.24))),0.312,1.3,0.8,3.6,"arch")
    s.win(((X(0.97),Y(0.24)),(X(0.03),Y(0.24))),0.500,1.3,0.15,3.10,"door")
    s.win(((X(0.97),Y(0.24)),(X(0.03),Y(0.24))),0.500,1.3,0.15,3.10,"door")
    s.win(((X(0.97),Y(0.24)),(X(0.03),Y(0.24))),0.688,1.3,0.8,3.6,"arch")
    s.win(((X(0.97),Y(0.24)),(X(0.03),Y(0.24))),0.812,1.3,0.8,3.6,"arch")
    s.win(((X(0.97),Y(0.24)),(X(0.03),Y(0.24))),0.938,1.3,0.8,3.6,"arch")
    s.column(X(0.44),Y(0.89),0,3.8,r=0.26)
    s.column(X(0.50),Y(0.89),0,3.8,r=0.26)
    s.column(X(0.56),Y(0.89),0,3.8,r=0.26)
    s.win(((X(0.42),Y(0.78)),(X(0.58),Y(0.78))),0.5,1.8,0.2,3.4,'door')

def finish(s):
    s.band(X(0.03),X(0.97),Y(0.24),Y(0.78),0,0.6,mat='trim',off=0.07)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.10,0.20,0.30,0.70,0.80,0.90): s.win(((X(0.03),Y(0.72)),(X(0.97),Y(0.72))),f,1.6,0.8,3.9,'arch')  # arch-system wing windows, north
    for f in (0.44,0.56): s.win(((X(0.03),Y(0.72)),(X(0.97),Y(0.72))),f,0.95,0.8,3.2,'disc')  # Monad plaques (discs)
    for f in (0.43,0.47,0.53,0.57): s.column(X(f),Y(0.90),0,3.9,r=0.24)  # portico Tuscan columns (six total with existing)
    s.box(X(0.40),X(0.60),Y(0.76),Y(0.92),3.9,4.5,mat='trim')
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m, total 12.4m from Section 7/photo proportions; Overture height 7.028833389282227.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
