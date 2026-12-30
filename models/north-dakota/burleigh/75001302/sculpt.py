#!/usr/bin/env python3
"""Towne-Williams House (75001302), 722 7th St., N., Bismarck.
Evidence read/viewed 2026-12-30: 2-story frame clapboard house, fieldstone foundation, 3-bay front (east) with 3-sided 2-story bay + steepled tower right, roofed verandah across front + south wall with ornate posts/bracketed eaves, paired 2nd-story windows, medium hip shingled roof cross gables + front dormer, trellised balcony south. Photo viewed (front + north).
Match: confident: score 39.2, dist 0.8m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='75001302'; NAME='Towne-Williams House'; GERS='6a75f33c-54cb-4404-b983-a3a87ff9d2eb'
ANG=0; EAVE=6.6; TOTAL=10.4
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.4, 0.32, 0.26, 1]; TEXTURE='clapboard'
ANCHOR=(-100.781824, 46.8125143)
FOOTPRINTS=[
 {"gersId": '6a75f33c-54cb-4404-b983-a3a87ff9d2eb', "version": 2, "outline": [[-100.7817, 46.812472], [-100.7817, 46.812573], [-100.781917, 46.812574], [-100.781917, 46.812497], [-100.781855, 46.812497], [-100.781855, 46.812473], [-100.7817, 46.812472]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000700000020d26f5f073259c036751e15ff67474020d26f5f073259c06a4e5e6402684740efcb99ed0a3259c03acac16c02684740efcb99ed0a3259c08f8cd5e6ff674740b3cd8de9093259c08f8cd5e6ff674740b3cd8de9093259c006f1811dff67474020d26f5f073259c036751e15ff674740',-100.781824,46.8125143)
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
    s.walls(X(0.15),X(0.82),Y(0.15),Y(0.85),0,6.6)
    s.roof_hip(X(0.15),X(0.82),Y(0.15),Y(0.85),6.6,9.6,inset=min(WD,DP)*0.22)
    s.walls(X(0.82),X(0.97),Y(0.10),Y(0.90),0,3.2,sides='NS')
    s.roof_shed_u(X(0.82),X(0.97),Y(0.10),Y(0.90),3.8,3.2)
    s.walls(X(0.15),X(0.82),Y(0.02),Y(0.15),0,3.2,sides='EW')
    s.roof_shed_v(X(0.15),X(0.82),Y(0.02),Y(0.15),3.2,3.8)
    s.cyl(X(0.86),Y(0.82),2.0,0,7.8,mat='wall',seg=8)
    s.cone(X(0.86),Y(0.82),2.4,7.8,10.8,seg=8)

def identity(s):
    s.win(((X(0.82),Y(0.15)),(X(0.82),Y(0.85))),0.300,1.15,0.15,2.90,"door")
    s.win(((X(0.82),Y(0.15)),(X(0.82),Y(0.85))),0.500,1.1,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.15)),(X(0.82),Y(0.85))),0.833,1.1,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.15)),(X(0.82),Y(0.85))),0.167,1.1,4.0,6.2,"rect")
    s.win(((X(0.82),Y(0.15)),(X(0.82),Y(0.85))),0.500,1.1,4.0,6.2,"rect")
    s.win(((X(0.82),Y(0.15)),(X(0.82),Y(0.85))),0.833,1.1,4.0,6.2,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.82),Y(0.85))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.82),Y(0.85))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.82),Y(0.85))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.82),Y(0.85))),0.167,1.0,4.0,6.2,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.82),Y(0.85))),0.500,1.0,4.0,6.2,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.82),Y(0.85))),0.833,1.0,4.0,6.2,"rect")
    s.win(((X(0.82),Y(0.15)),(X(0.15),Y(0.15))),0.167,1.0,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.15)),(X(0.15),Y(0.15))),0.500,1.0,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.15)),(X(0.15),Y(0.15))),0.833,1.0,1.0,2.9,"rect")
    s.win(((X(0.82),Y(0.15)),(X(0.15),Y(0.15))),0.167,1.0,4.0,6.2,"rect")
    s.win(((X(0.82),Y(0.15)),(X(0.15),Y(0.15))),0.500,1.0,4.0,6.2,"rect")
    s.win(((X(0.82),Y(0.15)),(X(0.15),Y(0.15))),0.833,1.0,4.0,6.2,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.15),Y(0.15))),0.250,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.15),Y(0.15))),0.750,1.0,1.0,2.9,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.15),Y(0.15))),0.250,1.0,4.0,6.2,"rect")
    s.win(((X(0.15),Y(0.85)),(X(0.15),Y(0.15))),0.750,1.0,4.0,6.2,"rect")
    s.dormer(X(0.68),Y(0.50),'E',6.4,w=1.4,h=1.5)

def finish(s):
    s.band(X(0.15),X(0.82),Y(0.15),Y(0.85),3.45,3.7,mat='trim',off=0.07)
    s.chimney(X(0.35),Y(0.50),8.4,10.2,0.7)
    s.steps(((X(0.97),Y(0.10)),(X(0.97),Y(0.90))),0.3,w=1.8,top=0.7,n=4)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.16,0.32,0.48,0.64,0.80): s.column(X(0.96),Y(f),0.25,3.3,r=0.13)  # verandah posts, east
    for f in (0.24,0.42,0.60,0.78): s.column(X(f),Y(0.035),0.25,3.3,r=0.13)  # verandah posts, south
    s.box(X(0.81),X(0.98),Y(0.01),Y(0.91),0,0.25,mat='accent'); s.box(X(0.14),X(0.83),Y(0.01),Y(0.16),0,0.25,mat='accent')
    s.brackets(((X(0.96),Y(0.10)),(X(0.96),Y(0.90))),3.35,n=10); s.brackets(((X(0.15),Y(0.03)),(X(0.82),Y(0.03))),3.35,n=8)
    for f in (0.28,0.50,0.72): s.box(X(0.80),X(0.845),Y(f)-0.16,Y(f)+0.16,3.7,6.6,mat='trim')  # bay dividers, paired-window rhythm
    s.dormer(X(0.48),Y(0.30),'S',6.4,w=1.7,h=1.6)
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m, total 10.4m from Section 7/photo proportions; Overture height 5.447836399078369.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
