#!/usr/bin/env python3
"""Benson County Courthouse (78001988), B Ave., Minnewaukan.
Evidence read/viewed 2026-12-30: Two-story + attic + raised basement; battered stone foundation; brown brick; stone water table/sills/lintels/belt course; massive square north-facade tower with battlemented parapet, pyramidal roof, cupola; multi-hipped wood-shingle roof, hipped/gabled dormers, secondary cupolas, corbeled chimneys with stone caps; large arched north tower stair window; principal entrance at east end of north facade, one-story recessed porch, paired stone columns + brick piers. Photos: tower at east/right of north front, tall narrow windows, stone basement. Section 7 + Photos read/viewed. Footprint long axis runs N-S (tilted), north facade is the short end.
Match: certain: score 37.5, 2.5m, 474.7m2 vs nomination 90x60ft (c.501m2). Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='78001988'; NAME='Benson County Courthouse'; GERS='abfada78-acee-4812-b79d-fbad7ba49330'
ANG=-83; EAVE=9.4; TOTAL=17.35
WALL=[0.52, 0.3, 0.2, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE='brick'
ANCHOR=(-99.250366325,48.0689749)
FOOTPRINTS=[
 {"gersId": 'abfada78-acee-4812-b79d-fbad7ba49330', "version": 2, "outline": [[-99.250228, 48.0688635], [-99.2502702, 48.0691047], [-99.2505047, 48.0690863], [-99.2504624, 48.0688451], [-99.250228, 48.0688635]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000c9224dbc03d058c0ad31e884d0084840750a4d6d04d058c0fc3f3d6cd8084840a27fdd4408d058c0038de3d1d70848402c38729307d058c0b37e8eeacf084840c9224dbc03d058c0ad31e884d0084840',-99.250366325,48.0689749)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,12.3,5.4)
    s.walls(U1-4.6,U1,V1-4.6,V1,0,13.9)  # massive square north tower, east end
    s.pyramid(U1-2.3,V1-2.3,2.8,2.8,13.9,15.95)  # steep pyramidal tower roof
    s.cyl(U1-2.3,V1-2.3,0.95,15.85,16.55,mat="wall",seg=8)  # cupola
    s.cone(U1-2.3,V1-2.3,1.22,16.55,TOTAL,seg=8)
    s.walls(U1-1.9,U1+0.7,V1-6.4,V1-4.4,0,3.5)  # recessed entrance porch, east end north
    s.box(U1-1.9,U1+0.7,V1-6.4,V1-4.4,3.5,3.85,mat="roof")

def identity(s):
    s.win(((U1,V1-6.4),(U1,V1-4.4)),0.5,1.7,0.55,3.25,"door")
    s.win(((U1,V1-4.6),(U1,V1)),0.5,1.75,3.9,9.1,"arch")  # large arched tower stair window
    for t in (0.12,0.28,0.44,0.6,0.76):
        s.win(SEG_S,t,1.0,1.9,4.7); s.win(SEG_S,t,1.0,5.6,8.4)
        s.win(SEG_N,t,1.0,1.9,4.7); s.win(SEG_N,t,1.0,5.6,8.4)
    for t in (0.2,0.45,0.7):
        s.win(SEG_W,t,1.0,1.9,4.7); s.win(SEG_W,t,1.0,5.6,8.4)
    s.dormer(CU,V0+1.2,"S",9.35,w=1.4,h=1.6)
    s.dormer(CU,V1-1.2,"N",9.35,w=1.4,h=1.6)
    s.dormer(U0+3.5,CV,"W",9.35,w=1.4,h=1.6)
    s.dormer(U0+7.5,V0+1.2,"S",9.35,w=1.4,h=1.6)
    s.dormer(U0+7.5,V1-1.2,"N",9.35,w=1.4,h=1.6)

def finish(s):
    s.band(U0,U1,V0,V1,0.0,1.55,mat="trim",off=0.09)  # battered stone foundation approx
    s.band(U0,U1,V0,V1,1.55,1.85,mat="trim",off=0.1)  # water table
    s.band(U0,U1,V0,V1,5.15,5.45,mat="trim",off=0.08)  # belt course
    s.band(U0,U1,V0,V1,8.95,9.4,mat="trim",off=0.09)
    for i in range(6):  # battlemented tower parapet, all four faces
        u=U1-4.6+4.6*i/5; v=V1-4.6+4.6*i/5
        s.box(u-0.3,u+0.3,V1-0.34,V1+0.08,13.45,14.25,mat="wall")
        s.box(u-0.3,u+0.3,V1-4.68,V1-4.26,13.45,14.25,mat="wall")
        s.box(U1-0.34,U1+0.08,v-0.3,v+0.3,13.45,14.25,mat="wall")
        s.box(U1-4.68,U1-4.26,v-0.3,v+0.3,13.45,14.25,mat="wall")
    s.band(U1-4.6,U1,V1-4.6,V1,13.15,13.5,mat="trim",off=0.12)  # tower cornice
    for du in (-5.5,3.5):  # secondary cupolas
        s.cyl(CU+du,CV,0.62,11.55,12.35,mat="wall",seg=8)
        s.cone(CU+du,CV,0.82,12.35,13.25,seg=8)
    s.column(U1+0.45,V1-6.1,0.4,3.5,r=0.17); s.column(U1+0.45,V1-4.7,0.4,3.5,r=0.17)
    s.chimney(U0+4.2,CV-2.5,11.2,13.2,0.9,mat="wall")
    s.chimney(U0+4.2,CV+2.5,11.2,13.2,0.9,mat="wall")
    s.steps(((U1+0.7,V1-6.4),(U1+0.7,V1-4.4)),0.5,w=2.2,top=0.55,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.4m (raised basement+2 stories+attic), tower/cupola total 16.8m from photos; Overture height 6.691m mean.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
