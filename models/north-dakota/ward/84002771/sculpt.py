#!/usr/bin/env python3
"""Carr, Andrew, Sr., House (84002771), 510 4th Ave., NW, Minot.
Evidence read/viewed 2026-12-30: Andrew Carr Sr House 1903-06 2.5-story elongated rectangle gable roof N-S axis, pair 2-story bays centered side elevations west bay pierces roofline gabled dormer, 1-story open porch full south facade wraps SE corner to east bay, hip-roofed north entry, rough-cut granite foundation, asbestos shingles over clapboard asphalt roof, art/stained/beveled glass, fully pedimented gables Palladian facade-gable windows denticulated hoods, fluted porch pillars turned balustrades. Carriage house excluded. Section 7 read; Photos PDF fetched.
Match: reassigned: elongated 220m2 10x24m footprint at 510 4th Ave NW matches N-S rectangle; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='84002771'; NAME='Carr, Andrew, Sr., House'; GERS='4e45d564-741c-4fe6-9d9f-649e198d9894'
ANG=-0.2; EAVE=7.2; TOTAL=11.0
WALL=[0.84, 0.8, 0.7, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.5, 0.42, 0.34, 1]; TEXTURE='clapboard'
ANCHOR=(-101.30254049999999,48.24028275)
FOOTPRINTS=[
 {"gersId": '4e45d564-741c-4fe6-9d9f-649e198d9894', "version": 2, "outline": [[-101.302478, 48.240176], [-101.302477, 48.240389], [-101.302603, 48.24039], [-101.302604, 48.240176], [-101.302478, 48.240176]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000009b70afcc5b5359c05da45016be1e4840b3b27dc85b5359c0b9a81611c51e4840fa2af9d85d5359c089247a19c51e4840e2e82add5d5359c05da45016be1e48409b70afcc5b5359c05da45016be1e4840',-101.30254049999999,48.24028275)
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
    s.walls(X(0.14),X(0.86),Y(0.16),Y(0.94),0,7.2)
    s.roof_gable(X(0.14),X(0.86),Y(0.16),Y(0.94),7.2,11.0,axis="v")
    s.box(X(0.08),X(0.92),Y(0.0),Y(0.16),0,0.7,mat="accent")
    s.roof_hip(X(0.08),X(0.92),Y(0.0),Y(0.19),3.5,4.4,1.2)
    s.box(X(0.03),X(0.15),Y(0.40),Y(0.70),0,7.4,mat="wall")
    s.box(X(0.85),X(0.97),Y(0.40),Y(0.70),0,7.4,mat="wall")

def identity(s):
    s.win(((X(0.14),Y(0.16)),(X(0.86),Y(0.16))),0.125,1.05,1.2,3.2,"rect")
    s.win(((X(0.14),Y(0.16)),(X(0.86),Y(0.16))),0.875,1.05,1.2,3.2,"rect")
    s.win(((X(0.86),Y(0.16)),(X(0.86),Y(0.94))),0.100,1.05,1.2,3.2,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.16))),0.100,1.05,1.2,3.2,"rect")
    s.win(((X(0.86),Y(0.16)),(X(0.86),Y(0.94))),0.300,1.05,1.2,3.2,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.16))),0.300,1.05,1.2,3.2,"rect")
    s.win(((X(0.86),Y(0.16)),(X(0.86),Y(0.94))),0.500,1.05,1.2,3.2,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.16))),0.500,1.05,1.2,3.2,"rect")
    s.win(((X(0.86),Y(0.16)),(X(0.86),Y(0.94))),0.700,1.05,1.2,3.2,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.16))),0.700,1.05,1.2,3.2,"rect")
    s.win(((X(0.86),Y(0.16)),(X(0.86),Y(0.94))),0.900,1.05,1.2,3.2,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.16))),0.900,1.05,1.2,3.2,"rect")
    s.win(((X(0.14),Y(0.16)),(X(0.86),Y(0.16))),0.125,1.05,4.4,6.4,"rect")
    s.win(((X(0.14),Y(0.16)),(X(0.86),Y(0.16))),0.375,1.05,4.4,6.4,"rect")
    s.win(((X(0.14),Y(0.16)),(X(0.86),Y(0.16))),0.625,1.05,4.4,6.4,"rect")
    s.win(((X(0.14),Y(0.16)),(X(0.86),Y(0.16))),0.875,1.05,4.4,6.4,"rect")
    s.win(((X(0.86),Y(0.16)),(X(0.86),Y(0.94))),0.100,1.05,4.4,6.4,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.16))),0.100,1.05,4.4,6.4,"rect")
    s.win(((X(0.86),Y(0.16)),(X(0.86),Y(0.94))),0.300,1.05,4.4,6.4,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.16))),0.300,1.05,4.4,6.4,"rect")
    s.win(((X(0.86),Y(0.16)),(X(0.86),Y(0.94))),0.500,1.05,4.4,6.4,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.16))),0.500,1.05,4.4,6.4,"rect")
    s.win(((X(0.86),Y(0.16)),(X(0.86),Y(0.94))),0.700,1.05,4.4,6.4,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.16))),0.700,1.05,4.4,6.4,"rect")
    s.win(((X(0.86),Y(0.16)),(X(0.86),Y(0.94))),0.900,1.05,4.4,6.4,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.16))),0.900,1.05,4.4,6.4,"rect")
    s.win(((X(0.14),Y(0.16)),(X(0.86),Y(0.16))),0.5,1.4,0.15,3.0,"door")

def finish(s):
    s.column(X(0.150),Y(0.02),0.7,3.5,0.14)
    s.column(X(0.290),Y(0.02),0.7,3.5,0.14)
    s.column(X(0.430),Y(0.02),0.7,3.5,0.14)
    s.column(X(0.570),Y(0.02),0.7,3.5,0.14)
    s.column(X(0.710),Y(0.02),0.7,3.5,0.14)
    s.column(X(0.850),Y(0.02),0.7,3.5,0.14)
    s.roof_gable(X(0.03),X(0.15),Y(0.40),Y(0.70),7.4,9.0,axis="u",over=0.15)
    s.roof_gable(X(0.85),X(0.97),Y(0.40),Y(0.70),7.4,9.0,axis="u",over=0.15)
    s.dormer(X(0.5),Y(0.2),"S",6.8,w=1.7,h=1.7,depth=1.7)
    s.chimney(X(0.65),Y(0.75),9.2,11.4,0.85)

def stage5(s):
# Palladian gable windows, denticulated hoods, wrap porch balustrade, bay windows
    s.win(((X(0.14),Y(0.16)),(X(0.86),Y(0.16))),0.5,1.9,7.7,10.0,"arch")
    s.win(((X(0.14),Y(0.94)),(X(0.86),Y(0.94))),0.5,1.9,7.7,10.0,"arch")
    s.brackets(((X(0.16),Y(0.15)),(X(0.84),Y(0.15))),7.25,n=16)
    s.rail(((X(0.09),Y(0.01)),(X(0.91),Y(0.01))),0.7,1.65,n=25)
    s.rail(((X(0.91),Y(0.01)),(X(0.91),Y(0.50))),0.7,1.65,n=13)
    for fx in (0.06,0.94):
        s.win(((X(fx),Y(0.42)),(X(fx),Y(0.68))),0.5,1.5,1.2,3.2,"rect")
        s.win(((X(fx),Y(0.42)),(X(fx),Y(0.68))),0.5,1.5,4.4,6.4,"rect")
    s.band(X(0.14),X(0.86),Y(0.16),Y(0.94),0,0.85,mat="accent",off=0.07)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m, total 11.0m from Section 7/photo proportions; Overture height 4.8792619705200195.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
