#!/usr/bin/env python3
"""Beiseker Mansion (77001036), 2nd St. and Roberts Ave., Fessenden.
Evidence read/viewed 2026-12-30: Balloon-frame 2.5-story yellow residence, fieldstone foundation, clapboard floors, shingled attic, hipped primary roof with large facade/east gables and lesser rear/west gables, pair of 2-story semicircular turrets with conical roofs at facade corners, 2-story semi-hexagonal west window, triple arched facade-gable window, 1-story porch 9x115ft across facade curving around sides on posts/low stone wall, brick chimney north slope. Photo viewed.
Match: assumptive: nearest footprint 14m score 26, porch strip in outline; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='77001036'; NAME='Beiseker Mansion'; GERS='f751d264-c713-4d66-8c17-af0c9fecec50'
ANG=0; EAVE=7.0; TOTAL=11.6
WALL=[0.88, 0.76, 0.44, 1]; ROOF=[0.42, 0.36, 0.32, 1]; ACCENT=[0.7, 0.6, 0.48, 1]; TEXTURE='wood'
ANCHOR=(-99.62206007500001,47.6489796875)
FOOTPRINTS=[
 {"gersId": 'f751d264-c713-4d66-8c17-af0c9fecec50', "version": 1, "outline": [[-99.6220352, 47.6489283], [-99.6220354, 47.6489568], [-99.6219485, 47.6489571], [-99.6219494, 47.6490775], [-99.6221589, 47.6490767], [-99.622158, 47.6489564], [-99.6220977, 47.6489566], [-99.6220975, 47.6489281], [-99.6220352, 47.6489283]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000007e3dba6ccfe758c075f9201510d3474013fd906dcfe758c02742340411d34740f6d21401cee758c0e580b80611d347401431db04cee758c0e388b5f814d34740951a9073d1e758c03d8cfff114d3474077bcc96fd1e758c0d443d90011d34740ad1adf72d0e758c0fdc2860211d34740185b0872d0e758c04b7a731310d347407e3dba6ccfe758c075f9201510d34740',-99.62206007500001,47.6489796875)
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
    s.walls(X(0.06),X(0.94),Y(0.22),Y(0.96),0,EAVE)
    s.roof_hip(X(0.06),X(0.94),Y(0.22),Y(0.96),EAVE,10.4,3.6)
    s.cyl(X(0.10),Y(0.24),1.9,0,7.4,mat='wall',seg=14)
    s.cyl(X(0.90),Y(0.24),1.9,0,7.4,mat='wall',seg=14)
    s.box(X(0.04),X(0.96),Y(0.02),Y(0.22),0,0.8,mat='accent')
    s.roof_hip(X(0.04),X(0.96),Y(0.02),Y(0.24),3.8,4.6,1.4)

def identity(s):
    s.win(((X(0.06),Y(0.22)),(X(0.94),Y(0.22))),0.100,1.1,4.0,6.2,"rect")
    s.win(((X(0.06),Y(0.22)),(X(0.94),Y(0.22))),0.300,1.1,4.0,6.2,"rect")
    s.win(((X(0.06),Y(0.22)),(X(0.94),Y(0.22))),0.500,1.1,4.0,6.2,"rect")
    s.win(((X(0.06),Y(0.22)),(X(0.94),Y(0.22))),0.700,1.1,4.0,6.2,"rect")
    s.win(((X(0.06),Y(0.22)),(X(0.94),Y(0.22))),0.900,1.1,4.0,6.2,"rect")
    s.win(((X(0.06),Y(0.22)),(X(0.94),Y(0.22))),0.125,1.2,1.3,3.3,"rect")
    s.win(((X(0.06),Y(0.22)),(X(0.94),Y(0.22))),0.375,1.2,1.3,3.3,"rect")
    s.win(((X(0.06),Y(0.22)),(X(0.94),Y(0.22))),0.625,1.2,1.3,3.3,"rect")
    s.win(((X(0.06),Y(0.22)),(X(0.94),Y(0.22))),0.875,1.2,1.3,3.3,"rect")
    s.win(((X(0.94),Y(0.22)),(X(0.94),Y(0.96))),0.125,1.1,4.0,6.2,"rect")
    s.win(((X(0.94),Y(0.22)),(X(0.94),Y(0.96))),0.375,1.1,4.0,6.2,"rect")
    s.win(((X(0.94),Y(0.22)),(X(0.94),Y(0.96))),0.625,1.1,4.0,6.2,"rect")
    s.win(((X(0.94),Y(0.22)),(X(0.94),Y(0.96))),0.875,1.1,4.0,6.2,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.22))),0.125,1.1,4.0,6.2,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.22))),0.375,1.1,4.0,6.2,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.22))),0.625,1.1,4.0,6.2,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.22))),0.875,1.1,4.0,6.2,"rect")
    s.win(((X(0.06),Y(0.22)),(X(0.94),Y(0.22))),0.5,1.5,0.8,3.5,"door")

def finish(s):
    s.cone(X(0.10),Y(0.24),2.05,7.4,9.6,mat='roof',seg=14)
    s.cone(X(0.90),Y(0.24),2.05,7.4,9.6,mat='roof',seg=14)
    s.dormer(X(0.5),Y(0.18),'S',7.2,w=2.0,h=1.9,depth=1.8)
    s.chimney(X(0.5),Y(0.78),9.2,TOTAL,0.85)
    s.column(X(0.08),Y(0.05),0.8,3.8,0.15)
    s.column(X(0.20),Y(0.05),0.8,3.8,0.15)
    s.column(X(0.32),Y(0.05),0.8,3.8,0.15)
    s.column(X(0.44),Y(0.05),0.8,3.8,0.15)
    s.column(X(0.56),Y(0.05),0.8,3.8,0.15)
    s.column(X(0.68),Y(0.05),0.8,3.8,0.15)
    s.column(X(0.80),Y(0.05),0.8,3.8,0.15)
    s.column(X(0.92),Y(0.05),0.8,3.8,0.15)
    s.steps(((X(0.04),Y(0.02)),(X(0.96),Y(0.02))),0.5,w=2.6,top=0.8,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m, total 11.6m from Section 7/photo proportions; Overture height null.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
