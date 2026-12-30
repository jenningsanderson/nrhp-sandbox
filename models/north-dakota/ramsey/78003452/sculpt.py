#!/usr/bin/env python3
"""Ramsey County Sheriff's House (78003452), 420 6th St., Devils Lake.
Evidence read/viewed 2026-12-30: Ramsey County Sheriff Residence 2-story+attic+raised basement rock-faced ashlar limestone, dark brown mottled face brick, hipped roof tall stone-capped chimneys south/east/west, gabled dormers east/west, dentil/modillion cornice pediments front/rear, brick quoins, portico six Roman Doric columns entablature balustrade, stone porch full facade lattice, belt course jack arches keystones, varied single/double/triple/bow/oculus windows; demolished jail south excluded. Section 7 read; Photos PDF fetched.
Match: reassigned: named Sheriffs House Museum footprint at 420 6th St; GIS point ~1km south, top candidate rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='78003452'; NAME="Ramsey County Sheriff's House"; GERS='525c2bfe-5e77-457b-a57b-686831c11ea3'
ANG=179.0; EAVE=7.6; TOTAL=10.8
WALL=[0.42, 0.26, 0.2, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.84, 0.8, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-98.85943292500001,48.113564600000004)
FOOTPRINTS=[
 {"gersId": '525c2bfe-5e77-457b-a57b-686831c11ea3', "version": 2, "outline": [[-98.8593402, 48.1136267], [-98.8595241, 48.1136277], [-98.8595257, 48.1135025], [-98.8593417, 48.1135015], [-98.8593402, 48.1136267]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000d7c8096effb658c0e839d8518b0e4840ede75e7102b758c0b9b53b5a8b0e484094e4147802b758c0d3c1fa3f870e4840b3655474ffb658c002469737870e4840d7c8096effb658c0e839d8518b0e4840',-98.85943292500001,48.113564600000004)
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
    s.walls(X(0.08),X(0.92),Y(0.12),Y(0.9),0,7.6)
    s.roof_hip(X(0.08),X(0.92),Y(0.12),Y(0.9),7.6,10.8,3.2)
    s.box(X(0.06),X(0.94),Y(0.0),Y(0.12),0,0.7,mat="accent")
    s.roof_hip(X(0.06),X(0.94),Y(0.0),Y(0.15),3.6,4.5,1.2)

def identity(s):
    s.win(((X(0.08),Y(0.12)),(X(0.92),Y(0.12))),0.100,1.05,1.2,3.2,"rect")
    s.win(((X(0.08),Y(0.12)),(X(0.92),Y(0.12))),0.300,1.05,1.2,3.2,"rect")
    s.win(((X(0.08),Y(0.12)),(X(0.92),Y(0.12))),0.700,1.05,1.2,3.2,"rect")
    s.win(((X(0.08),Y(0.12)),(X(0.92),Y(0.12))),0.900,1.05,1.2,3.2,"rect")
    s.win(((X(0.92),Y(0.12)),(X(0.92),Y(0.9))),0.167,1.05,1.2,3.2,"rect")
    s.win(((X(0.08),Y(0.9)),(X(0.08),Y(0.12))),0.167,1.05,1.2,3.2,"rect")
    s.win(((X(0.92),Y(0.12)),(X(0.92),Y(0.9))),0.500,1.05,1.2,3.2,"rect")
    s.win(((X(0.08),Y(0.9)),(X(0.08),Y(0.12))),0.500,1.05,1.2,3.2,"rect")
    s.win(((X(0.92),Y(0.12)),(X(0.92),Y(0.9))),0.833,1.05,1.2,3.2,"rect")
    s.win(((X(0.08),Y(0.9)),(X(0.08),Y(0.12))),0.833,1.05,1.2,3.2,"rect")
    s.win(((X(0.08),Y(0.12)),(X(0.92),Y(0.12))),0.100,1.05,4.4,6.6,"rect")
    s.win(((X(0.08),Y(0.12)),(X(0.92),Y(0.12))),0.300,1.05,4.4,6.6,"rect")
    s.win(((X(0.08),Y(0.12)),(X(0.92),Y(0.12))),0.500,1.05,4.4,6.6,"rect")
    s.win(((X(0.08),Y(0.12)),(X(0.92),Y(0.12))),0.700,1.05,4.4,6.6,"rect")
    s.win(((X(0.08),Y(0.12)),(X(0.92),Y(0.12))),0.900,1.05,4.4,6.6,"rect")
    s.win(((X(0.92),Y(0.12)),(X(0.92),Y(0.9))),0.167,1.05,4.4,6.6,"rect")
    s.win(((X(0.08),Y(0.9)),(X(0.08),Y(0.12))),0.167,1.05,4.4,6.6,"rect")
    s.win(((X(0.92),Y(0.12)),(X(0.92),Y(0.9))),0.500,1.05,4.4,6.6,"rect")
    s.win(((X(0.08),Y(0.9)),(X(0.08),Y(0.12))),0.500,1.05,4.4,6.6,"rect")
    s.win(((X(0.92),Y(0.12)),(X(0.92),Y(0.9))),0.833,1.05,4.4,6.6,"rect")
    s.win(((X(0.08),Y(0.9)),(X(0.08),Y(0.12))),0.833,1.05,4.4,6.6,"rect")
    s.win(((X(0.08),Y(0.12)),(X(0.92),Y(0.12))),0.5,1.5,0.15,3.2,"door")

def finish(s):
    s.column(X(0.133),Y(0.02),0.7,3.6,0.14)
    s.column(X(0.280),Y(0.02),0.7,3.6,0.14)
    s.column(X(0.427),Y(0.02),0.7,3.6,0.14)
    s.column(X(0.573),Y(0.02),0.7,3.6,0.14)
    s.column(X(0.720),Y(0.02),0.7,3.6,0.14)
    s.column(X(0.867),Y(0.02),0.7,3.6,0.14)
    s.dormer(X(0.88),Y(0.5),"E",7.199999999999999,w=1.7,h=1.7,depth=1.7)
    s.dormer(X(0.12),Y(0.5),"W",7.199999999999999,w=1.7,h=1.7,depth=1.7)
    s.chimney(X(0.2),Y(0.5),9.0,11.2,0.85)
    s.chimney(X(0.8),Y(0.5),9.0,11.2,0.85)
    s.roof_gable(X(0.3),X(0.7),Y(0.12)-0.25,Y(0.12)+1.6,7.6,9.299999999999999,axis="v",over=0.15)

def stage5(s):
# quoins, dentil cornice, portico entablature/balustrade, bow + oculus windows
    for fx,fy in ((0.08,0.12),(0.92,0.12),(0.08,0.9),(0.92,0.9)):
        for i in range(6):
            s.box(X(fx)-0.30,X(fx)+0.30,Y(fy)-0.30,Y(fy)+0.30,0.5+i*1.18,1.05+i*1.18,mat="trim")
    s.brackets(((X(0.09),Y(0.11)),(X(0.91),Y(0.11))),7.65,n=20)
    s.brackets(((X(0.09),Y(0.91)),(X(0.91),Y(0.91))),7.65,n=20)
    s.box(X(0.06),X(0.94),Y(0.0)-0.15,Y(0.15),3.55,3.95,mat="trim")
    s.rail(((X(0.08),Y(0.01)),(X(0.92),Y(0.01))),3.95,4.85,n=21)
    s.cyl(X(0.92),Y(0.5),1.35,0.4,6.9,mat="wall",seg=14)
    s.win(((X(0.92),Y(0.36)),(X(0.92),Y(0.64))),0.5,1.4,1.4,3.2,"rect")
    s.win(((X(0.08),Y(0.12)),(X(0.92),Y(0.12))),0.5,1.15,7.85,8.95,"disc")
    s.band(X(0.08),X(0.92),Y(0.12),Y(0.9),3.85,4.12,mat="trim",off=0.07)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m, total 10.8m from Section 7/photo proportions; Overture height 6.118531227111816.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
