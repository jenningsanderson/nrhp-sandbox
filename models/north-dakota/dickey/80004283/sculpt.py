#!/usr/bin/env python3
"""Dickey County Courthouse (80004283), Off U.S. 281, Ellendale.
Evidence read/viewed 2026-12-30: 1910 Beuchner & Orth courthouse, dark brown brick, white limestone cornices/trim, symmetrical classical facade, central portico with fluted Corinthian columns and pediment, bracketed arched door hood, paired columns on tall dome tower, belvedere finial with belcast roof, dentiled pilasters between second-story windows. Photo viewed.
Match: certain: point-in, name-sim 1.00 Dickey County Courthouse, score 115. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='80004283'; NAME='Dickey County Courthouse'; GERS='7e58f823-87c2-4ad8-b160-4f66d32ccb32'
ANG=0; EAVE=9.0; TOTAL=20.5
WALL=[0.42, 0.26, 0.2, 1]; ROOF=[0.4, 0.42, 0.44, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE='brick'
ANCHOR=(-98.52375559999999,46.00402200952381)
FOOTPRINTS=[
 {"gersId": '7e58f823-87c2-4ad8-b160-4f66d32ccb32', "version": 2, "outline": [[-98.5236957, 46.0041453], [-98.5238215, 46.0041461], [-98.5238218, 46.0041262], [-98.5239516, 46.004127], [-98.5239524, 46.0040714], [-98.5239805, 46.0040716], [-98.5239816, 46.0039832], [-98.5239535, 46.003983], [-98.5239542, 46.0039335], [-98.5238244, 46.0039327], [-98.5238246, 46.0039108], [-98.5237565, 46.0039103], [-98.5236988, 46.00391], [-98.5236985, 46.0039319], [-98.5235526, 46.0039309], [-98.523552, 46.0039805], [-98.5235258, 46.0039803], [-98.5235247, 46.0040687], [-98.5235508, 46.0040689], [-98.5235501, 46.0041245], [-98.523696, 46.0041254], [-98.5236957, 46.0041453]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000160000009323f83a84a158c04ff74bd58700474044dc9c4a86a158c0f6f301dc87004740a3fbde4b86a158c04407133587004740f6ab4a6c88a158c0ea03c93b8700474049aaa56f88a158c0aaec60698500474078cf81e588a158c0d46b0e6b850047402bed1eea88a158c0e1dd808582004740fcc7427488a158c0b75ed383820047408566327788a158c0eeed96e48000474032b6c65686a158c047f1e0dd80004740c7759d5786a158c0f40c2b268000474051a4fb3985a158c00c4ff9218000474016bdf84784a158c04d10751f80004740b69db64684a158c0a0f42ad78000474017afc3e281a158c0d078c7ce8000474058703fe081a158c02ea9da6e820047402f675b7281a158c0052a2d6d820047407c49be6d81a158c0f7b7ba5285004740dbf236db81a158c02137685485004740525447d881a158c0624ed02687004740f2423a3c84a158c09d0a5d2e870047409323f83a84a158c04ff74bd587004740',-98.52375559999999,46.00402200952381)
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
    s.walls(X(0.06),X(0.94),Y(0.14),Y(0.86),0,EAVE)
    s.box(X(0.06),X(0.94),Y(0.14),Y(0.86),EAVE,EAVE+0.5,mat='roof')
    s.walls(X(0.38),X(0.62),Y(0.02),Y(0.20),0,10.2)
    s.pyramid(X(0.5),Y(0.11),WD*0.13,DP*0.10,10.2,11.8)

def identity(s):
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.062,1.25,1.6,4.0,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.188,1.25,1.6,4.0,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.312,1.25,1.6,4.0,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.438,1.25,1.6,4.0,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.562,1.25,1.6,4.0,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.688,1.25,1.6,4.0,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.812,1.25,1.6,4.0,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.938,1.25,1.6,4.0,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.062,1.25,5.4,7.9,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.188,1.25,5.4,7.9,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.312,1.25,5.4,7.9,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.438,1.25,5.4,7.9,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.562,1.25,5.4,7.9,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.688,1.25,5.4,7.9,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.812,1.25,5.4,7.9,"rect")
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.938,1.25,5.4,7.9,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.062,1.25,1.6,4.0,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.188,1.25,1.6,4.0,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.312,1.25,1.6,4.0,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.438,1.25,1.6,4.0,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.562,1.25,1.6,4.0,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.688,1.25,1.6,4.0,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.812,1.25,1.6,4.0,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.938,1.25,1.6,4.0,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.062,1.25,5.4,7.9,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.188,1.25,5.4,7.9,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.312,1.25,5.4,7.9,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.438,1.25,5.4,7.9,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.562,1.25,5.4,7.9,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.688,1.25,5.4,7.9,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.812,1.25,5.4,7.9,"rect")
    s.win(((X(0.94),Y(0.86)),(X(0.06),Y(0.86))),0.938,1.25,5.4,7.9,"rect")
    s.win(((X(0.94),Y(0.14)),(X(0.94),Y(0.86))),0.125,1.25,5.4,7.9,"rect")
    s.win(((X(0.94),Y(0.14)),(X(0.94),Y(0.86))),0.375,1.25,5.4,7.9,"rect")
    s.win(((X(0.94),Y(0.14)),(X(0.94),Y(0.86))),0.625,1.25,5.4,7.9,"rect")
    s.win(((X(0.94),Y(0.14)),(X(0.94),Y(0.86))),0.875,1.25,5.4,7.9,"rect")
    s.win(((X(0.06),Y(0.86)),(X(0.06),Y(0.14))),0.125,1.25,5.4,7.9,"rect")
    s.win(((X(0.06),Y(0.86)),(X(0.06),Y(0.14))),0.375,1.25,5.4,7.9,"rect")
    s.win(((X(0.06),Y(0.86)),(X(0.06),Y(0.14))),0.625,1.25,5.4,7.9,"rect")
    s.win(((X(0.06),Y(0.86)),(X(0.06),Y(0.14))),0.875,1.25,5.4,7.9,"rect")
    s.win(((X(0.38),Y(0.02)),(X(0.62),Y(0.02))),0.5,1.9,0.15,3.9,"door")

def finish(s):
    s.cyl(X(0.5),Y(0.5),3.4,9.4,13.8,mat='wall',seg=12)
    s.cone(X(0.5),Y(0.5),3.9,13.8,18.6,mat='accent',seg=12)
    s.cyl(X(0.5),Y(0.5),1.0,18.6,19.8,mat='accent',seg=8)
    s.cone(X(0.5),Y(0.5),1.2,19.8,TOTAL,mat='accent',seg=8)
    s.column(X(0.42),Y(0.01),0,8.6,0.34)
    s.column(X(0.58),Y(0.01),0,8.6,0.34)
    s.band(X(0.06),X(0.94),Y(0.14),Y(0.86),8.35,9.05,mat='trim',off=0.10)
    s.band(X(0.06),X(0.94),Y(0.14),Y(0.86),0,1.1,mat='trim',off=0.06)
    s.steps(((X(0.38),Y(0.02)),(X(0.62),Y(0.02))),0.5,w=3.6,top=0.9,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0m, total 20.5m from Section 7/photo proportions; Overture height 7.66m.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
